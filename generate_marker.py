
import cv2
from pathlib import Path

OUTPUT = Path("markers")
OUTPUT.mkdir(exist_ok=True)

dictionary = cv2.aruco.getPredefinedDictionary(
    cv2.aruco.DICT_4X4_50
)

marker = cv2.aruco.generateImageMarker(
    dictionary,
    0,       # Marker ID
    800      # Resolusi gambar
)

# Tambahkan margin putih
marker = cv2.copyMakeBorder(
    marker,
    100, 100, 100, 100,
    cv2.BORDER_CONSTANT,
    value=255
)

cv2.imwrite(str(OUTPUT / "spray_marker_0.png"), marker)

print("Marker berhasil dibuat!")
