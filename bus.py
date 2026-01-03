import pydirectinput
import pyautogui
from time import sleep

#x, y = pyautogui.position()

#pixel_color = pyautogui.pixel(x, y)

#print(f"The RGB color at ({x}, {y}) is: {pixel_color}")

#exit()
# notes
# black color during day is actually brighter whiter than the white at night it seems
# x y coordinate should be 1077, 729

mouse_x = 1077
mouse_y = 729
pyautogui.PAUSE = 0
pyautogui.MINIMUM_DURATION = 0

#make sure we are in the right window
pydirectinput.click(mouse_x, mouse_y, 1)

last_color = pyautogui.pixel(mouse_x, mouse_y)

#make sure we're holding forward
pydirectinput.keyDown('w')


while True:
    new_color = pyautogui.pixel(mouse_x, mouse_y)
    # if the color the mouse it at increases by 15 pixels in one cycle
    # it means we're drifting to the white line and need to move left
    if new_color[0] >= (last_color[0] + 15):
        pydirectinput.press('a')
    last_color = new_color