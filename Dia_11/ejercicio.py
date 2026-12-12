def seSolapa(turno1, turno2):
    if turno1[0] <= turno2[0] <= turno1[1] + 1:
        return True
    if turno1[0] + 1 <= turno2[1] <= turno1[1]:
        return True
    return False

def ordenarTurnos(turnos):
    turnos.sort(key=lambda x: x[0])
    return turnos

def unirGuardias(turnos):
    turnos_ordenados = ordenarTurnos(turnos)
    resultado = []
    if len(turnos_ordenados) < 2:
        return turnos_ordenados
    if seSolapa(turnos_ordenados[0], turnos_ordenados[1]):
        nuevoTurno = (min(turnos_ordenados[0][0], turnos_ordenados[1][0]), max(turnos_ordenados[0][1], turnos_ordenados[1][1]))
        resultado.append(nuevoTurno)
        return unirGuardias(resultado + turnos_ordenados[2:])
    return [turnos_ordenados[0]] + unirGuardias(turnos_ordenados[1:])