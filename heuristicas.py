# heuristicas.py

import math

def manhattan(estado, objetivo):
    distancia = 0
    for i in range(9):
        if estado[i] != 0:
            x1, y1 = divmod(i, 3)
            x2, y2 = divmod(objetivo.index(estado[i]), 3)
            distancia += abs(x1 - x2) + abs(y1 - y2)
    return distancia

def euclidiana(estado, objetivo):
    d = 0
    for i in range(9):
        if estado[i] != 0:
            x1, y1 = divmod(i, 3)
            x2, y2 = divmod(objetivo.index(estado[i]), 3)
            d += math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
    return d

def chebyshev(estado, objetivo):
    d = 0
    for i in range(9):
        if estado[i] != 0:
            x1, y1 = divmod(i, 3)
            x2, y2 = divmod(objetivo.index(estado[i]), 3)
            d += max(abs(x1 - x2), abs(y1 - y2))
    return d