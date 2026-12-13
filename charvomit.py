#!/usr/bin/env python3
"""CharVomit - interpretador da linguagem esotérica CharVomit (.chrvmt)

Uso:
    python3 charvomit.py programa.chrvmt
"""

import sys

SIMBOLOS = set("+-<>Oo*!?{}[]")
FECHAMENTO = {"{": "}", "[": "]"}


class ErroCharVomit(Exception):
    pass


def compilar(codigo):
    """Separa as instruções, guarda a posição de cada uma e casa os pares { } e [ ]."""
    ops, pos = [], []
    for n, linha in enumerate(codigo.splitlines(), 1):
        for c, ch in enumerate(linha, 1):
            if ch in SIMBOLOS:  # qualquer outro caractere é ignorado (não há comentários)
                ops.append(ch)
                pos.append((n, c))

    pares = {}
    pilha = []
    for i, ch in enumerate(ops):
        if ch in FECHAMENTO:
            pilha.append(i)
        elif ch in FECHAMENTO.values():
            if not pilha:
                l, c = pos[i]
                raise ErroCharVomit(f"'{ch}' sem abertura (linha {l}, coluna {c})")
            j = pilha.pop()
            if FECHAMENTO[ops[j]] != ch:
                l, c = pos[i]
                raise ErroCharVomit(
                    f"'{ch}' não fecha '{ops[j]}' (linha {l}, coluna {c})"
                )
            pares[i] = j
            pares[j] = i
    if pilha:
        l, c = pos[pilha[-1]]
        raise ErroCharVomit(f"'{ops[pilha[-1]]}' nunca foi fechado (linha {l}, coluna {c})")
    return ops, pos, pares


class Entrada:
    """Lê números inteiros separados por espaço ou quebra de linha."""

    def __init__(self):
        self.fila = []

    def proximo(self):
        while not self.fila:
            if sys.stdin.isatty():
                print("? ", end="", file=sys.stderr, flush=True)
            linha = sys.stdin.readline()
            if linha == "":
                raise ErroCharVomit("a entrada acabou, mas o programa pediu outro número")
            self.fila = linha.split()
        token = self.fila.pop(0)
        try:
            return int(token)
        except ValueError:
            raise ErroCharVomit(f"'{token}' não é um número inteiro")


def executar(codigo):
    ops, pos, pares = compilar(codigo)
    entrada = Entrada()
    fita = [0]  # o vector
    cur = 0     # o cursor
    i = 0
    ultimo_foi_numero = False

    def erro(msg):
        l, c = pos[i]
        return ErroCharVomit(f"{msg} (linha {l}, coluna {c})")

    while i < len(ops):
        ch = ops[i]
        if ch == "+":
            fita[cur] += 1
        elif ch == "-":
            fita[cur] -= 1
        elif ch == ">":
            if cur + 1 >= len(fita):
                raise erro("o cursor saiu do vector pela direita (use O para criar uma célula)")
            cur += 1
        elif ch == "<":
            if cur == 0:
                raise erro("o cursor saiu do vector pela esquerda")
            cur -= 1
        elif ch == "O":
            fita.append(0)
        elif ch == "o":
            if len(fita) == 1:
                raise erro("o vector não pode ficar vazio")
            fita.pop()
            if cur >= len(fita):
                cur = len(fita) - 1
        elif ch == "*":
            print(fita[cur], end=" ", flush=True)
            ultimo_foi_numero = True
        elif ch == "!":
            try:
                print(chr(fita[cur]), end="", flush=True)
            except (ValueError, OverflowError):
                raise erro(f"o valor {fita[cur]} não é um caractere válido")
            ultimo_foi_numero = False
        elif ch == "?":
            fita[cur] = entrada.proximo()
        elif ch in "{[":
            if fita[cur] == 0:
                i = pares[i]
        elif ch == "}":
            if fita[cur] != 0:
                i = pares[i]
        # ']' não faz nada
        i += 1

    if ultimo_foi_numero:
        print()


def main():
    if len(sys.argv) != 2:
        print("Uso: python3 charvomit.py programa.chrvmt", file=sys.stderr)
        sys.exit(1)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            codigo = f.read()
        executar(codigo)
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {sys.argv[1]}", file=sys.stderr)
        sys.exit(1)
    except ErroCharVomit as e:
        print(f"\nErro: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nInterrompido.", file=sys.stderr)
        sys.exit(130)


if __name__ == "__main__":
    main()
