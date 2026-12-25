# PicoDuck
#
# Press Run to try it. No board? Pick the virtual one.

from machine import Pin, I2C
from time import sleep
from servo import Servo

neck = Servo(2)
head = Servo(3)