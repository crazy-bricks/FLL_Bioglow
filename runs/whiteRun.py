from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

doliniColor = ColorSensor(Port.D)

def whiteRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor, rigth_drive: Motor, left_drive: Motor):
    #left_drive.run_angle(300, 25)  #zarovnani na zacatku
    mv.stop()
    mv.reset()

    wait(5)

    mv.settings(400)
    mv.straight(300)
    mv.settings(800)
    mv.straight(240)

    left_drive.run(300)
    rigth_drive.run(300)

    waitForBlue = True
    while (waitForBlue):
        if (doliniColor.reflection() > 85):
            waitForBlue = False
            rigth_drive.stop()
            left_drive.stop()

    mv.straight(50, Stop.BRAKE)

    left.run_angle(1000, -110)

    wait(1)

    mv.settings(800)
    mv.straight(-700)
    mv.settings(600)

    mv.stop()