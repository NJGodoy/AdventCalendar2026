def filtrarBuzon(codigos, color):
    filtro = list(filter(
        lambda codigo: codigo.split("-")[0] == color,
        codigos
    ))
    return filtro