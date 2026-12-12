def saludar(nombre):
    nombre = nombre.strip()
    if not nombre:
        return "¡Feliz Navidad!"
    return f"¡Feliz Navidad, {nombre}!"