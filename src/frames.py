"""Sample representative frames from video files."""
import cv2


def sample_frames(video_path, interval_seconds=1.0):
    capture = cv2.VideoCapture(video_path)
    fps = capture.get(cv2.CAP_PROP_FPS) or 25.0
    step = max(1, int(fps * interval_seconds))
    frames = []
    index = 0
    while True:
        ok, frame = capture.read()
        if not ok:
            break
        if index % step == 0:
            frames.append((index / fps, frame))
        index += 1
    capture.release()
    return frames
