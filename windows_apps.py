"""Read Windows system load, visible apps, and their local executable icons."""

import base64
from math import isfinite
import os
import struct
import sys
import zlib
from pathlib import PureWindowsPath


def _bind(library, name, returns, *arguments):
    function = getattr(library, name)
    function.restype = returns
    function.argtypes = arguments
    return function


class WindowsTelemetry:
    """Sample system-wide CPU and physical memory usage percentages."""

    def __init__(self):
        self._cpu = None
        self._memory = None
        self._close_query = None

    def __enter__(self):
        if os.name == "nt":
            try:
                self._memory = self._memory_sampler()
            except (OSError, AttributeError):
                pass
            try:
                self._cpu = self._system_times_sampler() or self._pdh_sampler()
            except (OSError, AttributeError):
                pass
        return self

    def __exit__(self, *exc):
        if self._close_query:
            self._close_query()

    @staticmethod
    def _memory_sampler():
        import ctypes as c
        from ctypes import wintypes as w

        class MemoryStatus(c.Structure):
            _fields_ = [
                ("length", w.DWORD),
                ("load", w.DWORD),
                ("total_physical", c.c_uint64),
                ("available_physical", c.c_uint64),
                ("total_pagefile", c.c_uint64),
                ("available_pagefile", c.c_uint64),
                ("total_virtual", c.c_uint64),
                ("available_virtual", c.c_uint64),
                ("available_extended_virtual", c.c_uint64),
            ]

        kernel = c.WinDLL("kernel32")
        memory_status = _bind(kernel, "GlobalMemoryStatusEx", w.BOOL, c.POINTER(MemoryStatus))

        def sample():
            status = MemoryStatus(length=c.sizeof(MemoryStatus))
            if memory_status(c.byref(status)) and status.load <= 100:
                return status.load
            return None

        return sample

    @staticmethod
    def _system_times_sampler():
        import ctypes as c
        from ctypes import wintypes as w

        kernel = c.WinDLL("kernel32")
        group_count = _bind(kernel, "GetActiveProcessorGroupCount", w.WORD)
        if group_count() != 1:  # GetSystemTimes only covers the calling thread's group on these PCs.
            return None
        filetime = c.POINTER(w.FILETIME)
        system_times = _bind(kernel, "GetSystemTimes", w.BOOL, filetime, filetime, filetime)
        previous = None

        def ticks(value):
            return (value.dwHighDateTime << 32) | value.dwLowDateTime

        def sample():
            nonlocal previous
            idle, kernel, user = w.FILETIME(), w.FILETIME(), w.FILETIME()
            if not system_times(c.byref(idle), c.byref(kernel), c.byref(user)):
                previous = None
                return None
            idle_ticks = ticks(idle)
            total_ticks = ticks(kernel) + ticks(user)  # Kernel time includes idle time.
            prior, previous = previous, (idle_ticks, total_ticks)
            if prior is None or total_ticks <= prior[1]:
                return None
            idle_delta = idle_ticks - prior[0]
            total_delta = total_ticks - prior[1]
            return round(max(0, min(100, 100 * (total_delta - idle_delta) / total_delta)))

        return sample

    def _pdh_sampler(self):
        import ctypes as c
        from ctypes import wintypes as w

        class CounterValue(c.Structure):
            _fields_ = [("status", w.DWORD), ("value", c.c_double)]  # PDH_FMT_DOUBLE

        pdh = c.WinDLL("pdh")
        open_query = _bind(pdh, "PdhOpenQueryW", w.LONG, w.LPCWSTR, c.c_size_t, c.POINTER(w.HANDLE))
        add_counter = _bind(
            pdh, "PdhAddEnglishCounterW", w.LONG, w.HANDLE, w.LPCWSTR, c.c_size_t, c.POINTER(w.HANDLE),
        )
        collect = _bind(pdh, "PdhCollectQueryData", w.LONG, w.HANDLE)
        format_value = _bind(
            pdh, "PdhGetFormattedCounterValue", w.LONG,
            w.HANDLE, w.DWORD, c.POINTER(w.DWORD), c.POINTER(CounterValue),
        )
        close_query = _bind(pdh, "PdhCloseQuery", w.LONG, w.HANDLE)
        query = w.HANDLE()
        if open_query(None, 0, c.byref(query)):
            return None
        counter = w.HANDLE()
        if add_counter(query, r"\Processor Information(_Total)\% Processor Time", 0, c.byref(counter)):
            close_query(query)
            return None
        self._close_query = lambda: close_query(query)

        def sample():
            result = CounterValue()
            if collect(query) or format_value(counter, 0x200, None, c.byref(result)):
                return None
            if result.status in (0, 1) and isfinite(result.value):
                return round(max(0, min(100, result.value)))
            return None

        return sample

    def sample(self):
        result = {}
        for name, read in (("cpu", self._cpu), ("memory", self._memory)):
            value = read() if read else None
            if value is not None:
                result[name] = value
        return result


