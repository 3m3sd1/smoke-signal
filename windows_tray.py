"""Keep the Windows Tk client reachable from the notification area."""

import ctypes as c
from ctypes import wintypes as w


WM_CONTEXTMENU = 0x007B
WM_LBUTTONDBLCLK = 0x0203
WM_RBUTTONUP = 0x0205
NIN_KEYSELECT = 0x0401
TRAY_CALLBACK = 0x8001  # WM_APP + 1

NIM_ADD, NIM_MODIFY, NIM_DELETE, NIM_SETFOCUS, NIM_SETVERSION = range(5)
NIF_MESSAGE, NIF_ICON, NIF_TIP, NIF_SHOWTIP = 0x01, 0x02, 0x04, 0x80
SHOW, EXIT = 1, 2


class NotifyIconData(c.Structure):
    _fields_ = [
        ("size", w.DWORD), ("window", w.HWND), ("id", w.UINT),
        ("flags", w.UINT), ("callback", w.UINT), ("icon", w.HICON),
        ("tip", w.WCHAR * 128), ("state", w.DWORD), ("state_mask", w.DWORD),
        ("info", w.WCHAR * 256), ("version", w.UINT), ("info_title", w.WCHAR * 64),
        ("info_flags", w.DWORD), ("guid", c.c_byte * 16), ("balloon_icon", w.HICON),
    ]


def _bind(library, name, returns, *arguments):
    function = getattr(library, name)
    function.restype = returns
    function.argtypes = arguments
    return function


