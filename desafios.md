# Desafios

Escreva um programa `.chrvmt` que faça o que cada desafio pede. Os desafios estão em **faixas**, do mais fácil pro mais difícil: comece pela Faixa 1 e só suba quando estiver confortável.

Pra testar no Terminal, passe a entrada com `echo`:

```
echo 5 | python3 charvomit.py meu_programa.chrvmt
```

Para dois números, separe por espaço: `echo 9 4 | python3 charvomit.py ...`. Ou, sem instalar nada, cole o código no interpretador online.

<details>
<summary>Truques que aparecem o tempo todo</summary>

- **Mover um valor** da célula atual pra vizinha: `{->+<}`
- **Copiar um valor**: mova pra duas células (`{->+>+<<}`) e depois devolva uma delas pra origem.
- **Zerar uma célula**: `{-}`
- **Fazer um "se"**: `[ ... ]` executa o bloco uma vez se a célula for diferente de 0.
- **Dentro de um laço**, os `>` e os `<` precisam se anular, pra você voltar à célula que o laço testa. Se não, loop infinito!

</details>

Soluções de referência ficam na pasta [`solucoes/`](solucoes/). Tente sozinho primeiro! 😄

---

## Faixa 1: Aquecimento
Só `+ - > < * !` e, no fim, o primeiro laço. Nada de copiar valores ainda.

### 1. A letra A
Imprima a letra `A` (valor 65 na tabela ASCII) com `!`.

Saída esperada: `A`

> **Dica:** Dá pra fazer com 65 `+` seguidos, mas um laço encurta (5 vezes 13).

### 2. De 1 a 5
Sem ler nada, imprima `1 2 3 4 5` com `*`.

Saída esperada: `1 2 3 4 5`

### 3. Mais cinco
Leia `n` e imprima `n + 5`, com `*`.

| Entrada | Saída |
|---|---|
| `4` | `9` |
| `0` | `5` |
| `10` | `15` |

### 4. Antes e depois
Leia `n` e imprima o antecessor e o sucessor dele (`n - 1` e `n + 1`), com `*`.

| Entrada | Saída |
|---|---|
| `5` | `4 6` |
| `1` | `0 2` |

### 5. Contagem regressiva
Leia `n` e imprima `n n-1 ... 1`, com `*`. Seu primeiro laço!

| Entrada | Saída |
|---|---|
| `5` | `5 4 3 2 1` |
| `1` | `1` |
| `0` | (nada) |

> **Dica:** O laço `{ ... }` repete enquanto a célula atual for diferente de 0.

### 6. Cinco asteriscos
Imprima `*****` (cinco asteriscos seguidos) com `!`. O `*` vale 42 na tabela ASCII.

Saída esperada: `*****`

> **Dica:** Montar o 42 com um laço (6 vezes 7) é mais curto do que escrever 42 `+`.

### 7. Oi
Imprima a palavra `Oi` com `!`. O `O` vale 79 e o `i` vale 105.

Saída esperada: `Oi`

> **Dica:** Depois de imprimir uma letra, ajuste a mesma célula pra chegar na próxima.

---

## Faixa 2: Mover valores
Duas células e um laço que passa o valor de uma pra outra.

### 8. O dobro
Leia `n` e imprima o dobro dele, com `*`.

| Entrada | Saída |
|---|---|
| `4` | `8` |
| `21` | `42` |
| `0` | `0` |

> **Dica:** O trecho `{->++<}` passa o valor da célula 0 pra célula 1, somando 2 por volta.

### 9. O triplo
Leia `n` e imprima o triplo dele, com `*`.

| Entrada | Saída |
|---|---|
| `4` | `12` |
| `7` | `21` |
| `0` | `0` |

### 10. Subtração
Leia `a` e `b` (com `a >= b`) e imprima `a - b`, com `*`.

| Entrada | Saída |
|---|---|
| `9 4` | `5` |
| `5 5` | `0` |
| `7 0` | `7` |

> **Dica:** A cada volta, tire 1 das duas células.

### 11. Contagem crescente
Leia `n` e imprima `1 2 3 ... n`, com `*`.

