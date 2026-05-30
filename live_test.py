import board
import busio
from adafruit_pca9685 import PCA9685
import time

i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)
pca.frequency = 50  # 50Hz = 20ms period

# SimonK arm sequence: hold 1000µs for ~3-4 seconds
# At 50Hz, period = 20,000µs
# Duty cycle = (pulse_us / 20000) * 65535
def us_to_duty(pulse_us):
    return int((pulse_us / 20000.0) * 65535)

THROTTLE_ZERO = us_to_duty(1000)  # = 3276
THROTTLE_MIN_SPIN = us_to_duty(1100)  # just above arm threshold

# Output to PCA9685 channel 3 (your Motor 1 / Servo 1)
channel = pca.channels[3]  # channels 3,4,5,6 per your mapping

print(f"Sending 1000µs arm signal (duty={THROTTLE_ZERO})...")
channel.duty_cycle = THROTTLE_ZERO
time.sleep(4)  # Hold for full SimonK arm window

print("ESC should have beeped 'armed'. Spinning up slightly...")
channel.duty_cycle = us_to_duty(1100)
time.sleep(3)

print("Stopping.")
channel.duty_cycle = THROTTLE_ZERO
time.sleep(1)
pca.deinit()