class WindowsTray:
    """Register an icon only while the client window is withdrawn."""

    def __init__(self, root, icon_path, exit_app):
        self.root = root
        self._exit_app = exit_app
        self._hidden = False
        self._version4 = False
        self._closed = False
        self._restore_zoomed = False
        self._pending_action = None
        self._taskbar_changed = False
        self._poll = None
        self._menu = None
        self._subclass_installed = False

        user = c.WinDLL("user32", use_last_error=True)
        controls = c.WinDLL("comctl32", use_last_error=True)
        shell = c.WinDLL("shell32", use_last_error=True)
        subclass_proc = c.WINFUNCTYPE(w.LPARAM, w.HWND, w.UINT, w.WPARAM, w.LPARAM,
                                     c.c_size_t, c.c_size_t)
        set_subclass = _bind(controls, "SetWindowSubclass", w.BOOL,
                             w.HWND, subclass_proc, c.c_size_t, c.c_size_t)
        self._remove_subclass = _bind(controls, "RemoveWindowSubclass", w.BOOL,
                                      w.HWND, subclass_proc, c.c_size_t)
        self._def_subclass = _bind(controls, "DefSubclassProc", w.LPARAM,
                                   w.HWND, w.UINT, w.WPARAM, w.LPARAM)
        self._notify = _bind(shell, "Shell_NotifyIconW", w.BOOL, w.DWORD, c.POINTER(NotifyIconData))
        ancestor = _bind(user, "GetAncestor", w.HWND, w.HWND, w.UINT)
        self._window_style = _bind(user, "GetWindowLongW", w.LONG, w.HWND, c.c_int)
        register_message = _bind(user, "RegisterWindowMessageW", w.UINT, w.LPCWSTR)
        load_image = _bind(user, "LoadImageW", w.HANDLE,
                           w.HINSTANCE, w.LPCWSTR, w.UINT, c.c_int, c.c_int, w.UINT)
        self._destroy_icon = _bind(user, "DestroyIcon", w.BOOL, w.HICON)
        self._foreground = _bind(user, "SetForegroundWindow", w.BOOL, w.HWND)
        self._post = _bind(user, "PostMessageW", w.BOOL, w.HWND, w.UINT, w.WPARAM, w.LPARAM)
        self._cursor = _bind(user, "GetCursorPos", w.BOOL, c.POINTER(w.POINT))
        create_menu = _bind(user, "CreatePopupMenu", w.HMENU)
        append_menu = _bind(user, "AppendMenuW", w.BOOL, w.HMENU, w.UINT, c.c_size_t, w.LPCWSTR)
        self._destroy_menu = _bind(user, "DestroyMenu", w.BOOL, w.HMENU)
        self._track_menu = _bind(user, "TrackPopupMenuEx", w.BOOL,
                                 w.HMENU, w.UINT, c.c_int, c.c_int, w.HWND, c.c_void_p)
        metrics = _bind(user, "GetSystemMetrics", c.c_int, c.c_int)
        create_window = _bind(user, "CreateWindowExW", w.HWND, w.DWORD, w.LPCWSTR, w.LPCWSTR,
                              w.DWORD, c.c_int, c.c_int, c.c_int, c.c_int,
                              w.HWND, w.HMENU, w.HINSTANCE, c.c_void_p)
        self._destroy_window = _bind(user, "DestroyWindow", w.BOOL, w.HWND)

        root.update_idletasks()
        self._app_window = ancestor(root.winfo_id(), 2)  # GA_ROOT gets Tk's wrapper.
        self._taskbar_created = register_message("TaskbarCreated")
        if not self._app_window or not self._taskbar_created:
            raise OSError("Could not attach Smoke Signal to the notification area.")
        # A hidden top-level WS_EX_TOOLWINDOW | WS_POPUP receives Explorer broadcasts.
        self._window = create_window(0x80, "Static", "Smoke Signal",
                                     0x80000000, 0, 0, 0, 0, None, None, None, None)
        if not self._window:
            raise OSError("Could not create the Smoke Signal notification window.")

        self._data = NotifyIconData(
            size=c.sizeof(NotifyIconData), window=self._window, id=1,
            flags=NIF_MESSAGE | NIF_ICON | NIF_TIP | NIF_SHOWTIP,
            callback=TRAY_CALLBACK, tip="Smoke Signal",
        )
        # IMAGE_ICON, SM_CXSMICON, SM_CYSMICON, LR_LOADFROMFILE
        self._data.icon = load_image(None, str(icon_path), 1, metrics(49), metrics(50), 0x10)
        self._callback = subclass_proc(self._window_proc)
        self._menu = create_menu()
        if (not self._data.icon or not self._menu
                or not append_menu(self._menu, 0, SHOW, "Show")
                or not append_menu(self._menu, 0, EXIT, "Exit")
                or not set_subclass(self._window, self._callback, 1, 0)):
            self.close()
            raise OSError("Could not initialize the Smoke Signal notification icon.")
        self._subclass_installed = True
        root.bind("<Unmap>", self._on_unmap, add="+")
        self._poll = root.after(50, self._process_events)

    def _window_proc(self, hwnd, message, wparam, lparam, _subclass_id, _reference):
        if message == TRAY_CALLBACK:
            if self._hidden:
                self._handle_tray_event(wparam, lparam & 0xFFFF)
            return 0
        elif message == self._taskbar_created and self._hidden:
            self._taskbar_changed = True
        return self._def_subclass(hwnd, message, wparam, lparam)

    def _handle_tray_event(self, wparam, event):
        if event in (WM_LBUTTONDBLCLK, NIN_KEYSELECT):
            self._pending_action = (self._show, ())
        elif event == (WM_CONTEXTMENU if self._version4 else WM_RBUTTONUP):
            point = w.POINT()
            if self._version4:
                point.x = c.c_short(wparam & 0xFFFF).value
                point.y = c.c_short((wparam >> 16) & 0xFFFF).value
            elif not self._cursor(c.byref(point)):
                return
            self._foreground(self._window)
            self._pending_action = (self._show_menu, (point.x, point.y))

    def _process_events(self):
        # Native callbacks record events without entering Tcl from inside Win32.
        self._poll = None
        if self._taskbar_changed:
            self._taskbar_changed = False
            self._recreate_icon()
        pending, self._pending_action = self._pending_action, None
        if pending:
            action, args = pending
            action(*args)
        if not self._closed:
            self._poll = self.root.after(50, self._process_events)

    def _register_icon(self, *, recreate=False):
        data = c.byref(self._data)
        if not (self._notify(NIM_ADD, data) or (recreate and self._notify(NIM_MODIFY, data))):
            return False
        self._data.version = 4
        self._version4 = bool(self._notify(NIM_SETVERSION, data))
        return True

    def _on_unmap(self, event):
        if event.widget is self.root and self.root.state() == "iconic":
            self.hide()

    def hide(self, *, before_hide=None):
        if self._closed:
            return False
        if self._hidden:
            return True
        if not self._register_icon():
            return False

        # GWL_STYLE retains WS_MAXIMIZE while the window is iconic.
        self._restore_zoomed = bool(self._window_style(self._app_window, -16) & 0x01000000)
        if before_hide is not None:
            before_hide()
        self._hidden = True
        self.root.withdraw()
        return True

    def _recreate_icon(self):
        if self._hidden and not self._register_icon(recreate=True):
            self._show()

    def _show(self):
        if not self._hidden:
            return
        self._hidden = False
        if self._restore_zoomed:
            self.root.state("zoomed")
        else:
            self.root.deiconify()
        self._foreground(self._app_window)
        self._notify(NIM_DELETE, c.byref(self._data))

    def _show_menu(self, x, y):
        if not self._hidden:
            return
        # TPM_RIGHTBUTTON | TPM_NONOTIFY | TPM_RETURNCMD
        action = self._track_menu(self._menu, 0x0182, x, y, self._window, None)
        if not self._hidden:
            return
        self._post(self._window, 0, 0, 0)  # WM_NULL completes popup dismissal.
        if action == SHOW:
            self._show()
        elif action == EXIT:
            self._exit_app()
        else:
            self._notify(NIM_SETFOCUS, c.byref(self._data))

    def close(self):
        if self._closed:
            return
        self._closed = True
        if self._poll is not None:
            self.root.after_cancel(self._poll)
        if self._hidden:
            self._hidden = False
            self._notify(NIM_DELETE, c.byref(self._data))
        if self._subclass_installed:
            self._remove_subclass(self._window, self._callback, 1)
        self._destroy_window(self._window)
        if self._menu:
            self._destroy_menu(self._menu)
        if self._data.icon:
            self._destroy_icon(self._data.icon)
