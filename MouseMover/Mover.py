from pynput.mouse import Controller
import time 
import pyautogui


mouse = Controller()
width, height = pyautogui.size()

mousex = 10
mousey = 10
MousePosition = 0



def moveMouse(x,y,xmax,ymax):
    for i in range(20):
        mouse.move(x, y)
        if x > width:
         mouse.position = (0, y)
        if y > height:
         mouse.position = (x, 0)
        time.sleep(0.1)
        getMousePosition()

def getMousePosition():
    MousePosition = mouse.position
    xpos, ypos = MousePosition
    return xpos, ypos


print('The current pointer position is {0}'.format(mouse.position))

moveMouse(mousex, mousey)
print(getMousePosition())

