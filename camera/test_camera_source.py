import cv2

from camera_source import CameraSource

CAMERA_INDEX = 0   # Mac: 0 | TR-06: 1 (USB webcam)

cam = CameraSource(CAMERA_INDEX, 1920, 1080, 30)
print("Kind:", cam.kind)
print("Open before open():", cam.is_open())

if not cam.open():
    raise SystemExit

print("Open after open():", cam.is_open())

while True:
    frame = cam.read()
    if frame is None:
        print("No more frames.")
        break
    cv2.imshow("CameraSource test", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

print("Frames read:", cam.frame_count)
cam.close()
print("Open after close():", cam.is_open())
cv2.destroyAllWindows()