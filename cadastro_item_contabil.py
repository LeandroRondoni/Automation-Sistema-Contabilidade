import pyautogui
import pandas as pd

df = pd.read_csv('item-contabil4.csv', sep=';',encoding='cp1252',engine='python')

pyautogui.PAUSE = 1

#pyautogui.hotkey('alt', 'tab', 'tab')
pyautogui.click(x=655, y=1064)

for index, row in df.iterrows():
    # pyautogui.press('f')
    pyautogui.write(row[0])
    pyautogui.press('enter', presses=2, interval=0.5)
    pyautogui.write(row[2])
    pyautogui.click(x=1863, y=118)

pyautogui.alert("Finished.")