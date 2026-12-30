
import serial
import time


class ESP32Controller:

    def __init__(self, port="COM8", baudrate=115200):

        self.port = port
        self.baudrate = baudrate

        self.serial = None
        self.spray_pressed = False

        try:
            self.serial = serial.Serial(
                port,
                baudrate,
                timeout=0.001
            )

            time.sleep(2)

            self.serial.reset_input_buffer()

            print(f"ESP32 connected: {port}")

        except serial.SerialException as error:

            print(f"ESP32 connection failed: {error}")

    def update(self):

        if self.serial is None:
            return False

        try:

            while self.serial.in_waiting:

                line = self.serial.readline().decode(
                    "utf-8",
                    errors="ignore"
                ).strip()

                if line == "SPRAY:1":
                    self.spray_pressed = True

                elif line == "SPRAY:0":
                    self.spray_pressed = False

        except (serial.SerialException, OSError):
            self.spray_pressed = False

        return self.spray_pressed

    def release(self):

        if self.serial and self.serial.is_open:
            self.serial.close()
