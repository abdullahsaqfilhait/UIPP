import glob

import cv2

# --- Load the newest snapshot ---
paths = sorted(glob.glob("data/captures/*.png"))
if not paths:
    print("No snapshots found. Take one with capture.py (press s).")
    raise SystemExit
img = cv2.imread(paths[-1])
print("File:", paths[-1])

# --- 1. The image is a grid of numbers ---
print("Shape:", img.shape)              # (height, width, channels)
print("Value type:", img.dtype)
h, w = img.shape[:2]
print(f"Height: {h} px | Width: {w} px | Pixels: {h * w}")

# --- 2. Read one pixel: [y, x] = [row, column] ---
cy, cx = h // 2, w // 2
b, g, r = img[cy, cx]
print(f"Centre pixel at x={cx}, y={cy}:  B={b}  G={g}  R={r}")

# --- 3. Change pixels: paint the top-left 50x50 square white ---
edited = img.copy()
edited[0:50, 0:50] = (255, 255, 255)

# --- 4. Crop the middle half of the image ---
crop = img[h // 4 : 3 * h // 4, w // 4 : 3 * w // 4]
print("Crop shape:", crop.shape)

# --- 5. Draw: (x, y) order for drawing! ---
cv2.rectangle(edited, (w // 4, h // 4), (3 * w // 4, 3 * h // 4), (0, 255, 0), 3)
cv2.circle(edited, (cx, cy), 10, (0, 0, 255), -1)

cv2.imshow("Original", img)
cv2.imshow("Edited", edited)
cv2.imshow("Crop", crop)
print("Click an image window and press any key to close.")
cv2.waitKey(0)                           # 0 = wait forever for a key
cv2.destroyAllWindows()