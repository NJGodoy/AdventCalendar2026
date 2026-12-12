def cargarTrineo(pesos, capacidad):
    paquetes_cargados = 0
    carga = 0
    for peso in pesos:
        if (peso + carga) <= capacidad:
            carga += peso
            paquetes_cargados += 1
        else:
            return paquetes_cargados
    return paquetes_cargados