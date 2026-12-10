"""
controller.py - Camada de controle e regras de negócio.

Faz a ponte entre view.py e model.py: pede dados à view, valida as
entradas, aplica as regras de negócio e só então aciona o model.

Regras de negócio da situação-problema (Opção 2):
  RN01 - Não é permitido cadastrar atividade com capacidade <= 0.
  RN02 - Não é permitido inscrever participante em atividade sem vagas.
  RN03 - Não é permitido reduzir a capacidade abaixo do número de inscritos.
  RN04 - Um mesmo participante não pode se inscrever duas vezes na atividade.
"""

from datetime import datetime

import model
import view

TIPOS_VALIDOS = ("palestra", "minicurso", "oficina")
CANCELADO = object()  # sinaliza que o usuário digitou "voltar"


# ---------------------------------------------------------------------------
# Validadores: recebem o texto digitado e devolvem (valor, mensagem_de_erro)
# ---------------------------------------------------------------------------
def validar_texto(entrada):
    if entrada == "":
        return None, "O campo não pode ficar vazio."
    return entrada, None


def validar_tipo(entrada):
    tipo = entrada.lower()
    if tipo not in TIPOS_VALIDOS:
        return None, f"Tipo inválido. Escolha entre: {', '.join(TIPOS_VALIDOS)}."
    return tipo, None


def validar_data(entrada):
    try:
        datetime.strptime(entrada, "%d/%m/%Y")
    except ValueError:
        return None, "Data inválida. Use o formato DD/MM/AAAA com uma data real."
    return entrada, None


def validar_capacidade(entrada, minimo_inscritos=0):
    try:
        capacidade = int(entrada)
    except ValueError:
        return None, "A capacidade deve ser um número inteiro."
    if capacidade <= 0:  # RN01
        return None, "A capacidade deve ser maior que zero."
    if capacidade < minimo_inscritos:  # RN03
        return None, f"A capacidade não pode ser menor que o número de inscritos ({minimo_inscritos})."
    return capacidade, None


def validar_id_existente(dados):
    """Cria um validador que confere se o id existe na lista."""
    def validador(entrada):
        try:
            id_oficina = int(entrada)
        except ValueError:
            return None, "O ID deve ser um número inteiro."
        if model.buscar_por_id(dados, id_oficina) is None:
            return None, "ID inexistente. Consulte a listagem e tente novamente."
        return id_oficina, None
    return validador


def validar_id_com_vagas(dados):
    """Valida o id e verifica se a atividade ainda tem vagas (RN02)."""
    valida_id = validar_id_existente(dados)

    def validador(entrada):
        id_oficina, erro = valida_id(entrada)
        if erro:
            return None, erro
        oficina = model.buscar_por_id(dados, id_oficina)
        if oficina["vagas"] <= 0:
            return None, "Não há vagas disponíveis nesta atividade. Escolha outra."
        return id_oficina, None
    return validador


# ---------------------------------------------------------------------------
# Leitura com repetição: só repete o campo errado e preserva os já aceitos
# ---------------------------------------------------------------------------
def ler_campo(pergunta, validador, opcional=False):
    while True:
        entrada = view.ler_texto(pergunta).strip()
        if entrada.lower() == "voltar":
            return CANCELADO
        if opcional and entrada == "":
            return None
        valor, erro = validador(entrada)
        if erro:
            view.exibir_erro(erro)
            continue
        return valor


def salvar(dados):
    """Persiste os dados e informa a view em caso de falha."""
    try:
        model.salvar_dados(dados)
        return True
    except OSError:
        view.exibir_erro("Não foi possível gravar o arquivo JSON.")
        return False


# ---------------------------------------------------------------------------
# Operações
# ---------------------------------------------------------------------------
def cadastrar(dados):
    view.exibir_titulo("CADASTRAR ATIVIDADE")
    view.exibir_alerta("Digite 'voltar' em qualquer campo para cancelar.")
    titulo = ler_campo("Título:", validar_texto)
    if titulo is CANCELADO:
        return
    tipo = ler_campo("Tipo (palestra/minicurso/oficina):", validar_tipo)
    if tipo is CANCELADO:
        return
    data = ler_campo("Data (DD/MM/AAAA):", validar_data)
    if data is CANCELADO:
        return
    capacidade = ler_campo("Capacidade (vagas):", validar_capacidade)
    if capacidade is CANCELADO:
        return

    oficina = model.criar_oficina(dados, titulo, tipo, data, capacidade)
    if salvar(dados):
        view.exibir_sucesso(f"Atividade '{oficina['titulo']}' cadastrada com ID {oficina['id']}.")


