# PicoDuck
#
# Press Run to try it. No board? Pick the virtual one.

from machine import Pin, I2C
from time import sleep
from modulino import ModulinoMovement
import Servo

sda = Pin(0)
scl = Pin(1)

# Setup the i2c
i2c = I2C(id=0, sda=sda, scl=scl)
imu = ModulinoMovement(i2c)

def get_tilt():
    accel = imu.get_acceleration()
    return accel[0], accel[1]

left_foot = Servo(2)
right_foot = Servo(3)