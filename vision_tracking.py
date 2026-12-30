
import cv2
import numpy as np


class VisionTracker:

    def __init__(
        self,
        camera_index=1,
        marker_id=0,
        width=1280,
        height=720,
        flip=False
    ):
        self.camera_index = camera_index
        self.marker_id = marker_id
        self.width = width
        self.height = height
        self.flip = flip

        self.cap = cv2.VideoCapture(camera_index)

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        self.dictionary = cv2.aruco.getPredefinedDictionary(
            cv2.aruco.DICT_4X4_50
        )

        self.parameters = cv2.aruco.DetectorParameters()

        self.detector = cv2.aruco.ArucoDetector(
            self.dictionary,
            self.parameters
        )

        self.position = None
        self.smoothing = 0.25

    def update(self):

        ret, frame = self.cap.read()

        if not ret:
            return None, None

        if self.flip:
            frame = cv2.flip(frame, 1)

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        corners, ids, rejected = self.detector.detectMarkers(gray)

        if ids is not None:

            for i, detected_id in enumerate(ids.flatten()):

                if detected_id != self.marker_id:
                    continue

                marker = corners[i][0]

                center = np.mean(marker, axis=0)

                raw_x = 1.0 - (center[0] / frame.shape[1])
                raw_y = center[1] / frame.shape[0]

                target = np.array(
                    [raw_x, raw_y],
                    dtype=np.float32
                )

                if self.position is None:
                    self.position = target
                else:
                    self.position = (
                        self.smoothing * target
                        + (1 - self.smoothing) * self.position
                    )

                x = float(np.clip(self.position[0], 0, 1))
                y = float(np.clip(self.position[1], 0, 1))

                cv2.aruco.drawDetectedMarkers(
                    frame,
                    [corners[i]],
                    np.array([[detected_id]])
                )

                px = int(x * frame.shape[1])
                py = int(y * frame.shape[0])

                cv2.circle(
                    frame,
                    (px, py),
                    8,
                    (0, 255, 0),
                    -1
                )

                return (x, y), frame

        self.position = None
        return None, frame

    def release(self):
        self.cap.release()
