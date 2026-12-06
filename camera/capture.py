"""Capture tool: live view, snapshots (s) and recordings (r) from any source."""
import time
from datetime import datetime
from pathlib import Path

import cv2

from camera_source import CameraSource

# --- Choose the source: change only this line ---
SOURCE = 0                                    # webcam number (Mac: 0 | TR-06: 1)
# SOURCE = "data/captures/video_XXXX.mp4"     # a video file
# SOURCE = "rtsp://172.18.1.116:554/stream"   # an IP camera / phone app

WIDTH, HEIGHT, FPS = 1920, 1080, 30           # requested (used by webcams only)
SAVE_DIR = Path("data/captures")
SAVE_DIR.mkdir(parents=True, exist_ok=True)


def timestamp():
    """Current time as text, e.g. 20261206_094512_123 (down to milliseconds)."""
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]


cam = CameraSource(SOURCE, WIDTH, HEIGHT, FPS, loop=True)
if not cam.open():
    raise SystemExit

# Video files must be slowed down to real speed; live sources pace themselves
delay = int(1000 / cam.fps) if cam.kind == "file" else 1

print("Keys:  s = snapshot   r = start/stop recording   q = quit")
cv2.namedWindow("Capture", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Capture", 1280, 720)

writer = None          # the video recorder; None means "not recording"
prev_time = time.perf_counter()
fps = 0.0

while True:
    frame = cam.read()
    if frame is None:
        print("No more frames.")
        break

    # --- FPS measurement ---
    now = time.perf_counter()
    instant_fps = 1.0 / (now - prev_time)
    prev_time = now
    fps = instant_fps if fps == 0.0 else 0.9 * fps + 0.1 * instant_fps

    # --- Record the CLEAN frame (before any text is drawn) ---
    if writer is not None:
        writer.write(frame)

    # --- Draw info on a COPY, only for the screen ---
    display = frame.copy()
    h, w = frame.shape[:2]
    cv2.putText(display, f"{cam.kind.upper()}  FPS: {fps:.1f}  {w}x{h}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
    if writer is not None:
        cv2.circle(display, (w - 60, 50), 20, (0, 0, 255), -1)       # red dot
        cv2.putText(display, "REC", (w - 160, 62),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

    cv2.imshow("Capture", display)

    # --- Keyboard controls ---
    key = cv2.waitKey(delay) & 0xFF
    if key == ord("q"):
        break

    elif key == ord("s"):
        path = SAVE_DIR / f"frame_{timestamp()}.png"
        cv2.imwrite(str(path), frame)
        print(f"Snapshot saved: {path}")

    elif key == ord("r"):
        if writer is None:
            path = SAVE_DIR / f"video_{timestamp()}.mp4"
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(str(path), fourcc, cam.fps, (w, h))
            print(f"Recording started: {path}")
        else:
            writer.release()
            writer = None
            print("Recording stopped.")

# --- Clean up ---
if writer is not None:
    writer.release()
cam.close()
cv2.destroyAllWindows()