def consultar(dados):
    while True:
        view.exibir_menu_consulta()
        opcao = view.ler_texto("Escolha uma opção:").strip()
        if opcao == "1":
            view.exibir_oficinas(model.buscar_todas(dados))
        elif opcao == "2":
            view.exibir_oficinas(model.buscar_com_vagas(dados))
        elif opcao == "3":
            if not dados:
                view.exibir_alerta("Nenhuma atividade cadastrada.")
                continue
            view.exibir_oficinas(model.buscar_todas(dados))
            id_oficina = ler_campo("ID da atividade:", validar_id_existente(dados))
            if id_oficina is not CANCELADO:
                view.exibir_detalhes(model.buscar_por_id(dados, id_oficina))
        elif opcao == "0":
            return
        else:
            view.exibir_erro("Opção inválida.")


def atualizar(dados):
    view.exibir_titulo("ATUALIZAR ATIVIDADE")
    if not dados:
        view.exibir_alerta("Nenhuma atividade cadastrada.")
        return
    view.exibir_oficinas(model.buscar_todas(dados))
    view.exibir_alerta("Deixe em branco para manter o valor atual. Digite 'voltar' para cancelar.")
    id_oficina = ler_campo("ID da atividade:", validar_id_existente(dados))
    if id_oficina is CANCELADO:
        return
    oficina = model.buscar_por_id(dados, id_oficina)

    titulo = ler_campo(f"Novo título [{oficina['titulo']}]:", validar_texto, opcional=True)
    if titulo is CANCELADO:
        return
    tipo = ler_campo(f"Novo tipo [{oficina['tipo']}]:", validar_tipo, opcional=True)
    if tipo is CANCELADO:
        return
    data = ler_campo(f"Nova data [{oficina['data']}]:", validar_data, opcional=True)
    if data is CANCELADO:
        return
    inscritos = len(oficina["inscritos"])
    capacidade = ler_campo(
        f"Nova capacidade [{oficina['capacidade']}]:",
        lambda e: validar_capacidade(e, inscritos),
        opcional=True,
    )
    if capacidade is CANCELADO:
        return

    model.atualizar_oficina(dados, id_oficina, titulo, tipo, data, capacidade)
    if salvar(dados):
        view.exibir_sucesso("Atividade atualizada com sucesso.")


def excluir(dados):
    view.exibir_titulo("CANCELAR (EXCLUIR) ATIVIDADE")
    if not dados:
        view.exibir_alerta("Nenhuma atividade cadastrada.")
        return
    view.exibir_oficinas(model.buscar_todas(dados))
    id_oficina = ler_campo("ID da atividade a excluir:", validar_id_existente(dados))
    if id_oficina is CANCELADO:
        return
    oficina = model.buscar_por_id(dados, id_oficina)
    if oficina["inscritos"]:
        view.exibir_alerta(f"Esta atividade possui {len(oficina['inscritos'])} inscrito(s).")
    confirmacao = view.ler_texto(f"Confirma a exclusão de '{oficina['titulo']}'? (s/n):").strip().lower()
    if confirmacao != "s":
        view.exibir_alerta("Exclusão cancelada.")
        return
    model.remover_oficina(dados, id_oficina)
    if salvar(dados):
        view.exibir_sucesso("Atividade excluída com sucesso.")


def inscrever(dados):
    view.exibir_titulo("INSCREVER PARTICIPANTE")
    if not dados:
        view.exibir_alerta("Nenhuma atividade cadastrada.")
        return
    view.exibir_oficinas(model.buscar_todas(dados))
    view.exibir_alerta("Digite 'voltar' em qualquer campo para cancelar.")
    id_oficina = ler_campo("ID da atividade:", validar_id_com_vagas(dados))
    if id_oficina is CANCELADO:
        return
    oficina = model.buscar_por_id(dados, id_oficina)

    def validar_nome(entrada):
        nome, erro = validar_texto(entrada)
        if erro:
            return None, erro
        if nome.lower() in [i.lower() for i in oficina["inscritos"]]:  # RN04
            return None, "Este participante já está inscrito nesta atividade."
        return nome, None

    nome = ler_campo("Nome do participante:", validar_nome)
    if nome is CANCELADO:
        return
    model.adicionar_inscrito(dados, id_oficina, nome)
    if salvar(dados):
        view.exibir_sucesso(f"{nome} inscrito(a) em '{oficina['titulo']}'. Vagas restantes: {oficina['vagas']}.")


# ---------------------------------------------------------------------------
# Funções usadas pelo main.py
# ---------------------------------------------------------------------------
def iniciar():
    """Carrega o estado inicial dos dados a partir do arquivo JSON."""
    return model.carregar_dados()


def ler_opcao_menu():
    view.exibir_menu_principal()
    return view.ler_texto("Escolha uma opção:").strip()


def executar_opcao(opcao, dados):
    acoes = {
        "1": cadastrar,
        "2": consultar,
        "3": atualizar,
        "4": excluir,
        "5": inscrever,
    }
    if opcao in acoes:
        acoes[opcao](dados)
    else:
        view.exibir_erro("Opção inválida. Escolha um número do menu.")
