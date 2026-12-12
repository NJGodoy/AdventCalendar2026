def minimoSellos(valores, importe):
    if importe == 0:
        return 0

    if not valores:
        return -1

    cantidad_sellos_minima = -1

    for valor in valores:
        if valor > importe:
            continue

        subproblema = minimoSellos(valores, importe - valor)

        if subproblema == -1:
            continue

        cantidad_actual = subproblema + 1
        if (cantidad_sellos_minima == -1
            or cantidad_actual < cantidad_sellos_minima):
            cantidad_sellos_minima = cantidad_actual

    return cantidad_sellos_minima