"""CameraSource: one way to get frames from any camera source."""
from pathlib import Path

import cv2

from camera_utils import open_camera


class CameraSource:
    def __init__(self, source, width=1280, height=720, fps=30, loop=False):
        self.source = source
        self.width = width
        self.height = height
        self.fps = fps
        self.loop = loop
        self.kind = self._detect_kind(source)
        self.cap = None            # no camera connected yet
        self.frame_count = 0

    def _detect_kind(self, source):
        """Work out the type of source from what it looks like."""
        if isinstance(source, int):
            return "webcam"
        if str(source).startswith("rtsp://"):
            return "rtsp"
        return "file"

    def open(self):
        """Connect to the source. Returns True on success, False on failure."""
        if self.kind == "webcam":
            self.cap = open_camera(self.source, self.width, self.height, self.fps)
        elif self.kind == "file":
            if not Path(self.source).exists():
                print(f"Video file not found: {self.source}")
                return False
            self.cap = cv2.VideoCapture(str(self.source))
        else:
            print(f"Source type '{self.kind}' is not supported yet.")
            return False

        if not self.cap.isOpened():
            print(f"Could not open {self.kind}: {self.source}")
            self.cap = None
            return False

        if self.kind == "file":
            # Use the video's own speed (fall back to the default if it reports 0)
            self.fps = self.cap.get(cv2.CAP_PROP_FPS) or self.fps

        print(f"Opened {self.kind} {self.source} at {self.actual_size()}")
        return True

    def is_open(self):
        """True if a camera object exists AND it is connected."""
        return self.cap is not None and self.cap.isOpened()

    def read(self):
        """Return the next frame, or None if there is none."""
        if not self.is_open():
            return None
        ok, frame = self.cap.read()

        # End of a video file: rewind and continue if looping is on
        if not ok and self.kind == "file" and self.loop:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ok, frame = self.cap.read()

        if not ok:
            return None
        self.frame_count += 1
        return frame

    def actual_size(self):
        """The resolution the source is really using, e.g. '1280x720'."""
        if not self.is_open():
            return None
        w = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        return f"{w}x{h}"

    def close(self):
        """Disconnect cleanly."""
        if self.cap is not None:
            self.cap.release()
            self.cap = None