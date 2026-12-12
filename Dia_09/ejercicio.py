def buscarSaco(manifiesto, anden):
    for elemento in manifiesto:
        if (manifiesto.count(elemento) != anden.count(elemento)):
            return elemento
    return None