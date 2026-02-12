import questionary
from tasks.energy import configurarPlanoEnergia
from tasks.wallpaper import definirWallpaper, definirLockscreenWallpaper
from tasks.programas import removerBloatWare
from tasks.programas import instalarProgramas
from tasks.organizer import atalhosDesktop, arrumarTaskBar
from tasks.navegadores import navegadorGoogleChrome, navegadorFirefox, navegadorEdge
from tasks.programas import atualizarProgramas
from tasks.displayMagician import displayTerminalMagician
from tasks.organizer import defaultsGoogle
from tasks.routines import setPolicyBlockMSAccount
from tasks.routines import logHostName


TASKS = {
    "Yoink hostname": logHostName,
    "Alterar plano de energia": configurarPlanoEnergia,
    "Definir wallpaper": definirWallpaper,
    "Definir lockscreen wallpaper": definirLockscreenWallpaper,
    "Remover BloatWare": removerBloatWare,
    "Instalar Programas Padrão": instalarProgramas,
    "Copiar atalhos para desktop": atalhosDesktop,
    "Configurar navegador - Chrome": navegadorGoogleChrome,
    "Configurar navegador - Firefox": navegadorFirefox,
    "Configurar navegador - Edge": navegadorEdge,
    "Arrumar barra de tarefas": arrumarTaskBar,
    "Atualizar programas": atualizarProgramas,
    "Bloquear login com conta pessoal MS": setPolicyBlockMSAccount,
    "Colocar Google como navegador padrão": defaultsGoogle,
}


def main():
    try:
        print("🔧 Selecione as tarefas que deseja executar:\n")
        selected = questionary.checkbox(
            "Escolha as etapas que deseja rodar:", choices=TASKS.keys()
        ).ask()

        if not selected:
            print("Nenhuma tarefa selecionada. Saindo...")
            return
        for name in selected:
            print(f"\n🔸 Executando: {name}")
            try:
                TASKS[name]()  # Call the function
            except Exception as e:
                print(f"❌ Erro ao executar '{name}': {e}")
                input("Pressione Enter para continuar...")
    except Exception as e:
        print("Algo deu errado: ", e)


if __name__ == "__main__":
    main()

    displayTerminalMagician()

    print("Thank you for using this program!\n")
    input("Pressione enter para sair...")
