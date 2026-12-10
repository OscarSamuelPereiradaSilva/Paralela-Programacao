"""
view.py - Camada de apresentação e interação com o usuário.

Contém apenas funções que exibem menus, listagens e mensagens e que
coletam as entradas do terminal. Não acessa o arquivo JSON e não
implementa regras de negócio.
"""

import os

# Habilita as sequências de cor ANSI no terminal do Windows.
os.system("")


def colorir(texto, cor="branco", fundo=None, estilo=None):
    cores = {
        "preto": 30,
        "vermelho": 31,
        "verde": 32,
        "amarelo": 33,
        "azul": 34,
        "magenta": 35,
        "ciano": 36,
        "branco": 37
    }
    fundos = {
        "preto": 40,
        "vermelho": 41,
        "verde": 42,
        "amarelo": 43,
        "azul": 44,
        "magenta": 45,
        "ciano": 46,
        "branco": 47
    }
    estilos = {
        "normal": 0,
        "negrito": 1,
        "sublinhado": 4
    }
    codigos = []
    if estilo in estilos:
        codigos.append(str(estilos[estilo]))
    if cor in cores:
        codigos.append(str(cores[cor]))
    if fundo in fundos:
        codigos.append(str(fundos[fundo]))
    sequencia = ";".join(codigos)
    return f"\033[{sequencia}m{texto}\033[0m"


# ---------------------------------------------------------------------------
# Mensagens de feedback
# ---------------------------------------------------------------------------
def exibir_sucesso(mensagem):
    print(colorir(f"[OK] {mensagem}", "verde"))


def exibir_alerta(mensagem):
    print(colorir(f"[ATENÇÃO] {mensagem}", "amarelo", estilo="negrito"))


def exibir_erro(mensagem):
    print(colorir(f"[ERRO] {mensagem}", "vermelho"))


def exibir_titulo(titulo):
    print()
    print(colorir(f" {titulo} ", "branco", fundo="azul", estilo="negrito"))


# ---------------------------------------------------------------------------
# Menus
# ---------------------------------------------------------------------------
def exibir_menu_principal():
    exibir_titulo("GESTÃO DE OFICINAS E EVENTOS - IF BAIANO / SENHOR DO BONFIM")
    print(colorir("1", "ciano", estilo="negrito") + " - Cadastrar atividade")
    print(colorir("2", "ciano", estilo="negrito") + " - Consultar atividades e inscritos")
    print(colorir("3", "ciano", estilo="negrito") + " - Atualizar atividade")
    print(colorir("4", "ciano", estilo="negrito") + " - Cancelar (excluir) atividade")
    print(colorir("5", "ciano", estilo="negrito") + " - Inscrever participante")
    print(colorir("0", "ciano", estilo="negrito") + " - Sair")


def exibir_menu_consulta():
    exibir_titulo("CONSULTAR")
    print(colorir("1", "ciano", estilo="negrito") + " - Todas as atividades")
    print(colorir("2", "ciano", estilo="negrito") + " - Somente atividades com vagas")
    print(colorir("3", "ciano", estilo="negrito") + " - Detalhes e inscritos de uma atividade")
    print(colorir("0", "ciano", estilo="negrito") + " - Voltar")


# ---------------------------------------------------------------------------
# Entradas
# ---------------------------------------------------------------------------
def ler_texto(pergunta):
    return input(colorir(pergunta, "ciano") + " ")


# ---------------------------------------------------------------------------
# Listagens
# ---------------------------------------------------------------------------
def exibir_oficinas(oficinas):
    if not oficinas:
        exibir_alerta("Nenhuma atividade encontrada.")
        return
    cabecalho = f"{'ID':<4}{'TIPO':<11}{'TÍTULO':<32}{'DATA':<12}{'VAGAS':<10}"
    print(colorir(cabecalho, "branco", estilo="negrito"))
    print("-" * len(cabecalho))
    for o in oficinas:
        titulo = o["titulo"] if len(o["titulo"]) <= 30 else o["titulo"][:27] + "..."
        vagas = f"{o['vagas']}/{o['capacidade']}"
        linha = f"{o['id']:<4}{o['tipo']:<11}{titulo:<32}{o['data']:<12}"
        cor_vagas = "verde" if o["vagas"] > 0 else "vermelho"
        print(linha + colorir(f"{vagas:<10}", cor_vagas))


def exibir_detalhes(oficina):
    exibir_titulo(f"ATIVIDADE {oficina['id']} - {oficina['titulo']}")
    print(f"Tipo: {oficina['tipo']}")
    print(f"Data: {oficina['data']}")
    print(f"Capacidade: {oficina['capacidade']}")
    print(f"Vagas disponíveis: {oficina['vagas']}")
    if oficina["inscritos"]:
        print("Inscritos:")
        for i, nome in enumerate(oficina["inscritos"], start=1):
            print(f"  {i}. {nome}")
    else:
        exibir_alerta("Nenhum participante inscrito.")