def windows_snapshot(*, include_paths=False):
    """Return the foreground name and visible names, optionally paired with local paths."""
    if os.name != "nt":
        return "", ()

    import ctypes as c
    from ctypes import wintypes as w

    user = c.WinDLL("user32", use_last_error=True)
    kernel = c.WinDLL("kernel32", use_last_error=True)
    callback_type = c.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)

    foreground = _bind(user, "GetForegroundWindow", w.HWND)
    shell_window = _bind(user, "GetShellWindow", w.HWND)()
    visible = _bind(user, "IsWindowVisible", w.BOOL, w.HWND)
    owner = _bind(user, "GetWindow", w.HWND, w.HWND, w.UINT)
    window_pid = _bind(user, "GetWindowThreadProcessId", w.DWORD, w.HWND, c.POINTER(w.DWORD))
    enumerate_windows = _bind(user, "EnumWindows", w.BOOL, callback_type, w.LPARAM)
    open_process = _bind(kernel, "OpenProcess", w.HANDLE, w.DWORD, w.BOOL, w.DWORD)
    close_handle = _bind(kernel, "CloseHandle", w.BOOL, w.HANDLE)
    executable_path = _bind(
        kernel, "QueryFullProcessImageNameW", w.BOOL,
        w.HANDLE, w.DWORD, w.LPWSTR, c.POINTER(w.DWORD),
    )
    dwm = c.WinDLL("dwmapi", use_last_error=True)
    attribute = _bind(dwm, "DwmGetWindowAttribute", c.c_long, w.HWND, w.DWORD, c.c_void_p, w.DWORD)

    cache = {}

    def process_app(window):
        pid = w.DWORD()
        if not window or not window_pid(window, c.byref(pid)):
            return "", ""
        if pid.value == os.getpid():
            return "Hush Desktop", sys.executable
        if pid.value not in cache:
            path = ""
            process = open_process(0x1000, False, pid.value)  # QUERY_LIMITED_INFORMATION
            if process:
                try:
                    buffer = c.create_unicode_buffer(32768)
                    size = w.DWORD(len(buffer))
                    if executable_path(process, 0, buffer, c.byref(size)):
                        path = buffer.value
                finally:
                    close_handle(process)
            cache[pid.value] = (PureWindowsPath(path).stem, path)
        return cache[pid.value]

    apps = {}

    def add_app(name, path):
        if name and (name not in apps or path < apps[name]):
            apps[name] = path

    @callback_type
    def collect(window, _):
        if window != shell_window and visible(window) and not owner(window, 4):  # GW_OWNER
            cloaked = w.DWORD()
            attribute(window, 14, c.byref(cloaked), c.sizeof(cloaked))  # DWMWA_CLOAKED
            if not cloaked.value:
                add_app(*process_app(window))
        return True

    active_window = foreground()
    active_app, active_path = process_app(active_window) if active_window != shell_window else ("", "")
    enumerate_windows(collect, 0)
    if active_app:
        apps[active_app] = active_path
    names = tuple(sorted(apps, key=str.casefold))
    if include_paths:
        return active_app, tuple((name, apps[name]) for name in names)
    return active_app, names


