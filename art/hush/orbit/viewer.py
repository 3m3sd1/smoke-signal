"""Interactive informed inspection of a Hush orbit manifest. Requires Pillow and Tk."""
import argparse
import hashlib
import io
import json
import math
import os
from pathlib import Path
import time
import tkinter as tk
from tkinter import ttk, messagebox

from PIL import Image, ImageTk


def view(item):
    return item["azimuth"], item["elevation"]


def identity(item):
    return (*view(item), item["frame"])


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Review:
    """Resume only evidence for this exact manifest and reviewer."""

    def __init__(self, path, reviewer):
        self.path = path
        data = path.read_bytes()
        self.manifest = m = json.loads(data)
        self.header = dict(schema=1, manifest_sha256=digest(data), reviewer=reviewer.strip())
        if m["schema"] != 1 or not self.header["reviewer"] or not m["images"]:
            raise ValueError("Expected a v1 manifest with images and a named reviewer.")
        self.fps = float(m["fps"])
        if not math.isfinite(self.fps) or self.fps <= 0:
            raise ValueError("Invalid frame rate.")
        self.frames = {}
        self.items = {}
        for item in sorted(m["images"], key=lambda x: (x["elevation"], x["azimuth"], x["frame"])):
            if identity(item) in self.items:
                raise ValueError(f"Duplicate image {identity(item)}")
            self.items[identity(item)] = item
            self.frames.setdefault(view(item), []).append(item["frame"])
        self.destination = path.with_name("reviews.json")
        self.journal = path.with_name("reviews.pending")
        self.records = {"images": {}, "motion": {}}
        if self.destination.exists():
            saved = json.loads(self.destination.read_bytes())
            self.check_header(saved)
            for kind in self.records:
                for row in saved[kind]:
                    self.insert(kind, row)
        if self.journal.exists():
            pending = self.journal.read_bytes().splitlines()
            # If replacement succeeded but cleanup was interrupted, the
            # snapshot already contains the final version of each pending row.
            resolved = set()
            for line in reversed(pending):
                entry = json.loads(line)
                self.check_header(entry)
                kind, row = entry["kind"], entry["row"]
                key = identity(row) if kind == "images" else view(row)
                if key not in resolved:
                    self.insert(kind, row)
                    resolved.add(key)
            self.snapshot()
        self.pending = 0

    def check_header(self, saved):
        if any(saved.get(k) != v for k, v in self.header.items()):
            raise ValueError("Review belongs to another manifest or reviewer.")

    def read(self, key):
        item = self.items[key]
        data = (self.path.parent / item["path"]).read_bytes()
        if digest(data) != item["sha256"]:
            raise ValueError(f"Changed PNG at {key}. Generate a new manifest.")
        with Image.open(io.BytesIO(data), formats=["PNG"]) as image:
            return image.convert("RGBA")

    def insert(self, kind, row):
        key = identity(row) if kind == "images" else view(row)
        if view(row) not in self.frames or (
            kind == "images" and self.items[key]["sha256"] != row["sha256"]
        ):
            raise ValueError(f"Unknown or stale review {key}")
        old = self.records[kind].get(key)
        fields = ("whole", "detail") if kind == "images" else ("verdict",)
        for field in fields:
            if row[field] not in ("pass", "fail", "unverified"):
                raise ValueError("Choose a verdict for each check.")
            if old and old[field] != "unverified" and old[field] != row[field]:
                raise ValueError(f"Recorded {field} decision is final.")
        if kind == "motion" and row["verdict"] == "pass" and not row["continuous"]:
            raise ValueError("Replay the sequence continuously before passing it.")
        if any(row[field] != "pass" for field in fields) and not row["note"].strip():
            raise ValueError("Describe the finding or coverage gap in the note.")
        self.records[kind][key] = row

    def save(self, kind, row):
        # A full 547-frame route has 39,384 images. Avoid rewriting that
        # entire record per click. Replace the short pending journal atomically.
        previous = self.journal.read_bytes() if self.journal.exists() else b""
        entry = json.dumps(dict(self.header, kind=kind, row=row)).encode()
        key = identity(row) if kind == "images" else view(row)
        old = self.records[kind].get(key)
        self.insert(kind, row)
        try:
            self.replace(self.journal, previous + entry + b"\n")
        except OSError:
            if old is None:
                del self.records[kind][key]
            else:
                self.records[kind][key] = old
            raise
        self.pending += 1
        if self.pending >= 50:
            self.snapshot()

    @staticmethod
    def replace(path, data):
        temp = path.with_suffix(path.suffix + ".tmp")
        temp.write_bytes(data)
        os.replace(temp, path)

    def snapshot(self):
        saved = dict(self.header, **{k: list(v.values()) for k, v in self.records.items()})
        self.replace(self.destination, json.dumps(saved, separators=(",", ":")).encode())
        self.journal.unlink(missing_ok=True)
        self.pending = 0


