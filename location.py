import pyautogui
import time

print("Move your mouse to the position you want to capture...")
time.sleep(3)  # Gives you 3 seconds to move the mouse

x, y = pyautogui.position()
print(f"Current mouse position: X = {x}, Y = {y}")
