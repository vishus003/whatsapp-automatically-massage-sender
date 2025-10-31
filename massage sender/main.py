import pyautogui as vish
import time
massage = str(input("Enter your massage :"))
number = int(input("Enter Number :"))
time.sleep(4)
for i in range(number):
    vish.typewrite(massage)
    vish.press("enter")