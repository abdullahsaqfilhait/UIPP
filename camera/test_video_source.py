import glob

import cv2

from camera_source import CameraSource

LOOP = True   # Test A: False | Test B: True

# Find the newest recording from capture.py
videos = sorted(glob.glob("data/captures/*.mp4"))
if not videos:
    print("No videos found in data/captures. Record one with capture.py first.")
    raise SystemExit
path = "data/captures/video_20261205_122401_808.mp4"

cam = CameraSource(path, loop=LOOP)
print("Kind:", cam.kind)
if not cam.open():
    raise SystemExit

delay = int(1000 / cam.fps)     # milliseconds to wait between frames
print(f"Video FPS: {cam.fps:.1f} -> waiting {delay} ms per frame")

while True:
    frame = cam.read()
    if frame is None:
        print("End of video.")
        break
    cv2.imshow("Video source test", frame)
    if cv2.waitKey(delay) & 0xFF == ord("q"):
        break

print("Frames read:", cam.frame_count)
cam.close()
cv2.destroyAllWindows()