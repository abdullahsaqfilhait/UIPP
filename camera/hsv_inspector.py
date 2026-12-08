"""HSV inspector: click on the live image to see a pixel's BGR and HSV values."""
import cv2

from camera_config import camera_from_config

WINDOW = "HSV inspector"
clicked = None          # (x, y) of the last click; None until you click


def on_mouse(event, x, y, flags, param):
    """OpenCV calls this whenever the mouse does something in the window."""
    global clicked
    if event == cv2.EVENT_LBUTTONDOWN:
        clicked = (x, y)


def draw_text(img, text, pos):
    """Readable text: thick black outline, thin white text on top."""
    cv2.putText(img, text, pos, cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 5)
    cv2.putText(img, text, pos, cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)


cam = camera_from_config()
if not cam.open():
    raise SystemExit

delay = int(1000 / cam.fps) if cam.kind == "file" else 1

cv2.namedWindow(WINDOW, cv2.WINDOW_NORMAL)
cv2.resizeWindow(WINDOW, 1280, 720)
cv2.setMouseCallback(WINDOW, on_mouse)
print("Click to inspect a pixel.  Space = freeze/unfreeze.  q = quit.")

frozen = False
frame = None

while True:
    if not frozen or frame is None:
        new_frame = cam.read()
        if new_frame is None:
            print("No more frames.")
            break
        frame = new_frame

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    display = frame.copy()

    if clicked is not None:
        x, y = clicked
        b, g, r = frame[y, x]          # pixel access: [y, x]
        h, s, v = hsv[y, x]
        cv2.circle(display, (x, y), 10, (255, 255, 255), 2)   # drawing: (x, y)
        draw_text(display, f"BGR = ({b}, {g}, {r})", (10, 40))
        draw_text(display, f"HSV = ({h}, {s}, {v})", (10, 80))

    if frozen:
        draw_text(display, "FROZEN", (10, 120))

    cv2.imshow(WINDOW, display)

    key = cv2.waitKey(delay) & 0xFF
    if key == ord("q"):
        break
    elif key == ord(" "):
        frozen = not frozen

cam.close()
cv2.destroyAllWindows()
