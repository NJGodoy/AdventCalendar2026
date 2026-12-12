def emparejarGuantes(colores):
    dict = {}
    for c in colores:
        if c not in dict:
            dict[c] = 0
        dict[c] += 1

    counter = 0
    for valor in dict.values():
        counter += valor // 2
    return counter