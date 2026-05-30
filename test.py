from mpu6050 import mpu6050
import time

sensor = mpu6050(0x68)
while True:
    accel_data = sensor.get_accel_data()
    print(f"Accel: {accel_data}")
    time.sleep(0.5)

