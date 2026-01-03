import pydirectinput
from time import sleep

#make sure we are in the right window
pydirectinput.click(500, 500, 1)

#make sure we're holding forward
pydirectinput.keyDown('w')

# press 'left' on a timer (to find the optimal time, I did a simple binary search, starting at 1, then .5)
while True:
    pydirectinput.press('a')
    sleep(.20125)