def _icon_pixels(path, size):
    import ctypes as c
    from ctypes import wintypes as w

    shell = c.WinDLL("shell32", use_last_error=True)
    user = c.WinDLL("user32", use_last_error=True)
    gdi = c.WinDLL("gdi32", use_last_error=True)
    extract = _bind(shell, "ExtractIconExW", w.UINT, w.LPCWSTR, c.c_int,
                    c.POINTER(w.HICON), c.POINTER(w.HICON), w.UINT)
    destroy_icon = _bind(user, "DestroyIcon", w.BOOL, w.HICON)
    draw = _bind(user, "DrawIconEx", w.BOOL, w.HDC, c.c_int, c.c_int, w.HICON,
                 c.c_int, c.c_int, w.UINT, w.HBRUSH, w.UINT)
    create_dc = _bind(gdi, "CreateCompatibleDC", w.HDC, w.HDC)
    delete_dc = _bind(gdi, "DeleteDC", w.BOOL, w.HDC)
    create_dib = _bind(gdi, "CreateDIBSection", w.HBITMAP, w.HDC, c.c_void_p,
                       w.UINT, c.POINTER(c.c_void_p), w.HANDLE, w.DWORD)
    select = _bind(gdi, "SelectObject", w.HANDLE, w.HDC, w.HANDLE)
    delete_object = _bind(gdi, "DeleteObject", w.BOOL, w.HANDLE)
    flush = _bind(gdi, "GdiFlush", w.BOOL)

    icon = w.HICON()
    extract(path, 0, c.byref(icon), None, 1)
    if not icon:
        return None

    dc = bitmap = previous = None
    try:
        dc = create_dc(None)
        if not dc:
            return None
        # A top-down, uncompressed BGRA DIB keeps the pixel rows in PNG order.
        header = struct.pack("<IiiHHIIiiII", 40, size, -size, 1, 32, 0, 0, 0, 0, 0, 0)
        pixels = c.c_void_p()
        bitmap = create_dib(dc, header, 0, c.byref(pixels), None, 0)
        if not bitmap or not pixels:
            return None
        previous = select(dc, bitmap)
        if not previous or previous == c.c_void_p(-1).value:
            previous = None
            return None

        byte_count = size * size * 4
        renders = []
        # Comparing the same icon over black and white reconstructs transparency
        # for both alpha-blended icons and legacy icons that use an AND mask.
        for background in (0, 255):
            c.memset(pixels, background, byte_count)
            if not draw(dc, 0, 0, icon, size, size, 0, None, 3):  # DI_NORMAL
                return None
            flush()
            renders.append(c.string_at(pixels, byte_count))
        return tuple(renders)
    finally:
        if previous:
            select(dc, previous)
        if bitmap:
            delete_object(bitmap)
        if dc:
            delete_dc(dc)
        destroy_icon(icon)


def app_icon(path):
    """Return a local grayscale icon as base64 PNG data for Tk, or None."""
    if os.name != "nt" or not path or not os.path.isfile(path):
        return None

    size = 32
    renders = _icon_pixels(os.fsdecode(path), size)
    if renders is None:
        return None
    black, white = renders
    rows = bytearray()
    for offset in range(0, len(black), 4):
        if offset % (size * 4) == 0:
            rows.append(0)  # No PNG row filter.
        blue, green, red = black[offset:offset + 3]
        difference = sum(white[offset + channel] - black[offset + channel] for channel in range(3))
        alpha = 255 - max(0, round(difference / 3))
        luminance = 0.2126 * red + 0.7152 * green + 0.0722 * blue
        gray = min(255, round(luminance * 255 / alpha)) if alpha else 0
        rows.extend((gray, gray, gray, alpha))

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
    png += chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")
    return base64.b64encode(png)
