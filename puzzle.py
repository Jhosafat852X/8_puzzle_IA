# puzzle.py

def obtener_vecinos(estado):
    vecinos = []
    i = estado.index(0)
    fila, col = divmod(i, 3)

    movimientos = []
    if fila > 0:
        movimientos.append(-3)
    if fila < 2:
        movimientos.append(3)
    if col > 0:
        movimientos.append(-1)
    if col < 2:
        movimientos.append(1)

    for m in movimientos:
        nuevo = list(estado)
        nuevo[i], nuevo[i + m] = nuevo[i + m], nuevo[i]
        vecinos.append(tuple(nuevo))

    return vecinos



