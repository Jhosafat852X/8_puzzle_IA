# algoritmos.py

from collections import deque
import time
from puzzle import obtener_vecinos
from heuristicas import manhattan
import heapq

def bfs(inicial, objetivo):
    inicio = time.time()
    cola = deque([(inicial, [])])
    visitados = set()

    while cola:
        estado, camino = cola.popleft()

        if estado == objetivo:
            return camino + [estado], time.time() - inicio

        if estado in visitados:
            continue

        visitados.add(estado)

        for vecino in obtener_vecinos(estado):
            cola.append((vecino, camino + [estado]))

    return None, None

def dfs(inicial, objetivo, limite=50):
    inicio = time.time()
    pila = [(inicial, [], 0)]
    visitados = set()

    while pila:
        estado, camino, profundidad = pila.pop()

        if estado == objetivo:
            return camino + [estado], time.time() - inicio

        if estado in visitados or profundidad >= limite:
            continue

        visitados.add(estado)

        for vecino in obtener_vecinos(estado):
            pila.append((vecino, camino + [estado], profundidad + 1))

    return None, None

def a_star(inicial, objetivo, heuristica):
    inicio = time.time()
    heap = []
    heapq.heappush(heap, (0, inicial, []))
    visitados = set()

    while heap:
        costo, estado, camino = heapq.heappop(heap)

        if estado == objetivo:
            return camino + [estado], time.time() - inicio

        if estado in visitados:
            continue

        visitados.add(estado)

        for vecino in obtener_vecinos(estado):
            g = len(camino) + 1
            h = heuristica(vecino, objetivo)
            heapq.heappush(heap, (g + h, vecino, camino + [estado]))

    return None, None


def greedy(inicial, objetivo):
    inicio = time.time()
    heap = []
    heapq.heappush(heap, (manhattan(inicial, objetivo), inicial, []))
    visitados = set()

    while heap:
        _, estado, camino = heapq.heappop(heap)

        if estado == objetivo:
            return camino + [estado], time.time() - inicio

        if estado in visitados:
            continue

        visitados.add(estado)

        for vecino in obtener_vecinos(estado):
            h = manhattan(vecino, objetivo)
            heapq.heappush(heap, (h, vecino, camino + [estado]))

    return None, None
