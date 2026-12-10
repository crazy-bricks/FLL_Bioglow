from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

from matrix import *
from runs.redRun import redRun
from runs.greenRun import greenRun
from runs.blueRun import blueRun
from runs.yellowRun import yellowRun
from runs.whiteRun import whiteRun
from runs.whiteSeedRun import whiteSeedRun
from runs.cyanRun import cyanRun
from runs.darkYelowRun import darkYelowRun

hub = PrimeHub()
color_nastavce = ColorSensor(Port.C)

rigth_drive = Motor(Port.F)
left_drive = Motor(Port.E, Direction.COUNTERCLOCKWISE)

rigth = Motor(Port.B) #  ClockWise +number
left = Motor(Port.A)  #  ClockWise +number

speed = 600
akcelRatio = 750
mv = DriveBase(left_drive, rigth_drive, 49.5, 80)
mv.settings(speed)
mv.settings(straight_acceleration=akcelRatio)
mv.use_gyro(True)

print("Bat V:")
print(hub.battery.voltage())

if (hub.battery.voltage() < 7900):
    hub.display.icon(BATLOW)
    wait(1000)

while True:
    nastavec_color = color_nastavce.color(True)
    hub.light.on(nastavec_color)
    presed = hub.buttons.pressed()

    ##print(nastavec_color)

    if nastavec_color == Color.RED: # Red nastavec
        #print("Cervena")
        hub.display.icon(RED) # zobrazeni pismenka
        if Button.RIGHT in presed: # spustěni pokud stisknuto tlačítko
            redRun(mv, hub, rigth, left)

    if nastavec_color == Color.GREEN:  # Green nastavec
        #print("Green")
        hub.display.icon(GREEN)
        if Button.RIGHT in presed:
            greenRun(mv, hub, rigth, left)

    if nastavec_color == Color.BLUE: # Blue nastavec
        #print("Modra")
        hub.display.icon(BLUE)
        if Button.RIGHT in presed:
            blueRun(mv, hub, rigth, left)

    if nastavec_color == Color.YELLOW: # Yellow nastavec
        #print("Yellow")
        hub.display.icon(YELLOW)
        if Button.RIGHT in presed:
            yellowRun(mv, hub, rigth, left)

    if nastavec_color == Color.WHITE: # White nastavec
        #print("White")
        hub.display.icon(WHITE)
        if Button.RIGHT in presed:
            whiteRun(mv, hub, rigth, left, rigth_drive, left_drive)
        if Button.LEFT in presed:
            whiteSeedRun(mv, hub, rigth, left, rigth_drive, left_drive)

    if nastavec_color == Color.NONE: # Cyan nastavec
        #print("None / Cyan")
        hub.display.icon(CYAN)
        if Button.RIGHT in presed:
            cyanRun(mv, hub, rigth, left)

        if Button.LEFT in presed:  # Dark Yellow nastavec run
            hub.display.icon(DARK) 
            darkYelowRun(mv, hub, rigth, left)
