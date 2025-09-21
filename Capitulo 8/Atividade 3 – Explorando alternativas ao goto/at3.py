def processa_lista(lista):
    for n in lista:
        if n == 0:
            print("Zero encontrado. Encerrando com break.")
            break
        if n < 0:
            continue
        if n % 2 == 0:
            return n * 2
    return None

numeros = [5, -3, 7, -2, 4, 0, 10]
resultado = processa_lista(numeros)
print("Resultado:", resultado)
