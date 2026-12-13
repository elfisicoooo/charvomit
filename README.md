# CharVomit 🤮

Uma linguagem de programação esotérica que **vomita caracteres**.

As regras foram criadas por ElFísico, enquanto o interpretador e o site foram criados pela IA Claude.

O programa é uma sequência de símbolos que mexe em um **vector** (como o `std::vector` do C++): uma lista de células que pode crescer e encolher, com um cursor apontando para a célula atual.

Arquivos de código usam a extensão **`.chrvmt`**.

## Símbolos

| Símbolo | O que faz | Equivalente em C++ |
|---|---|---|
| `+` | soma 1 na célula atual | `v[i]++` |
| `-` | subtrai 1 da célula atual | `v[i]--` |
| `>` | move o cursor para a direita | `i++` |
| `<` | move o cursor para a esquerda | `i--` |
| `O` (Letra "O" maiúscula)| adiciona uma célula com valor 0 no fim do vector | `v.push_back(0)` |
| `o` (Letra "O" minúscula) | remove a última célula do vector | `v.pop_back()` |
| `*` | imprime o valor da célula atual como **número** | `cout << v[i] << " "` |
| `!` | imprime o valor da célula atual como **caractere** (tabela ASCII/Unicode) | `cout << (char)v[i]` |
| `?` | lê um número inteiro e guarda na célula atual | `cin >> v[i]` |
| `{ ... }` | repete o bloco **enquanto** a célula atual for diferente de 0 | `while (v[i] != 0) { ... }` |
| `[ ... ]` | executa o bloco **uma vez** se a célula atual for diferente de 0 | `if (v[i] != 0) { ... }` |

## Regras

- O vector começa com **uma célula de valor 0**, com o cursor nela.
- `>` e `<` dão erro se o cursor tentar sair do vector (use `O` para criar mais células).
- `o` dá erro se o vector ficar vazio. Se o cursor estava na última célula, ele recua para a anterior.
- `!` dá erro se o valor da célula não for um caractere válido (por exemplo, negativo). Para pular de linha, imprima o valor 10.
- A linguagem **não tem comentários**. Qualquer caractere que não seja um símbolo da tabela é ignorado (espaços, quebras de linha, etc.), mas as letras `O` e `o` e todos os símbolos da tabela **são sempre instruções**, então não escreva texto solto no código.

## Como rodar

Precisa de Python 3.

```
python3 charvomit.py nome_do_programa.chrvmt
```

## Exemplo simples e Programa "Hello, World!"

- Exemplo simples: Lê um inteiro e retorna o triplo:

  ```
  ?O{->+++<}>*
  ```
  
- Hello, World!
  
  ```
  O
  ++++++++++{>+++++++<-}>
  ++!
  +++++++++++++++++++++++++++++!
  +++++++!
  !
  +++!
  -------------------------------------------------------------------!
  ------------!
  +++++++++++++++++++++++++++++++++++++++++++++++++++++++!
  ++++++++++++++++++++++++!
  +++!
  ------!
  --------!
  -------------------------------------------------------------------!
  -----------------------!
  ```
