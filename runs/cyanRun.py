from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

def cyanRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor):
    mv.settings(turn_rate=90)
    mv.straight(-20)
    mv.straight(335)
    mv.turn(-90)
    mv.straight(740)
    mv.settings(turn_rate=60)
    mv.turn(90)
    mv.settings(50)
    mv.straight(70)
    mv.settings(turn_rate=80)
    rigth.run_angle(800, -260)
    mv.settings(500)
    mv.straight(-80)
    mv.turn(-90)
    rigth.run_angle(800, -330, wait= False)
    mv.settings()
    mv.straight(-330)
    mv.settings(turn_rate=50)
    mv.turn(50)
    mv.settings(200)
    mv.straight(170)
    mv.turn(40)
    mv.settings(600)
    mv.straight(200)
    mv.turn(45)
