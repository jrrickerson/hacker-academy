from machine import Pin, PWM
import time

servo = PWM(Pin(15), freq=50)
left = Pin(14, Pin.IN, Pin.PULL_UP)
right = Pin(16, Pin.IN, Pin.PULL_UP)

CENTER = 1_500_000
LEFT = 1_000_000
RIGHT = 2_000_000

def move(pulse, wait):
    servo.duty_ns(pulse)
    time.sleep(wait)

def twitch(target):
    move(target, 0.15)
    move((target + CENTER) // 2, 0.08)
    move(target, 0.08)
    time.sleep(0.8)
    move(CENTER, 0.3)

move(CENTER, 0.5)
while True:
    if left.value() == 0:
        twitch(LEFT)
    elif right.value() == 0:
        twitch(RIGHT)
    time.sleep(0.01)
