"""Analisador léxico da mini-linguagem LOTE."""

import argparse
from collections.abc import Iterator
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
import sys


class Tipo(StrEnum):
    PALAVRA_RESERVADA = "PALAVRA_RESERVADA"
    IDENTIFICADOR = "IDENTIFICADOR"
    INTEIRO = "INTEIRO"
    DECIMAL = "DECIMAL"
    OPERADOR_ARITMETICO = "OPERADOR_ARITMETICO"
    ATRIBUICAO = "ATRIBUICAO"
    DELIMITADOR = "DELIMITADOR"


@dataclass(frozen=True, slots=True)
class Token:
    tipo: Tipo
    lexema: str
    linha: int
    coluna: int


@dataclass(frozen=True, slots=True)
class Diagnostico:
    mensagem: str
    linha: int
    coluna: int


RESERVADAS = frozenset({"item", "entrada", "saida", "preco"})
SIMBOLOS = {
    "+": Tipo.OPERADOR_ARITMETICO,
    "-": Tipo.OPERADOR_ARITMETICO,
    "*": Tipo.OPERADOR_ARITMETICO,
    "/": Tipo.OPERADOR_ARITMETICO,
    "=": Tipo.ATRIBUICAO,
    ";": Tipo.DELIMITADOR,
}

# Cada linha define todas as transições do estado.
DELTA_ID = {
    "s0": {"A": "s1", "D": "m", "P": "m", "X": "m"},
    "s1": {"A": "s1", "D": "s1", "P": "m", "X": "m"},
    "m":  {"A": "m",  "D": "m", "P": "m", "X": "m"},
}
DELTA_NUM = {
    "q0": {"A": "m", "D": "i", "P": "m", "X": "m"},
    "i":  {"A": "m", "D": "i", "P": "p", "X": "m"},
    "p":  {"A": "m", "D": "d", "P": "m", "X": "m"},
    "d":  {"A": "m", "D": "d", "P": "m", "X": "m"},
    "m":  {"A": "m", "D": "m", "P": "m", "X": "m"},
}
FINAIS_NUM = {"i": Tipo.INTEIRO, "d": Tipo.DECIMAL}


def classe(caractere: str) -> str:
    """Classifica um caractere em A, D, P ou X."""
    if "A" <= caractere <= "Z" or "a" <= caractere <= "z" or caractere == "_":
        return "A"
    if "0" <= caractere <= "9":
        return "D"
    if caractere == ".":
        return "P"
    return "X"


def percorrer_afd(
    texto: str, inicio: int, estado: str, delta: dict[str, dict[str, str]]
) -> tuple[int, str]:
    """Retorna o limite do trecho e o último estado antes da transição a m."""
    posicao = inicio
    while posicao < len(texto):
        destino = delta[estado][classe(texto[posicao])]
        if destino == "m":
            break
        estado = destino
        posicao += 1
    return posicao, estado


def analisar(texto: str) -> Iterator[Token | Diagnostico]:
    """Produz tokens e diagnósticos na ordem da entrada."""
    texto = texto.replace("\r\n", "\n").replace("\r", "\n")
    inicio = 0
    linha = coluna = 1

    while inicio < len(texto):
        caractere = texto[inicio]
        if caractere == "\n":
            inicio += 1
            linha += 1
            coluna = 1
            continue
        if caractere in " \t":
            inicio += 1
            coluna += 1
            continue

        simbolo = classe(caractere)
        fim = inicio + 1
        if simbolo == "A":
            fim, _ = percorrer_afd(texto, inicio, "s0", DELTA_ID)
            lexema = texto[inicio:fim]
            tipo = Tipo.PALAVRA_RESERVADA if lexema in RESERVADAS else Tipo.IDENTIFICADOR
            yield Token(tipo, lexema, linha, coluna)
        elif simbolo == "D":
            fim, estado = percorrer_afd(texto, inicio, "q0", DELTA_NUM)
            lexema = texto[inicio:fim]
            if estado == "p":
                mensagem = f"número decimal incompleto {lexema!r}: esperado dígito após o ponto"
                yield Diagnostico(mensagem, linha, coluna)
            else:
                yield Token(FINAIS_NUM[estado], lexema, linha, coluna)
        elif caractere in SIMBOLOS:
            yield Token(SIMBOLOS[caractere], caractere, linha, coluna)
        else:
            yield Diagnostico(f"caractere inválido {caractere!r}", linha, coluna)

        coluna += fim - inicio
        inicio = fim


def main() -> int:
    parser = argparse.ArgumentParser(description="Analisa tokens de um arquivo .lote.")
    parser.add_argument("arquivo", type=Path, help="arquivo .lote em UTF-8")
    arquivo = parser.parse_args().arquivo
    if arquivo.suffix.lower() != ".lote":
        parser.error("o arquivo deve ter extensão .lote")

    try:
        texto = arquivo.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print(f"{arquivo}: o conteúdo precisa estar em UTF-8", file=sys.stderr)
        return 2
    except OSError as erro:
        print(f"{arquivo}: falha de leitura ({erro.strerror})", file=sys.stderr)
        return 2

    status = 0
    for evento in analisar(texto):
        posicao = f"linha {evento.linha} | coluna {evento.coluna}"
        if isinstance(evento, Token):
            print(f"{evento.tipo:<19} | {evento.lexema} | {posicao}")
        else:
            status = 1
            print(f"ERRO LÉXICO | {evento.mensagem} | {posicao}", file=sys.stderr)
    return status


if __name__ == "__main__":
    sys.exit(main())
