```bash
# Create & activate venv
python -m venv ./.venv

source ./.venv/bin/activate # mac/linux
.venv\Scripts\activate # windows

# Download packages
pip install -r ./requirements.txt

# Run
pybricksdev run -n HUB_FLL04 ble ./main.py # or use vscode config
```

#######   run template   ################################################################################

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Axis, Icon, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

def blueRun (mv: DriveBase, hub: PrimeHub, rigth: Motor, left: Motor):
    wait(1)