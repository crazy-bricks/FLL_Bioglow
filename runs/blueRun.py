from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

#  mv.straight(distance, stop, wait)

def blueRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor):
    mv.straight(300)
    mv.turn(50)
    mv.straight(500)
    wait(200)
    mv.straight(-500)
    mv.turn(-50)
    mv.straight(-300)


    mv.stop();