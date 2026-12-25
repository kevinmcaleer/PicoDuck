# my_robot — motion exported from Snakie Robot View (#314).
# 0 servo(s), 2s @ 20fps, easeInOut, looping.

# --- snakie:poses v1 --- managed by Snakie Motion Studio — edit in the Robot View, not here
SNAKIE_POSES = { "Pose 1": { "Neck_joint": 0, "Mouth_joint": -5.4, "Chin_joint": 0 }, "Look up": { "Neck_joint": -3.15, "Mouth_joint": 0, "Chin_joint": 72.45 }, "Look Left": { "Neck_joint": -89.55, "Mouth_joint": 0, "Chin_joint": 0 }, "Look Right": { "Neck_joint": 90, "Mouth_joint": 0, "Chin_joint": 0 }, "Pose 5": { "Neck_joint": 0, "Mouth_joint": -5.4, "Chin_joint": 0 } }
# --- snakie:poses:end ---

# --- snakie:sequences v1 --- managed by Snakie Motion Studio
SNAKIE_SEQUENCES = { "sequence": [["Pose 5", 500, "easeInOut"], ["Look up", 500, "easeInOut"], ["Look Left", 500, "easeInOut"], ["Look Right", 500, "easeInOut"], ["Pose 5", 500, "easeInOut"]] }
# --- snakie:sequences:end ---

# --- snakie:servos v1 --- managed by Snakie Motion Studio
SNAKIE_SERVOS = [{ "pin": "2", "joint": "SG90_Micro_Servo_joint", "jointMin": -90, "jointMax": 90, "servoMin": 0, "servoMax": 180 }, { "pin": "0", "joint": "Neck_joint", "jointMin": -90, "jointMax": 90, "servoMin": 0, "servoMax": 180 }, { "pin": "1", "joint": "Chin_joint", "jointMin": -90, "jointMax": 90, "servoMin": 0, "servoMax": 180 }]
# --- snakie:servos:end ---

try:
    from machine import Pin, PWM
except ImportError:  # Snakie simulator (CPython) — headless stubs
    from instruments import Pin, PWM
from instruments import Servo
import time

FPS = 20
DT = 1 / FPS

# No joints have a servo binding yet — bind pins to joints in the
# Robot View Servos panel, then export again.

while True:
    for name, frames, easing in SNAKIE_SEQUENCES["sequence"]:
        pose = SNAKIE_POSES[name]
        steps = max(1, int(frames / 1000 * FPS))
        for i in range(1, steps + 1):
            t = i / steps
            
