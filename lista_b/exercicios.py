"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------


def passagem_bubble(lista):
    """Uma passagem completa da esquerda para a direita."""
    resultado = lista.copy()

    for i in range(len(resultado) - 1):
        if resultado[i] > resultado[i + 1]:
            resultado[i], resultado[i + 1] = resultado[i + 1], resultado[i]

    return resultado


def bubble_sort(lista):
    """Bubble sort crescente com contagem de comparações e trocas."""
    resultado = lista.copy()
    comparacoes = 0
    trocas = 0

    for i in range(len(resultado) - 1):
        houve_troca = False

        for j in range(len(resultado) - 1 - i):
            comparacoes += 1

            if resultado[j] > resultado[j + 1]:
                resultado[j], resultado[j + 1] = resultado[j + 1], resultado[j]
                trocas += 1
                houve_troca = True

        if not houve_troca:
            break

    return resultado, comparacoes, trocas


def selection_sort(lista):
    """Selection sort crescente."""
    resultado = lista.copy()
    comparacoes = 0
    trocas = 0

    for i in range(len(resultado) - 1):
        menor = i

        for j in range(i + 1, len(resultado)):
            comparacoes += 1

            if resultado[j] < resultado[menor]:
                menor = j

        if menor != i:
            resultado[i], resultado[menor] = resultado[menor], resultado[i]
            trocas += 1

    return resultado, comparacoes, trocas


def insertion_sort(lista):
    """Insertion sort crescente."""
    resultado = lista.copy()

    for i in range(1, len(resultado)):
        valor = resultado[i]
        j = i - 1

        while j >= 0 and resultado[j] > valor:
            resultado[j + 1] = resultado[j]
            j -= 1

        resultado[j + 1] = valor

    return resultado


def quicksort(lista):
    """Quicksort recursivo."""
    if len(lista) <= 1:
        return lista.copy()

    pivo = lista[len(lista) // 2]

    menores = []
    iguais = []
    maiores = []

    for valor in lista:
        if valor < pivo:
            menores.append(valor)
        elif valor > pivo:
            maiores.append(valor)
        else:
            iguais.append(valor)

    return quicksort(menores) + iguais + quicksort(maiores)


# ---------- Bloco 2: dois indices e janela ----------


def eh_palindromo(texto):
    """Verifica se o texto é igual de trás para frente."""
    esquerda = 0
    direita = len(texto) - 1

    while esquerda < direita:
        if texto[esquerda] != texto[direita]:
            return False

        esquerda += 1
        direita -= 1

    return True


def par_que_soma(lista, alvo):
    """Encontra dois índices distintos cuja soma é o alvo."""
    esquerda = 0
    direita = len(lista) - 1

    while esquerda < direita:
        soma = lista[esquerda] + lista[direita]

        if soma == alvo:
            return esquerda, direita
        elif soma < alvo:
            esquerda += 1
        else:
            direita -= 1

    return -1, -1


def remove_repetidos_ordenada(lista):
    """Remove valores repetidos de uma lista ordenada."""
    if not lista:
        return []

    resultado = [lista[0]]

    for i in range(1, len(lista)):
        if lista[i] != lista[i - 1]:
            resultado.append(lista[i])

    return resultado


def soma_maxima_janela(lista, k):
    """Maior soma de um trecho consecutivo de tamanho k."""
    soma = sum(lista[:k])
    maior = soma

    for i in range(k, len(lista)):
        soma += lista[i] - lista[i - k]

        if soma > maior:
            maior = soma

    return maior


def conta_janelas_acima(lista, k, limite):
    """Conta janelas de tamanho k com soma maior que limite."""
    soma = sum(lista[:k])
    contador = 0

    if soma > limite:
        contador += 1

    for i in range(k, len(lista)):
        soma += lista[i] - lista[i - k]

        if soma > limite:
            contador += 1

    return contador


# ---------- Bloco 3: contagem por chave ----------


def conta_frequencias(lista):
    """Dicionário com a frequência de cada valor."""
    frequencias = {}

    for valor in lista:
        if valor in frequencias:
            frequencias[valor] += 1
        else:
            frequencias[valor] = 1

    return frequencias


def mais_frequente(lista):
    """Valor mais frequente; em empate, o primeiro que apareceu."""
    frequencias = conta_frequencias(lista)

    maior_frequencia = 0
    resultado = None

    for valor in lista:
        if frequencias[valor] > maior_frequencia:
            maior_frequencia = frequencias[valor]
            resultado = valor

    return resultado


def primeiro_unico(lista):
    """Primeiro valor que aparece uma única vez."""
    frequencias = conta_frequencias(lista)

    for valor in lista:
        if frequencias[valor] == 1:
            return valor

    return None
