import time

import cv2

from camera_source import CameraSource

RTSP_URL = "rtsp://172.18.1.116:554/stream"   # the address shown in the phone app

cam = CameraSource(RTSP_URL)
print("Kind:", cam.kind)
if not cam.open():
    raise SystemExit

prev_time = time.perf_counter()
fps = 0.0

while True:
    frame = cam.read()
    if frame is None:
        print("Stream ended.")
        break

    now = time.perf_counter()
    instant_fps = 1.0 / (now - prev_time)
    prev_time = now
    fps = instant_fps if fps == 0.0 else 0.9 * fps + 0.1 * instant_fps

    display = frame.copy()
    cv2.putText(display, f"FPS: {fps:.1f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("RTSP test", display)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

print("Frames read:", cam.frame_count)
cam.close()
cv2.destroyAllWindows()