from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

def yellowRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor):
    mv.straight(-10)
    mv.stop()
    wait(1)
    hub.imu.reset_heading(0)
    mv.straight(580)
    mv.turn(-45)
    mv.straight(150)
    mv.turn(90)
    mv.straight(250)

    rigth.run_angle(900, 170, wait=False)
    left.run_angle(900, 220)

    mv.straight(-250)
    mv.turn(-60)
    mv.straight(-700)
    mv.settings(600)