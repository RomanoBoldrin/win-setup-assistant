from tasks.utils import abrirTerminal
from tasks.utils import hotkey
from tasks.utils import keyboardWrite
from tasks.utils import press
import pyperclip
import time

PAUSE = "🚀 Pressione enter para continuar..."
AVISO = "\n⚠️ !!! ATENÇÃO !!! ⚠️"


def removerBloatWare():
    """
    *** Changeable ***
    This function might be set to a different list of BloatWare, according to the PC that is being set
    """
    try:
        print("ℹ️ Começando remoção de BloatWare...")

        print(AVISO)
        print("Aguarde a remoção terminar antes de continuar!")
        print("Removendo programas...")

        with open(
            r"C:\Users\User\Downloads\0_Scripts\rmTerminalBloatWare.txt",
            "r",
            encoding="utf-8",
        ) as f:
            pasteRemoveBloatWare = f.read()

        pyperclip.copy(pasteRemoveBloatWare)
        abrirTerminal()
        hotkey(
            "ctrl", "v", timeout=1
        )  # pastes pasteRemoveBloatWare in the terminal => This is the removal BloatWare script
        press("enter")
        time.sleep(2.7)
        keyboardWrite("s", pressEnter=True)
        time.sleep(2.7)
        keyboardWrite("y", pressEnter=True)
        time.sleep(2.7)
        press("enter")

        print("Por gentileza, feche o terminal antes de prosseguir.")
        input(PAUSE)

        print("✅ Script de Remoção de BloatWare finalizado com sucesso!\n")
    except Exception as e:
        print("\n❌ Erro ao tentar remover Bloatware:", e)
        input(PAUSE)


def instalarProgramas():
    try:
        print("ℹ️ Começando instalação de programas via WinGet...")

        with open(
            r"C:\Users\User\Downloads\0_Scripts\wingetAdd.txt", "r", encoding="utf-8"
        ) as f:
            pasteWingetAdd = f.read()

        pyperclip.copy(pasteWingetAdd)
        abrirTerminal()
        time.sleep(0.4)
        hotkey("ctrl", "v")
        press("enter")

        print(AVISO)
        print("Aguarde a instalação terminar antes de continuar!\n")
        input(PAUSE)

        print("✅ Processo de instalação finalizado.")
    except Exception as e:
        print("❌ Erro ao tentar instalar programas", e)
        input(PAUSE)


def atualizarProgramas():
    try:
        print("ℹ️ Atualizando programas via WinGet...")

        abrirTerminal()
        keyboardWrite("winget update --all", pressEnter=True)
    except Exception as e:
        print(f"Erro ao atualizar programas: {e}")
