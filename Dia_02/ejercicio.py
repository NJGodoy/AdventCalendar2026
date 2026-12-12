def contarSellos(pesos):
    counter = 0
    for peso in pesos:
        counter += peso // 20
        if (peso % 20) > 0:
            counter += 1
    return counter