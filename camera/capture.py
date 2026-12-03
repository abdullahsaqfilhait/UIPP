import time
from datetime import datetime
from pathlib import Path

import cv2

CAMERA_INDEX = 1                      # 1 = USB webcam
WIDTH, HEIGHT, FPS = 1920, 1080, 30
SAVE_DIR = Path("data/captures")
SAVE_DIR.mkdir(parents=True, exist_ok=True)   # create the folder if missing


def timestamp():
    """Current time as text, e.g. 20261203_121805_123 (down to milliseconds)."""
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]


# --- Open the camera (settings we found in Step 1) ---
cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_MSMF)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)
cap.set(cv2.CAP_PROP_FPS, FPS)
if not cap.isOpened():
    print(f"Could not open camera {CAMERA_INDEX}.")
    raise SystemExit

print("Keys:  s = snapshot   r = start/stop recording   q = quit")

cv2.namedWindow("Capture", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Capture", 1280, 720)

writer = None          # the video recorder; None means "not recording"
prev_time = time.perf_counter()
fps = 0.0

while True:
    ok, frame = cap.read()
    if not ok:
        print("Could not read a frame.")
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
    cv2.putText(display, f"FPS: {fps:.1f}  {w}x{h}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
    if writer is not None:
        cv2.circle(display, (w - 60, 50), 20, (0, 0, 255), -1)       # red dot
        cv2.putText(display, "REC", (w - 160, 62),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

    cv2.imshow("Capture", display)

    # --- Keyboard controls ---
    key = cv2.waitKey(1) & 0xFF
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
            writer = cv2.VideoWriter(str(path), fourcc, FPS, (w, h))
            print(f"Recording started: {path}")
        else:
            writer.release()
            writer = None
            print("Recording stopped.")

# --- Clean up ---
if writer is not None:
    writer.release()
cap.release()
cv2.destroyAllWindows()