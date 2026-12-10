"""
model.py - Camada de dados e persistência.

Contém apenas funções que manipulam a estrutura de dados (lista de
dicionários) e o arquivo oficinas.json. Não usa input() nem print().

Estrutura de cada atividade (dicionário):
{
    "id": 1,
    "titulo": "Introdução ao Python",
    "tipo": "oficina",
    "data": "15/12/2026",
    "capacidade": 30,
    "vagas": 29,
    "inscritos": ["Maria Souza"]
}
"""

import json
import os

ARQUIVO_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "oficinas.json")


# ---------------------------------------------------------------------------
# Persistência
# ---------------------------------------------------------------------------
def carregar_dados():
    """Lê o arquivo JSON e devolve a lista de atividades.
    Se o arquivo não existir ou estiver inválido, devolve uma lista vazia."""
    if not os.path.exists(ARQUIVO_JSON):
        return []
    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except (json.JSONDecodeError, OSError):
        return []
    return dados if isinstance(dados, list) else []


def salvar_dados(lista):
    """Grava a lista de atividades no arquivo JSON.
    Pode lançar OSError, que é tratado no controller."""
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, ensure_ascii=False, indent=4)


# ---------------------------------------------------------------------------
# Identificador único
# ---------------------------------------------------------------------------
def gerar_id(lista):
    """Devolve o próximo id único (maior id existente + 1)."""
    if not lista:
        return 1
    return max(item["id"] for item in lista) + 1


# ---------------------------------------------------------------------------
# CREATE
# ---------------------------------------------------------------------------
def criar_oficina(lista, titulo, tipo, data, capacidade):
    """Cria o dicionário da atividade e o adiciona na lista."""
    oficina = {
        "id": gerar_id(lista),
        "titulo": titulo,
        "tipo": tipo,
        "data": data,
        "capacidade": capacidade,
        "vagas": capacidade,
        "inscritos": [],
    }
    lista.append(oficina)
    return oficina


# ---------------------------------------------------------------------------
# READ
# ---------------------------------------------------------------------------
def buscar_todas(lista):
    """Devolve todas as atividades cadastradas."""
    return list(lista)


def buscar_por_id(lista, id_oficina):
    """Devolve a atividade com o id informado ou None."""
    for oficina in lista:
        if oficina["id"] == id_oficina:
            return oficina
    return None


def buscar_com_vagas(lista):
    """Devolve apenas as atividades que ainda têm vagas disponíveis."""
    return [oficina for oficina in lista if oficina["vagas"] > 0]


# ---------------------------------------------------------------------------
# UPDATE
# ---------------------------------------------------------------------------
def atualizar_oficina(lista, id_oficina, titulo=None, tipo=None, data=None, capacidade=None):
    """Altera os campos informados (os que forem None permanecem iguais).
    Ao mudar a capacidade, as vagas disponíveis são recalculadas."""
    oficina = buscar_por_id(lista, id_oficina)
    if oficina is None:
        return None
    if titulo is not None:
        oficina["titulo"] = titulo
    if tipo is not None:
        oficina["tipo"] = tipo
    if data is not None:
        oficina["data"] = data
    if capacidade is not None:
        oficina["capacidade"] = capacidade
        oficina["vagas"] = capacidade - len(oficina["inscritos"])
    return oficina


def adicionar_inscrito(lista, id_oficina, nome):
    """Registra um participante na atividade e reduz uma vaga."""
    oficina = buscar_por_id(lista, id_oficina)
    if oficina is None:
        return None
    oficina["inscritos"].append(nome)
    oficina["vagas"] -= 1
    return oficina


# ---------------------------------------------------------------------------
# DELETE
# ---------------------------------------------------------------------------
def remover_oficina(lista, id_oficina):
    """Remove a atividade da lista. Devolve True se removeu."""
    oficina = buscar_por_id(lista, id_oficina)
    if oficina is None:
        return False
    lista.remove(oficina)
    return True
