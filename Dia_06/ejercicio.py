def seguirHuellas(ruta):
    direcciones = {"N": [0, 1], "S": [0, -1], "E": [1, 0], "O": [-1, 0]}
    posicion = [0, 0]
    for paso in ruta:
        posicion[0] += direcciones[paso][0]
        posicion[1] += direcciones[paso][1]
    return posicion