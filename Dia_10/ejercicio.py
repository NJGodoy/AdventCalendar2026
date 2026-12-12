def comprimirTelegrama(texto):
    if not texto: return ""
    resultado = ""
    letra = texto[0]
    contador = 0
    for i in range(len(texto)):
        if texto[i] == letra:
            contador += 1
        else:
            resultado += f"{contador}{letra}"
            contador = 1
            letra = texto[i]
    resultado += f"{contador}{letra}"
    return resultado