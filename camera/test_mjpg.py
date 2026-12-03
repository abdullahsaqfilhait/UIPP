import time
import cv2

CAMERA_INDEX = 1
W, H, FPS = 1920, 1080, 30

BACKENDS = {"DSHOW": cv2.CAP_DSHOW, "MSMF": cv2.CAP_MSMF}


def fourcc_to_text(value):
    """Turn the camera's format code (a number) into text like 'MJPG' or 'YUY2'."""
    v = int(value)
    return "".join(chr((v >> 8 * i) & 0xFF) for i in range(4))


def test(backend_name, fourcc_first):
    cap = cv2.VideoCapture(CAMERA_INDEX, BACKENDS[backend_name])
    mjpg = cv2.VideoWriter_fourcc(*"MJPG")

    if fourcc_first:
        cap.set(cv2.CAP_PROP_FOURCC, mjpg)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, W)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, H)
    cap.set(cv2.CAP_PROP_FPS, FPS)
    if not fourcc_first:
        cap.set(cv2.CAP_PROP_FOURCC, mjpg)

    for _ in range(10):
        cap.read()
    frames, start = 0, time.perf_counter()
    while time.perf_counter() - start < 2:
        ok, _ = cap.read()
        frames += ok
    real_fps = frames / (time.perf_counter() - start)

    fmt = fourcc_to_text(cap.get(cv2.CAP_PROP_FOURCC))
    size = f"{int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}x{int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}"
    cap.release()
    return size, fmt, real_fps


print(f"{'Backend':<8} {'Order':<14} {'Got':<11} {'Format':<7} {'FPS':>5}")
print("-" * 49)
for backend in BACKENDS:
    for fourcc_first in (True, False):
        order = "format first" if fourcc_first else "format last"
        size, fmt, fps = test(backend, fourcc_first)
        print(f"{backend:<8} {order:<14} {size:<11} {fmt:<7} {fps:>5.1f}")
        