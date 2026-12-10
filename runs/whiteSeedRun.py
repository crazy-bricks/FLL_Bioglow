from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

doliniColor = ColorSensor(Port.D)

def whiteSeedRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor, left_drive: Motor, rigth_drive: Motor):
    mv.straight(180)
    mv.turn(45)
    mv.straight(300)

    rigth.run_angle(600, 90)

    left_drive.run(-900)
    rigth_drive.run(-900)

    waitForBlue = True
    while (waitForBlue):
        if (doliniColor.reflection() > 97):
            waitForBlue = False
            rigth_drive.stop()
            left_drive.stop()

    mv.straight(-150)
    mv.stop()