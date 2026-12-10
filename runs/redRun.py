from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

#  mv.straight(distance, stop, wait)

def redRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor):
    wait(1)