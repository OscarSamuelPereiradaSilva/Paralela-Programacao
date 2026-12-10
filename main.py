"""
main.py - Ponto de entrada da aplicação.
Apenas inicializa o sistema e mantém o laço principal do menu.
"""

import controller


def main():
    dados = controller.iniciar()
    while True:
        opcao = controller.ler_opcao_menu()
        if opcao == "0":
            print("Encerrando o sistema. Até logo!")
            break
        controller.executar_opcao(opcao, dados)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSistema encerrado pelo usuário.")
