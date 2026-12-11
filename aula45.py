texto = 'luiz'
iterador = iter(texto)

while true:
    try:
        letra = next(iterador)
        print(letra)
    except StopIteration:
        break