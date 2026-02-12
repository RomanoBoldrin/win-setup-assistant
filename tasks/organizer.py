import os
import shutil
import subprocess
import time
import keyboard
import pyautogui as gui
from tasks.utils import (
    hotkey,
    keyboardWrite,
    press,
    pressNTimes,
    executeRunDialogCommandAsADM,
)

gui.FAILSAFE = True
gui.PAUSE = 0.3

PAUSE = "🚀 Pressione enter para continuar..."
AVISO = "\n⚠️ !!! ATENÇÃO !!! ⚠️"


def atalhosDesktop():
    try:
        print("Copiando atalhos para a Área de Trabalho Pública...")

        origem = r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs"
        destino = r"C:\Users\Public\Desktop"

        atalhos = [
            "Microsoft Edge.lnk",
            os.path.join("ONLYOFFICE", "Nova apresentação.lnk"),
            os.path.join("ONLYOFFICE", "Nova planilha.lnk"),
            os.path.join("ONLYOFFICE", "Novo Documento.lnk"),
            os.path.join("ONLYOFFICE", "Novo PDF.lnk"),
        ]

        for atalho in atalhos:
            src_path = os.path.join(origem, atalho)
            dst_path = os.path.join(destino, os.path.basename(atalho))

            if os.path.exists(src_path):
                shutil.copy2(src_path, dst_path)
                print(f"[info] Atalho '{os.path.basename(atalho)}' copiado para a Área de Trabalho.")
            else:
                print(f"[info] Atalho '{atalho}' não encontrado na origem.")

    except Exception as e:
        print(f"[erro] Falha ao copiar atalhos: {e}")

        # Adiciona atalhos do Browser
        urlsToPin = {
            "Lista Telefônica": "http://lista.cerquilho.sp.gov.br/",
        }
        for name, url in urlsToPin.items():
            print(f"[info] Colocando {name} na Área de Trabalho...")
            ps_command = f"""
            $WshShell = New-Object -ComObject WScript.Shell;
            $Shortcut = $WshShell.CreateShortcut("$env:USERPROFILE\\Desktop\\{name}.url");
            $Shortcut.TargetPath = "{url}";
            $Shortcut.Save();
            """

            # Call PowerShell via subprocess
            subprocess.run(["powershell", "-Command", ps_command], check=True)

        print("✅ Atalhos da Área de Trabalho adicionados!")
    except Exception as e:
        print("❌ Erro ao copiar atalhos para a Área de Trabalho Pública:", e)
        input(PAUSE)


def arrumarTaskBar():
    # adiciona os demais programas à TaskBar
    try:
        print("ℹ️ Arrumando a Barra de Tarefas...")

        aplicativosTaskBar = [
            "Google Chrome",
            "Firefox",
            "AnyDesk",
            "ONLYOFFICE",
            "Nova planilha",
            "Nova apresentação",
            "Novo documento",
            "AnyDesk",
        ]

        # remove Microsoft Store da TaskBar
        press("win")
        time.sleep(0.6)
        keyboard.write("Microsoft Store")
        time.sleep(0.6)
        hotkey("shift", "f10")
        press("down", "enter")
        time.sleep(0.6)

        for aplicativo in aplicativosTaskBar:
            print(f"Pinning {aplicativo} to the taskbar")
            press("win")
            keyboardWrite(aplicativo)
            hotkey("shift", "f10")
            pressNTimes("down", n=3)
            press("enter")

        gui.press("win")
        print("✅ Aplicativos arrumados na Barra de Tarefas com sucesso!")

        # fecha o menu do Windows
        gui.press("win")
    except Exception as e:
        print("❌ Erro ao arrumar aplicativos na barra de tarefas...", e)


def defaultsGoogle():
    try:
        # define Google as default browser
        executeRunDialogCommandAsADM("ms-settings:defaultapps")
        time.sleep(2.5)
        pressNTimes("tab", 5, timeout=0.35)
        keyboardWrite("chrome", 0.5)
        press("tab", "space", "space", timeout=0.5)
        hotkey("alt", "f4")
        return
    except Exception as e:
        print(f"Erro ao definir Google como navegador padrão: ", e)
        return
