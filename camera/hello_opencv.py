import cv2

cap = cv2.VideoCapture(1)  # 0 = first camera on the laptop

if not cap.isOpened():
    print("Could not open the camera. Try changing 0 to 1.")
    raise SystemExit

print("Camera opened. Press 'q' in the video window to quit.")

while True:
    ok, frame = cap.read()                 # grab one frame
    if not ok:
        print("Could not read a frame.")
        break

    cv2.putText(frame, "Hello World", (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
    cv2.imshow("Hello OpenCV", frame)      # show it in a window

    if cv2.waitKey(1) & 0xFF == ord("q"):  # press q to quit
        break

cap.release()
cv2.destroyAllWindows()