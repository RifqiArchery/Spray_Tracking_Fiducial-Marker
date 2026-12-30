
from vision_tracking import VisionTracker
from esp32_controller import ESP32Controller
from spray_game import SprayGame

import pygame

# ======================================
# CONFIGURATION
# ======================================

CAMERA_INDEX = 0
ESP32_PORT = "COM8"

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# ======================================
# INITIALIZATION
# ======================================

vision = None
controller = None

try:
    vision = VisionTracker(
        camera_index=CAMERA_INDEX,
        marker_id=0,
        flip=False
    )
    print("Vision initialized")
except Exception as e:
    print("Vision error:", e)

try:
    controller = ESP32Controller(
        port=ESP32_PORT
    )
except Exception as e:
    print("ESP32 error:", e)

game = SprayGame(
    width=SCREEN_WIDTH,
    height=SCREEN_HEIGHT
)

print("GAME STARTED")
print("SPACE = Color")
print("C = Clear")
print("UP/DOWN = Brush size")
print("ESC = Exit")

# ======================================
# MAIN LOOP
# ======================================

try:
    while game.running:

        # Camera tracking
        position = None

        if vision is not None:
            try:
                position, frame = vision.update()
            except Exception as e:
                print("Tracking error:", e)

        # ESP32 input
        spray = False

        if controller is not None:
            try:
                spray = controller.update()
            except Exception as e:
                print("Controller error:", e)

        # Send to game
        game.set_input(position, spray)

        # Render game
        game.render()

finally:

    if vision is not None:
        vision.release()

    if controller is not None:
        controller.release()

    game.close()

    print("GAME STOPPED")
