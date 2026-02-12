from tasks.utils import executeRunDialogCommandAsADM
from tasks.utils import keyboardWrite
from tasks.utils import pressNTimes
from tasks.utils import hotkey
from tasks.utils import press
import keyboard
import time
import pyautogui as gui

gui.FAILSAFE = True
gui.PAUSE = 0.3


def navegadorEdge():
    executeRunDialogCommandAsADM("msedge")
    time.sleep(3)

    # Get pass all the initial dialogs
    pressNTimes("tab", n=2)
    press("space")


    press("tab", "right", "tab", "enter", timeout=1)

    hotkey("shift", "tab")
    hotkey("shift", "tab")
    press("space", timeout=1)

    press("tab", "right", "tab", "enter", timeout=1)

    # Deletes default edge favorites
    hotkey("ctrl", "t", timeout=2)
    pressNTimes("tab", n=7)
    for _ in range(3):
        hotkey("shift", "f10")
        pressNTimes("up", n=6)
        press("enter", timeout=1)

    # Change edge configs
    pressNTimes("tab", n=7)  # New tab settings
    press("space")

    pressNTimes("tab", n=4)
    press("space")
    pressNTimes("tab", n=2)
    press("space")
    pressNTimes("tab", n=6)
    press("space")
    pressNTimes("tab", n=2)
    press("space", "esc")

    # Favorita a Lista Telefônica
    hotkey("alt", "d")
    keyboard.write("http://lista.cerquilho.sp.gov.br/")
    press("enter", timeout=2)  # Abrir página
    hotkey("ctrl", "d")
    press("enter", timeout=1)  # Favoritar

    hotkey("ctrl", "shift", "b")  # Toggle view of bookmarks bar
    hotkey("alt", "f4")  # Fechar


def navegadorGoogleChrome():
    executeRunDialogCommandAsADM("Chrome")
    time.sleep(8.5)

    gui.press("tab")
    gui.press("space")
    time.sleep(0.15)
    gui.press("tab")
    gui.press("space")
    time.sleep(2)

    hotkey("win", "up")
    time.sleep(0.1)

    # favorita a Lista Telefônica
    hotkey("alt", "d")
    keyboard.write("http://lista.cerquilho.sp.gov.br/")
    time.sleep(0.5)
    gui.press("enter")
    time.sleep(1.5)
    hotkey("ctrl", "d")
    time.sleep(0.1)
    keyboard.write("Lista Telefônica")
    time.sleep(0.1)
    gui.press("tab")
    time.sleep(0.1)
    gui.press("enter")
    time.sleep(0.1)
    gui.press("enter")
    time.sleep(0.1)
    gui.press("tab")
    time.sleep(0.1)
    gui.press("enter")
    time.sleep(1)

    hotkey("ctrl", "shift", "b")  # toggle view of bookmarks bar
    time.sleep(1)
    hotkey("alt", "f4")


def navegadorFirefox():
    executeRunDialogCommandAsADM("firefox")
    time.sleep(8)
    gui.press("enter")
    time.sleep(0.5)

    pressNTimes("tab", 7, 0.3)
    time.sleep(0.1)
    press("enter")

    time.sleep(3)

    press("tab", "enter")

    time.sleep(1)

    # favorita a Lista telefônica
    hotkey("alt", "d")

    gui.write("http://lista.cerquilho.sp.gov.br/")
    time.sleep(0.5)

    press("enter")

    hotkey("ctrl", "d", timeout=0.5)
    keyboard.write("Lista Telefônica")

    press("enter", timeout=0.5)

    hotkey("alt", "f4")

    executeRunDialogCommandAsADM("firefox")
    time.sleep(6)
    hotkey("shift", "tab")
    press("space", "tab", "tab", "enter")
    time.sleep(1)
    hotkey("alt", "f4")
