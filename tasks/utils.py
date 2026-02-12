import time
import pyautogui as gui
import keyboard

gui.FAILSAFE = True
gui.PAUSE = 0.3


def abrirTerminal():
    hotkey("win", "r")
    keyboardWrite("wt", 0)
    hotkey("ctrl", "shift", "enter")
    time.sleep(2.7)


def keyboardWrite(text: str, timeout: float = 0.5, pressEnter: bool = False):
    """
    Write the content in "text" using a keyboard.write call

    pressEnter
      If True, pyautogui will be prompted to press enter after the writting call, default to False
    """
    print(f"[info] writting {text}")
    keyboard.write(text)
    time.sleep(timeout)
    if pressEnter:
        gui.press("enter")


def pressNTimes(key: str, n: int, timeout: float = 0.1):
    print(f"[info] Pressing {key} {n} times")
    for _ in range(n):
        gui.press(key)
    if timeout:
        time.sleep(timeout)


def press(*keys: str, timeout: float = 0.1):
    """
    Receive a tuple of keys to be pressed in sequence.

    timeout
      amount of time to wait after pressing the key, default float = 0.1
    """
    for key in keys:
        print(f"[info] Pressing {key}")
        gui.press(key)
        time.sleep(timeout)


def hotkey(*keys: str, timeout: float = 0.1):
    print(f"[info] Pressing {keys}")
    gui.hotkey(*keys)
    if timeout:
        time.sleep(timeout)


def executeRunDialogCommandAsADM(cmd: str):
    hotkey("win", "r", timeout=1)
    keyboardWrite(cmd, 0.1)
    hotkey("ctrl", "shift", "enter")
