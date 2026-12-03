import time
import cv2

CAMERA_INDEX = 1          # 1 = USB webcam
WIDTH, HEIGHT, FPS = 1920, 1080, 30

cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_MSMF)   # Media Foundation backend
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)
cap.set(cv2.CAP_PROP_FPS, FPS)

if not cap.isOpened():
    print(f"Could not open camera {CAMERA_INDEX}.")
    raise SystemExit

# Ask the camera what resolution it is using
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print(f"Camera {CAMERA_INDEX} opened at {width}x{height}. Press 'q' to quit.")

prev_time = time.perf_counter()
fps = 0.0
cv2.namedWindow("Live Preview", cv2.WINDOW_NORMAL)   # resizable window
cv2.resizeWindow("Live Preview", 1280, 720)          # display size only

while True:
    ok, frame = cap.read()
    if not ok:
        print("Could not read a frame.")
        break

    # --- FPS measurement ---
    now = time.perf_counter()
    instant_fps = 1.0 / (now - prev_time)   # rate for this one frame
    prev_time = now
    if fps == 0.0:
        fps = instant_fps                   # first frame: start from the real value
    else:
        fps = 0.9 * fps + 0.1 * instant_fps # smooth it so it doesn't jump around

    # --- Draw info on the frame ---
    cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"{width}x{height}", (10, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Live Preview", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()