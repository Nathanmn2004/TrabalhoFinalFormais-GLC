# Explicação do analisador sintático

Este arquivo explica, de forma simples, como funciona cada função do código do analisador sintático de expressões aritméticas.

## Objetivo do programa

O programa recebe uma expressão que segue esta gramática:

- `E → ( E Op E )`
- `E → a`
- `Op → + | - | * | /`

Ou seja, ele aceita:

- o terminal `a`
- ou expressões entre parênteses com:
  - uma expressão à esquerda
  - um operador no meio
  - uma expressão à direita

Exemplos válidos:

- `a`
- `(a+a)`
- `((a+a)/(a*a))`

Depois de analisar a expressão, o programa monta uma árvore sintática e a imprime de forma organizada no terminal.

---

## Estrutura geral

O código foi feito sem classes, apenas com funções.  
A árvore sintática é representada com dicionários no formato:

```python
{
    "valor": ...,
    "esquerda": ...,
    "direita": ...
}
```

---

## Funções do código

## 1. `criar_no(valor, esquerda=None, direita=None)`

### Para que serve
Cria um nó da árvore sintática.

### Como funciona
Recebe:
- `valor`: o conteúdo do nó, como `a`, `+`, `-`, `*` ou `/`
- `esquerda`: filho da esquerda
- `direita`: filho da direita

Retorna um dicionário representando esse nó.

### Exemplo
```python
criar_no("+", criar_no("a"), criar_no("a"))
```

Isso representa a árvore da expressão:

```text
(a+a)
```

---

## 2. `to_pretty_tree(no, prefixo="", eh_ultimo=True)`

### Para que serve
Transforma a árvore em um texto bonito para exibição no terminal.

### Como funciona
Ela percorre a árvore recursivamente e monta uma string com conectores visuais, como:

- `└──`
- `├──`
- `│`

Assim, a árvore aparece organizada hierarquicamente.

### Parâmetros
- `no`: nó atual da árvore
- `prefixo`: espaços e barras usados para alinhar visualmente
- `eh_ultimo`: informa se aquele nó é o último filho do nível atual

### Exemplo de saída
Para a expressão `((a+a)/(a*a))`, a função gera algo assim:

```text
└── /
    ├── +
    │   ├── a
    │   └── a
    └── *
        ├── a
        └── a
```

---

## 3. `prox(cadeia, pos)`

### Para que serve
Retorna o próximo caractere da cadeia sem consumi-lo.

### Como funciona
- Se `pos` ainda estiver dentro da string, retorna `cadeia[pos]`
- Se tiver chegado ao final, retorna `""`

### Exemplo
```python
prox("(a+a)", 0)
```

Retorna:

```python
"("
```

---

## 4. `consumir(cadeia, pos, esperado)`

### Para que serve
Verifica se o caractere atual é exatamente o que se espera e, se for, avança a posição.

### Como funciona
- Pega o caractere atual usando `prox`
- Compara com o valor esperado
- Se forem iguais, retorna `pos + 1`
- Se forem diferentes, lança erro de sintaxe

### Exemplo
```python
pos = consumir("(a+a)", 0, "(")
```

Nesse caso, retorna `1`.

### Quando dá erro
Se o programa espera `)` e encontra `+`, por exemplo, ele gera uma exceção com a posição do erro.

---

## 5. `analisar_op(cadeia, pos)`

### Para que serve
Analisa um operador da gramática.

### Como funciona
Verifica se o caractere atual é um dos operadores válidos:

- `+`
- `-`
- `*`
- `/`

Se for válido:
- consome o operador
- retorna o operador e a nova posição

Se não for válido:
- lança erro

### Retorno
Ela retorna dois valores:
1. o operador encontrado
2. a nova posição

### Exemplo
```python
op, pos = analisar_op("(a+a)", 2)
```

Retorna algo equivalente a:

```python
("+", 3)
```

---

## 6. `analisar_e(cadeia, pos)`

