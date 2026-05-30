import time
import board
import busio
from adafruit_pca9685 import PCA9685

# 1. Setup I2C and PCA9685
i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)
pca.frequency = 50  # ESCs love 50Hz for initial testing

# 2. Define our "Duty Cycle" values (out of 65535)
# Formula: (Pulse_us / 20000) * 65535
OFF_SIGNAL = 0
ARM_SIGNAL = 3277   # 1000us (Zero Throttle / Arming)
START_SPEED = 3600  # ~1100us (Minimum spin speed)
LOW_SPEED = 3932    # 1200us (Noticeable rotation)

def run_motor_test():
    try:
        print("--- STEP 1: ARMING ---")
        print("Sending 1000us. The slow beep should stop NOW.")
        # We hold this for 3 seconds to let the ESC 'handshake'
        pca.channels[3].duty_cycle = ARM_SIGNAL
        pca.channels[4].duty_cycle = ARM_SIGNAL
        pca.channels[5].duty_cycle = ARM_SIGNAL
        pca.channels[6].duty_cycle = ARM_SIGNAL
        time.sleep(3)

        print("--- STEP 2: STARTING ROTATION ---")
        print("Increasing to 1100us...")
        pca.channels[3].duty_cycle = START_SPEED
        pca.channels[4].duty_cycle = START_SPEED
        pca.channels[5].duty_cycle = START_SPEED
        pca.channels[6].duty_cycle = START_SPEED
        time.sleep(2)

        print("--- STEP 3: LOW SPEED SPIN ---")
        print("Increasing to 1200us. Motor should be spinning clearly.")
        pca.channels[3].duty_cycle = LOW_SPEED
        pca.channels[4].duty_cycle = LOW_SPEED
        pca.channels[5].duty_cycle = LOW_SPEED
        pca.channels[6].duty_cycle = LOW_SPEED
        time.sleep(12)

        print("--- STEP 4: STOPPING ---")
        pca.channels[3].duty_cycle = ARM_SIGNAL
        pca.channels[4].duty_cycle = ARM_SIGNAL
        pca.channels[5].duty_cycle = ARM_SIGNAL
        pca.channels[6].duty_cycle = ARM_SIGNAL
        print("Test Complete. Motor stopped.")

    except KeyboardInterrupt:
        print("\nEmergency Stop!")
    finally:
        pca.channels[3].duty_cycle = OFF_SIGNAL
        pca.channels[4].duty_cycle = OFF_SIGNAL
        pca.channels[5].duty_cycle = OFF_SIGNAL
        pca.channels[6].duty_cycle = OFF_SIGNAL
        pca.deinit()

if __name__ == "__main__":
    run_motor_test()
