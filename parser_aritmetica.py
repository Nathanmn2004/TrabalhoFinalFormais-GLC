import sys


def criar_no(valor, esquerda=None, direita=None):
    return {
        "valor": valor,
        "esquerda": esquerda,
        "direita": direita
    }


def to_pretty_tree(no, prefixo="", eh_ultimo=True):
    if no is None:
        return ""

    conector = "└── " if eh_ultimo else "├── "
    resultado = f"{prefixo}{conector}{no['valor']}\n"

    filhos = []
    if no["esquerda"] is not None:
        filhos.append(no["esquerda"])
    if no["direita"] is not None:
        filhos.append(no["direita"])

    novo_prefixo = prefixo + ("    " if eh_ultimo else "│   ")

    for i, filho in enumerate(filhos):
        ultimo_filho = i == len(filhos) - 1
        resultado += to_pretty_tree(filho, novo_prefixo, ultimo_filho)

    return resultado


def prox(cadeia, posicao):
    if posicao < len(cadeia):
        return cadeia[posicao]
    return ""


def consumir(cadeia, posicao, esperado):
    atual = prox(cadeia, posicao)
    if atual != esperado:
        raise ValueError(
            f"Erro de sintaxe: esperava '{esperado}', mas encontrou '{atual}' na posicaoição {posicao}"
        )
    return posicao + 1


def analisar_op(cadeia, posicao):
    atual = prox(cadeia, posicao)

    if atual in "+-*/":
        posicao = consumir(cadeia, posicao, atual)
        return atual, posicao

    raise ValueError(
        f"Erro de sintaxe: operador inválido '{atual}' na posicaoição {posicao}"
    )


def analisar_e(cadeia, posicao):
    atual = prox(cadeia, posicao)

    if atual == "a":
        posicao = consumir(cadeia, posicao, "a")
        return criar_no("a"), posicao

    if atual == "(":
        posicao = consumir(cadeia, posicao, "(")
        esquerda, posicao = analisar_e(cadeia, posicao)
        op, posicao = analisar_op(cadeia, posicao)
        direita, posicao = analisar_e(cadeia, posicao)

        if prox(cadeia, posicao) != ")":
            raise ValueError(
                f"Erro de sintaxe: esperava ')' na posicaoição {posicao}, mas encontrou '{prox(cadeia, posicao)}'"
            )

        posicao = consumir(cadeia, posicao, ")")
        return criar_no(op, esquerda, direita), posicao

    raise ValueError(
        f"Erro de sintaxe: símbolo inesperado '{atual}' na posicaoição {posicao}"
    )


def analisar(cadeia):
    cadeia = cadeia.replace(" ", "")
    arvore, posicao = analisar_e(cadeia, 0)

    if posicao != len(cadeia):
        raise ValueError(
            f"Erro de sintaxe: símbolo inesperado '{prox(cadeia, posicao)}' na posicaoição {posicao}"
        )

    return arvore


def main():
    if len(sys.argv) > 1:
        expressao = sys.argv[1]
    else:
        expressao = input("Digite a expressão a ser analisada: ")

    try:
        arvore = analisar(expressao)

        print("\n" + "=" * 40)
        print("ÁRVORE SINTÁTICA")
        print("=" * 40)
        print(to_pretty_tree(arvore))

    except ValueError as e:
        print(f"\n[ERRO] {e}")


if __name__ == "__main__":
    main()