### Para que serve
Analisa o não terminal `E`, que é a parte principal da gramática.

### Como funciona
Essa é a função mais importante do programa.

Ela implementa estas duas regras:

- `E → a`
- `E → ( E Op E )`

### Caso 1: expressão simples
Se o caractere atual for `a`:
- consome `a`
- cria um nó terminal
- retorna o nó e a nova posição

### Caso 2: expressão entre parênteses
Se o caractere atual for `(`:
1. consome `(`
2. analisa a expressão da esquerda com `analisar_e`
3. analisa o operador com `analisar_op`
4. analisa a expressão da direita com `analisar_e`
5. verifica se há `)`
6. consome `)`
7. cria um nó com o operador no centro e os dois filhos

### Se não for nenhum dos dois casos
A função gera erro de sintaxe.

### Exemplo lógico
Para a entrada:

```text
(a+a)
```

A função faz, em essência:

1. encontra `(`
2. lê `a`
3. lê `+`
4. lê `a`
5. lê `)`

E monta a árvore:

```text
+
├── a
└── a
```

### Retorno
Ela retorna:
1. a subárvore construída
2. a nova posição na string

---

## 7. `analisar(cadeia)`

### Para que serve
Inicia a análise completa da expressão.

### Como funciona
1. Remove espaços da string
2. Chama `analisar_e(cadeia, 0)` para começar do início
3. Verifica se toda a cadeia foi consumida
4. Se sobrar algum símbolo, gera erro
5. Se estiver tudo certo, retorna a árvore final

### Por que essa verificação é importante
Sem essa checagem, o programa poderia aceitar só uma parte da expressão e ignorar o resto.

Por exemplo, a entrada:

```text
a+
```

não pode ser aceita, porque o `+` sobra no final.

---

## 8. `main()`

### Para que serve
É a função principal do programa.

### Como funciona
- Se o usuário passou uma expressão pela linha de comando, ela usa essa expressão
- Caso contrário, pede a expressão pelo teclado
- Chama `analisar`
- Mostra a árvore sintática formatada
- Se ocorrer erro, mostra a mensagem de erro

### Exemplo
Se o usuário rodar:

```bash
python programa.py "((a+a)/(a*a))"
```

a `main()` recebe essa expressão, analisa e imprime a árvore.

---

## Fluxo completo do programa

O funcionamento geral é este:

1. O usuário digita uma expressão
2. A função `main()` recebe essa expressão
3. `analisar()` inicia a análise
4. `analisar_e()` processa a estrutura da gramática
5. `analisar_op()` reconhece operadores
6. `consumir()` valida cada símbolo esperado
7. `criar_no()` monta os nós da árvore
8. `to_pretty_tree()` transforma a árvore em texto bonito
9. O resultado é exibido no terminal

---

## Exemplo completo

Entrada:

```text
((a+a)/(a*a))
```

Árvore produzida:

```text
└── /
    ├── +
    │   ├── a
    │   └── a
    └── *
        ├── a
        └── a
```

---

## Resumo rápido das funções

- `criar_no(...)`  
  Cria um nó da árvore.

- `to_pretty_tree(...)`  
  Formata a árvore para exibição no terminal.

- `prox(...)`  
  Mostra o caractere atual sem avançar.

- `consumir(...)`  
  Confirma que o caractere atual é o esperado e avança.

- `analisar_op(...)`  
  Lê um operador válido.

- `analisar_e(...)`  
  Analisa expressões segundo a gramática.

- `analisar(...)`  
  Controla a análise completa da cadeia.

- `main()`  
  Executa o programa e mostra o resultado.

---

## Observação final

Esse código usa **análise sintática recursiva descendente**, porque:

- cada não terminal da gramática vira uma função
- a função chama outras funções conforme as produções da gramática
- a estrutura da árvore é construída durante a análise

Isso faz com que o código fique fácil de entender e muito próximo da gramática formal.