| Entrada | Saída |
|---|---|
| `4` | `1 2 3 4` |
| `1` | `1` |
| `0` | (nada) |

> **Dica:** Uma célula conta quantas voltas faltam, e a outra é o número que você imprime.

### 12. Soma de dois
Leia `a` e `b` e imprima `a + b`, com `*`.

| Entrada | Saída |
|---|---|
| `3 4` | `7` |
| `0 0` | `0` |
| `10 25` | `35` |

> **Dica:** Mover um valor pra uma célula que já tem outro valor soma os dois.

---

## Faixa 3: Copiar valores e `[ ]`
Aqui entram a cópia de valores, o `if` e laços mais espertos.

### 13. Fileira de asteriscos
Leia `n` e imprima `n` caracteres `*` seguidos, com `!`.

| Entrada | Saída |
|---|---|
| `5` | `*****` |
| `3` | `***` |
| `0` | (nada) |

> **Dica:** Monte o 42 numa célula com um laço e use `n` como contador de repetições.

### 14. Soma de 1 até n
Leia `n` e imprima `1 + 2 + ... + n`, com `*`.

| Entrada | Saída |
|---|---|
| `4` | `10` |
| `10` | `55` |
| `0` | `0` |

> **Dica:** Dentro do laço você precisa somar o valor atual sem perdê-lo: mova pra duas células e devolva uma.

### 15. Par ou ímpar
Leia `n` e imprima `0` se ele for par ou `1` se for ímpar, com `*`.

| Entrada | Saída |
|---|---|
| `0` | `0` |
| `4` | `0` |
| `7` | `1` |
| `101` | `1` |

> **Dica:** Não existe resto. Pense em tirar 2 por volta e em usar `[ ]` pra não passar do zero.

### 16. O menor de dois
Leia `a` e `b` e imprima o menor dos dois, com `*`.

| Entrada | Saída |
|---|---|
| `5 3` | `3` |
| `3 5` | `3` |
| `4 4` | `4` |
| `0 7` | `0` |

> **Dica:** Um laço que só conta quando as duas células ainda são diferentes de 0.

---

## Faixa 4: Chefões
Juntam tudo. Respire fundo.

### 17. A escada
Leia `n` e imprima uma escada de asteriscos: 1 na primeira linha, 2 na segunda, até `n`, com `!`.

Para `n = 3`:

```
*
**
***
```

Para `n = 1`:

```
*
```

Para `n = 0`: (nada)

> **Dica:** Você vai precisar do 42 (`*`) e do 10 (quebra de linha) em células, e de um laço dentro de outro.

### 18. Multiplicação
Leia `a` e `b` e imprima `a × b`, com `*`.

| Entrada | Saída |
|---|---|
| `6 7` | `42` |
| `9 1` | `9` |
| `0 5` | `0` |

> **Dica:** Some `b` em um resultado `a` vezes, copiando `b` pra não perdê-lo.

### 19. Tabuada
Leia `n` e imprima `n × 1`, `n × 2`, até `n × 10`, separados por espaço, com `*`.

| Entrada | Saída |
|---|---|
| `3` | `3 6 9 12 15 18 21 24 27 30` |
| `7` | `7 14 21 28 35 42 49 56 63 70` |

> **Dica:** Some `n` dez vezes, imprimindo o acumulado a cada soma.

### 20. Potência de 2
Leia `n` e imprima 2 elevado a `n`, com `*`.

| Entrada | Saída |
|---|---|
| `0` | `1` |
| `3` | `8` |
| `10` | `1024` |

> **Dica:** Dobrar um valor é mover ele pra outra célula somando 2 por vez, e depois trazê-lo de volta.

### 21. Fibonacci
Leia `n` e imprima os `n` primeiros números de Fibonacci (`1 1 2 3 5 8 ...`), com `*`.

| Entrada | Saída |
|---|---|
| `1` | `1` |
| `5` | `1 1 2 3 5` |
| `7` | `1 1 2 3 5 8 13` |
| `0` | (nada) |

> **Dica:** Guarde dois números lado a lado: a cada volta, o primeiro vira o segundo e o segundo vira a soma dos dois.