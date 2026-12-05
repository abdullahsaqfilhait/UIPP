"""Helpers for opening cameras the same way on Windows, macOS and Linux."""
import sys

import cv2


def pick_backend():
    """Choose the best OpenCV camera backend for this operating system."""
    if sys.platform.startswith("win"):
        return cv2.CAP_MSMF           # Windows: Media Foundation
    if sys.platform == "darwin":
        return cv2.CAP_AVFOUNDATION   # macOS: AVFoundation
    return cv2.CAP_V4L2               # Linux: Video4Linux


def open_camera(index, width, height, fps):
    """Open a camera with the right backend and request a resolution and FPS."""
    cap = cv2.VideoCapture(index, pick_backend())

    if sys.platform.startswith("win"):
        # On Windows we found MJPG is needed for 1080p @ 30 FPS
        cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    cap.set(cv2.CAP_PROP_FPS, fps)
    return cap