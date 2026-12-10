from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

def cyanRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor):
    mv.straight(-20)
    mv.straight(350)
    mv.turn(-90)
    mv.straight(740)
    mv.turn(90)
    mv.settings(30)
    mv.straight(70)
    rigth.run_angle(900, -300)