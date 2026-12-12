def girarCinta(paquetes, avances):
    if not paquetes:
        return  []
    for _ in range(avances % len(paquetes)):
        paquete = paquetes.pop(0)
        paquetes.append(paquete)
    return paquetes