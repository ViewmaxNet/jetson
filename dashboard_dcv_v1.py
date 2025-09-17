import cv2
import numpy as np

urls = [
    "rtsp://root:S3curic0m@192.168.1.19:9000/axis-media/media.amp?streamprofile=Profile_2",
    "rtsp://root:S3curic0m@192.168.1.32:9001/axis-media/media.amp?streamprofile=Profile_2",
    "rtsp://root:S3curic0m@192.168.1.23:9002/axis-media/media.amp?streamprofile=Profile_2",
]

caps = [cv2.VideoCapture(u, cv2.CAP_FFMPEG) for u in urls]

def read_frame(cap, size=(640, 360)):
    ok, frame = cap.read()
    if not ok or frame is None:
        return np.zeros((size[1], size[0], 3), dtype=np.uint8)
    return cv2.resize(frame, size)

while True:
    frames = [read_frame(c) for c in caps]
    # 2x2 grid: [0 1; 2 _]
    row1 = np.hstack(frames[0:2])
    row2 = np.hstack([frames[2], np.zeros_like(frames[2])])
    grid = np.vstack([row1, row2])

    cv2.imshow("3-Cam RTSP", grid)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

for c in caps:
    c.release()
cv2.destroyAllWindows()

