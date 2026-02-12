from tasks.utils import executeRunDialogCommandAsADM
from tasks.utils import pressNTimes
from tasks.utils import hotkey
from tasks.utils import press
import subprocess
import pyperclip
import ctypes
import shutil
import time
import os

PAUSE = "🚀 Pressione enter para continuar..."
AVISO = "\n⚠️ !!! ATENÇÃO !!! ⚠️"


def definirWallpaper():
    try:
        print("ℹ️ Definindo Wallpaper...")

        # Paths
        source_path = r"C:\Users\User\Downloads\0_Scripts\Wallpaper.png"
        destination_path = r"C:\Wallpaper.png"

        # Step 1: Check destination existence
        if not os.path.exists(destination_path):
            if os.path.exists(source_path):
                shutil.copy2(source_path, destination_path)
                # Hide the copied file
                subprocess.run(["attrib", "+h", destination_path], shell=True)
                print("✅ Wallpaper copiado e ocultado com sucesso.")
            else:
                print("❌ Arquivo de origem não encontrado.")
                return
        else:
            print("ℹ️ Wallpaper já existe. Pulando cópia.")

        # Step 2: Set as desktop wallpaper
        ctypes.windll.user32.SystemParametersInfoW(20, 0, destination_path, 3)
        print("✅ Papel de parede definido com sucesso.")
    except Exception as e:
        print("❌ Erro ao definir Wallpaper:", e)


def definirLockscreenWallpaper():
    try:
        executeRunDialogCommandAsADM("ms-settings:lockscreen")
        time.sleep(2)

        pressNTimes("tab", n=4)
        press("space")
        press("down")
        press("enter")

        pressNTimes("tab", n=3)
        press("enter", timeout=0.5)

        pyperclip.copy(r"C:\Users\User\Downloads\0_Scripts\Wallpaper.png")
        hotkey("ctrl", "v")

        press("enter")
        hotkey("alt", "f4")
    except Exception as e:
        print("❌ Erro ao tentar definir wallpaper do lockscreen:", e)
        input(PAUSE)