def zoom_crop(image, x, y, size, magnification):
    span = min(*image.size, round(size / magnification))
    left = min(max(round(x * image.width - span / 2), 0), image.width - span)
    top = min(max(round(y * image.height - span / 2), 0), image.height - span)
    return image.crop((left, top, left + span, top + span)).resize(
        (size, size), Image.Resampling.NEAREST
    )


def sequence(review, angle):
    m = review.manifest
    frames = review.frames[angle]
    if frames != list(range(m["start"], m["end"] + 1)):
        raise ValueError("Motion requires all frames in this view.")
    return frames + (frames[:1] if m.get("loop") else [])


class Viewer:
    def __init__(self, root, review):
        self.root, self.review = root, review
        self.size = min(520, (root.winfo_screenwidth() - 64) // 2, root.winfo_screenheight() - 320)
        self.angles = list(review.frames)
        self.keys = list(review.items)
        self.index = {key: i for i, key in enumerate(self.keys)}
        self.playing = False
        self.zoom = 2
        m = review.manifest
        root.title(f"Hush orbit | {m['route']} | {m['version']} | {review.header['reviewer']}"
                   + (" | DIAGNOSTIC" if m["diagnostic"] else ""))
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.bind("<Escape>", self.stop)
        root.bind("<Unmap>", self.stop)
        nav = ttk.Frame(root)
        nav.pack(pady=6)
        self.angle = ttk.Combobox(nav, width=24, state="readonly",
                                  values=[f"Az {a}°   El {e}°" for a, e in self.angles])
        self.angle.pack(side="left")
        self.angle.bind("<<ComboboxSelected>>", self.jump)
        self.frame = ttk.Combobox(nav, width=7, state="readonly")
        self.frame.pack(side="left")
        self.frame.bind("<<ComboboxSelected>>", self.jump)
        for label, action in [("Previous", lambda: self.step(-1)), ("Next", lambda: self.step(1)),
                              ("Next open", self.resume), ("Play view", self.play)]:
            ttk.Button(nav, text=label, command=action).pack(side="left")
        panels = ttk.Frame(root)
        panels.pack()
        self.whole = tk.Canvas(panels, width=self.size, height=self.size, bg="#45474c", highlightthickness=0)
        self.detail = tk.Canvas(panels, width=self.size, height=self.size, bg="#33353a", highlightthickness=0)
        self.whole.pack(side="left", padx=2)
        self.detail.pack(side="left", padx=2)
        self.whole.bind("<Button-1>", self.inspect)
        self.whole.bind("<B1-Motion>", self.inspect)
        self.whole.bind("<MouseWheel>", self.inspect)
        self.status = ttk.Label(root)
        self.status.pack(pady=4)
        self.choices = {}
        self.controls = {}
        for field, label in [("whole", "Whole body"), ("detail", "Joint detail"), ("verdict", "Motion")]:
            line = ttk.Frame(root)
            line.pack()
            ttk.Label(line, text=label, width=16).pack(side="left")
            self.choices[field] = var = tk.StringVar()
            self.controls[field] = []
            for value in ("pass", "fail", "unverified"):
                button = ttk.Radiobutton(line, text=value, value=value, variable=var, width=12)
                button.pack(side="left")
                self.controls[field].append(button)
        self.note = ttk.Entry(root, width=70)
        self.note.pack(pady=6)
        actions = ttk.Frame(root)
        actions.pack()
        self.save_frame = ttk.Button(actions, text="Save frame and advance", command=lambda: self.save("images"))
        self.save_motion = ttk.Button(actions, text="Save motion", command=lambda: self.save("motion"))
        self.save_frame.pack(side="left")
        self.save_motion.pack(side="left")
        ttk.Button(actions, text="Close (submitted only)", command=self.close).pack(side="left")
        self.progress = ttk.Label(root)
        self.progress.pack(pady=5)
        self.key = self.keys[0]
        self.resume()

    def close(self):
        try:
            self.review.snapshot()
        except OSError as error:
            messagebox.showerror("Could not save reviews", str(error))
            return
        self.root.destroy()

    def jump(self, event):
        if self.playing:
            return
        angle = self.angles[self.angle.current()]
        frame = int(self.frame.get())
        if frame not in self.review.frames[angle]:
            frame = self.review.frames[angle][0]
        self.show((*angle, frame))

    def step(self, delta):
        if not self.playing:
            self.show(self.keys[(self.index[self.key] + delta) % len(self.keys)])

    def resume(self):
        if self.playing:
            return
        records = self.review.records
        retry = None
        for keys, kind, fields in [(self.keys, "images", ("whole", "detail")),
                                   (self.angles, "motion", ("verdict",))]:
            for key in keys:
                target = key if kind == "images" else (*key, self.review.frames[key][0])
                if key not in records[kind]:
                    self.show(target)
                    return
                if retry is None and any(records[kind][key][f] == "unverified" for f in fields):
                    retry = target
        if retry is not None:
            self.show(retry)
            return
        self.show(self.key)
        self.status.config(text="All decisions recorded. Check any failures and coverage gaps separately.")

    def enable(self, field, active):
        for button in self.controls[field]:
            button.config(state="normal" if active else "disabled")

    def reset(self):
        self.continuous = False
        self.inspected = False
        self.note.delete(0, tk.END)
        for field, var in self.choices.items():
            var.set("")
            self.enable(field, False)
        self.save_frame.config(state="disabled")
        self.save_motion.config(state="disabled")
        self.whole.delete("all")
        self.detail.delete("all")

    def show(self, key):
        self.reset()
        self.key = key
        angle = key[:2]
        self.angle.current(self.angles.index(angle))
        self.frame.config(values=self.review.frames[angle])
        self.frame.set(key[2])
        self.image = None
        try:
            self.image = self.review.read(key)
        except (ValueError, OSError) as error:
            self.status.config(text=str(error))
            return
        self.preview = self.photo(self.image)
        self.whole.create_image(0, 0, image=self.preview, anchor="nw")
        self.status.config(text="Click or drag over joints to inspect. Scroll to zoom. Add notes for failures or gaps.")
        records = self.review.records
        self.row = records["images"].get(key, {})
        self.motion = records["motion"].get(angle, {})
        self.choices["verdict"].set(self.motion.get("verdict", ""))
        self.note.insert(0, self.row.get("note", ""))
        for field in ("whole", "detail"):
            if self.row.get(field) in ("pass", "fail"):
                self.choices[field].set(self.row[field])
            elif field == "whole":
                self.enable(field, True)
        self.progress.config(text=f"Recorded {len(records['images'])}/{len(self.keys)} frames    "
                                  f"{len(records['motion'])}/{len(self.angles)} views    "
                                  f"{self.review.fps:g} fps    Esc stops playback")

    def photo(self, image):
        return ImageTk.PhotoImage(image.resize((self.size, self.size), Image.Resampling.LANCZOS))

    def inspect(self, event):
        if self.playing or self.image is None or self.continuous:
            return
        if event.delta:
            self.zoom = max(1, min(8, self.zoom * (2 if event.delta > 0 else .5)))
        self.crop = ImageTk.PhotoImage(zoom_crop(
            self.image, event.x / self.size, event.y / self.size, self.size, self.zoom
        ))
        self.detail.delete("all")
        self.detail.create_image(0, 0, image=self.crop, anchor="nw")
        self.inspected = True
        if self.row.get("detail") not in ("pass", "fail"):
            self.enable("detail", True)
        if not self.row or "unverified" in (self.row["whole"], self.row["detail"]):
            self.save_frame.config(state="normal")

    def save(self, kind):
        if self.playing:
            return
        row = dict(azimuth=self.key[0], elevation=self.key[1], note=self.note.get().strip())
        if kind == "images" and self.inspected:
            row.update(frame=self.key[2], sha256=self.review.items[self.key]["sha256"],
                       whole=self.choices["whole"].get(), detail=self.choices["detail"].get())
        elif kind == "motion" and self.continuous:
            row.update(continuous=True, verdict=self.choices["verdict"].get())
        else:
            return
        try:
            self.review.save(kind, row)
        except (ValueError, OSError) as error:
            messagebox.showwarning("Incomplete decision", str(error))
            return
        if kind == "images" and self.key[2] != self.review.frames[self.key[:2]][-1]:
            self.step(1)
        elif kind == "images" and not self.motion:
            self.show(self.key)
            self.status.config(text="End of view. Play the sequence to review motion.")
        else:
            self.resume()

    def stop(self, event=None):
        if self.playing:
            self.root.after_cancel(self.timer)
            self.finish(False)

    def play(self):
        if self.playing:
            return
        try:
            self.order = sequence(self.review, self.key[:2])
        except ValueError as error:
            messagebox.showwarning("Partial view", str(error))
            return
        self.reset()
        self.playing = True
        self.angle.config(state="disabled")
        self.frame.config(state="disabled")
        self.cache = []
        self.timer = self.root.after(1, self.load_next)

    def load_next(self):
        n = len(self.cache)
        if n < len(self.order):
            self.status.config(text=f"Loading frame {n+1}/{len(self.order)}. Esc cancels.")
            try:
                self.cache.append(self.photo(self.review.read((*self.key[:2], self.order[n]))))
            except (OSError, ValueError, MemoryError, tk.TclError) as error:
                self.finish(False)
                messagebox.showerror("Cannot load sequence", str(error))
                return
            self.timer = self.root.after(1, self.load_next)
            return
        self.status.config(text="Playing at route speed. Watch the whole sequence and any loop seam.")
        self.sprite = self.whole.create_image(0, 0, anchor="nw")
        self.start = time.perf_counter()
        self.tick(0)

    def tick(self, index):
        # Use absolute deadlines without skipping frames to catch up.
        fps = self.review.fps
        elapsed = time.perf_counter() - self.start
        if self.root.focus_displayof() is None or elapsed * fps - index >= 0.5:
            self.finish(False)
        elif index == len(self.cache):
            self.finish(True)
        else:
            self.whole.itemconfig(self.sprite, image=self.cache[index])
            self.root.update_idletasks()
            remaining = self.start + (index + 1) / fps - time.perf_counter()
            self.timer = self.root.after(max(1, round(1000 * remaining)), self.tick, index + 1)

    def finish(self, complete):
        self.playing = False
        self.cache.clear()
        self.angle.config(state="readonly")
        self.frame.config(state="readonly")
        self.show(self.key)
        if not complete:
            self.status.config(text="Interrupted or late playback. Keep this window active and replay.")
            return
        self.continuous = True
        self.enable("whole", False)
        self.note.delete(0, tk.END)
        self.note.insert(0, self.motion.get("note", ""))
        if self.motion.get("verdict") in ("pass", "fail"):
            self.status.config(text="Motion already recorded. Navigate to a frame to continue.")
        else:
            self.status.config(text="Judge motion only if you saw continuous playback. Note any gap or failure.")
            self.choices["verdict"].set("")
            self.enable("verdict", True)
            self.save_motion.config(state="normal")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--reviewer", required=True)
    args = parser.parse_args()
    # Prevent a second window from replacing an earlier review with a stale copy.
    with args.manifest.with_name("reviews.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        review = Review(args.manifest, args.reviewer)
        root = tk.Tk()
        Viewer(root, review)
        root.mainloop()
