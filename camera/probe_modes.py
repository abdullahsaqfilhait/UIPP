import time
import cv2

CAMERA_INDEX = 1  # 1 = USB webcam, 0 = built-in

RESOLUTIONS = [(640, 480), (1280, 720), (1920, 1080), (2560, 1440), (3840, 2160)]
TARGET_FPS = [30, 60]


def test_mode(width, height, fps, use_mjpg):
    cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)  # DirectShow backend (Windows)
    if use_mjpg:
        cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    cap.set(cv2.CAP_PROP_FPS, fps)

    for _ in range(10):        # warm-up: let the camera settle
        cap.read()

    frames = 0
    start = time.perf_counter()
    while time.perf_counter() - start < 2:   # measure for 2 seconds
        ok, _ = cap.read()
        if ok:
            frames += 1
    real_fps = frames / (time.perf_counter() - start)

    real_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    real_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()
    return real_w, real_h, real_fps


print(f"Testing camera {CAMERA_INDEX} ... this takes about 1-2 minutes.\n")
print(f"{'Mode':<6} {'Requested':<16} {'Got':<12} {'Real FPS':>8}")
print("-" * 46)
for use_mjpg in (False, True):
    mode = "MJPG" if use_mjpg else "RAW"
    for (w, h) in RESOLUTIONS:
        for fps in TARGET_FPS:
            rw, rh, rfps = test_mode(w, h, fps, use_mjpg)
            print(f"{mode:<6} {f'{w}x{h} @{fps}':<16} {f'{rw}x{rh}':<12} {rfps:>8.1f}")