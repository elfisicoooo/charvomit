## Desafios

Escreva um programa `.chrvmt` que faça o que cada desafio pede. Abra uma issue ou um pull request com a sua solução!

Pra testar: `echo 5 | python3 charvomit.py meu_programa.chrvmt`

### 1. O triplo (médio)
Leia `n` e imprima o triplo dele, com `*`.

| Entrada | Saída |
|---|---|
| `4` | `12` |
| `7` | `21` |
| `0` | `0` |

### 2. Fileira de asteriscos (difícil)
Leia `n` e imprima `n` caracteres `*` seguidos, com `!`.

| Entrada | Saída |
|---|---|
| `5` | `*****` |
| `3` | `***` |
| `0` | (nada) |

### 3. Subtração (fácil)
Leia `a` e `b` (com `a >= b`) e imprima `a - b`.

| Entrada | Saída |
|---|---|
| `9 4` | `5` |
| `5 5` | `0` |
| `7 0` | `7` |

### 4. Contagem crescente (médio)
Leia `n` e imprima `1 2 3 ... n`.

| Entrada | Saída |
|---|---|
| `4` | `1 2 3 4` |
| `1` | `1` |
| `0` | (nada) |

### 5. Soma de 1 até n (difícil)
Leia `n` e imprima `1 + 2 + ... + n`.

| Entrada | Saída |
|---|---|
| `4` | `10` |
| `10` | `55` |
| `0` | `0` |

### 6. Par ou ímpar (difícil)
Leia `n` e imprima `0` se ele for par ou `1` se for ímpar.

| Entrada | Saída |
|---|---|
| `0` | `0` |
| `4` | `0` |
| `7` | `1` |

### 7. A escada (chefão)
Leia `n` e imprima uma escada de asteriscos, com 1 na primeira linha, 2 na segunda, até `n`.

Para `n = 3`:

```
*
**
***
```