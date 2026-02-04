# main.py

import random
import tkinter as tk
from algoritmos import bfs, dfs, a_star, greedy
from heuristicas import chebyshev, euclidiana, manhattan

estado_inicial = (1, 2, 3,
                  4, 5, 0,
                  6, 7, 8)

estado_objetivo = (1, 2, 3,
                   4, 5, 6,
                   7, 8, 0)

# -------- COLORES --------
BG_COLOR = "#1e1e2e"
BOARD_COLOR = "#313244"
BTN_COLOR = "#45475a"
BTN_HOVER = "#585b70"
TEXT_COLOR = "#f5e0dc"
ACCENT = "#89b4fa"

class PuzzleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("8-Puzzle • Inteligencia Artificial")
        self.root.configure(bg=BG_COLOR)
        self.animando = False

        self.estado = estado_inicial
        self.botones = []

        # -------- TITULO --------
        titulo = tk.Label(
            root,
            text="8-Puzzle - Inteligencia Artificial",
            font=("Segoe UI", 18, "bold"),
            fg=ACCENT,
            bg=BG_COLOR
        )
        titulo.pack(pady=10)

        # -------- CONTENEDOR PRINCIPAL --------
        contenedor = tk.Frame(root, bg=BG_COLOR)
        contenedor.pack()

        # -------- TABLERO --------
        frame_tablero = tk.Frame(
            contenedor,
            bg=BOARD_COLOR,
            padx=10,
            pady=10
        )
        frame_tablero.grid(row=0, column=0, padx=20)

        for i in range(9):
            boton = tk.Button(
                frame_tablero,
                text="",
                width=4,
                height=2,
                font=("Segoe UI", 20, "bold"),
                bg=BTN_COLOR,
                fg=TEXT_COLOR,
                activebackground=BTN_HOVER,
                relief="flat",
                command=lambda i=i: self.mover(i)
            )
            boton.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.botones.append(boton)

        # -------- PANEL DE CONTROL --------
        frame_control = tk.Frame(contenedor, bg=BG_COLOR)
        frame_control.grid(row=0, column=1)

        def crear_boton(texto, comando, color):
            return tk.Button(
                frame_control,
                text=texto,
                width=15,
                font=("Segoe UI", 11, "bold"),
                bg=color,
                fg=TEXT_COLOR,
                activebackground=BTN_HOVER,
                relief="flat",
                command=comando
            )

        crear_boton("BFS",lambda: [self.mostrar_descripcion_panel(self.desc_bfs),setattr(self, "algoritmo_seleccionado", "BFS")],"#89b4fa").pack(pady=5)
        crear_boton("DFS", lambda: [self.mostrar_descripcion_panel(self.desc_dfs),setattr(self, "algoritmo_seleccionado", "DFS")], "#0ed8e6").pack(pady=5)
        crear_boton("A*", lambda: [self.mostrar_descripcion_panel(self.desc_astar),setattr(self, "algoritmo_seleccionado", "A*"),self.submenu_a_star()], "#a6e3a1").pack(pady=5)
        crear_boton("Greedy", lambda: [self.mostrar_descripcion_panel(self.desc_greedy),setattr(self, "algoritmo_seleccionado", "Greedy")], "#fab387").pack(pady=5)
        
        crear_boton("Reset", self.reset, "#f38ba8").pack(pady=20)
        crear_boton("Aleatorio", self.tablero_aleatorio, "#5607e9").pack(pady=5)
        crear_boton("Comparación", self.comparacion_general, "#08a62b").pack(pady=5)


        # -------- INFO --------
        self.info = tk.Label(
            root,
            text="Mueve las fichas o selecciona un algoritmo",
            font=("Segoe UI", 11),
            fg=TEXT_COLOR,
            bg=BG_COLOR
        )
        self.info.pack(pady=10)

        self.btn_resolver = tk.Button(
            root,
            text="Resolver",
            width=18,
            font=("Segoe UI", 12, "bold"),
            bg="#fa1f0b",
            fg=TEXT_COLOR,
            activebackground=BTN_HOVER,
            relief="flat",
            command=self.resolver_seleccionado
        )
        self.btn_resolver.pack(pady=(0, 15))


        self.actualizar_tablero()

        self.algoritmo_seleccionado = None


    # -------- FUNCIONES --------

    def actualizar_tablero(self):
        for i in range(9):
            valor = self.estado[i]
            self.botones[i]["text"] = "" if valor == 0 else str(valor)

    def mover(self, i):
        if self.animando:
            return

        cero = self.estado.index(0)
        movimientos = [cero - 3, cero + 3]
        if cero % 3 != 0:
            movimientos.append(cero - 1)
        if cero % 3 != 2:
            movimientos.append(cero + 1)

        if i in movimientos:
            estado = list(self.estado)
            estado[cero], estado[i] = estado[i], estado[cero]
            self.estado = tuple(estado)
            self.actualizar_tablero()

    def mostrar_descripcion_panel(self, texto):
        self.info.config(text=texto)

    def resolver_seleccionado(self):
        if self.algoritmo_seleccionado == "BFS":
            self.ejecutar_bfs()
        elif self.algoritmo_seleccionado == "DFS":
            self.ejecutar_dfs()
        elif self.algoritmo_seleccionado == "Greedy":
            self.ejecutar_greedy()
        else:
            self.info.config(text="Seleccione primero un algoritmo")



    # -------- ALGORITMOS --------

    def ejecutar_bfs(self):
        self.ejecutar_algoritmo(bfs, "BFS")

    def ejecutar_dfs(self):
        self.ejecutar_algoritmo(dfs, "DFS")

    def ejecutar_a_star(self, heuristica=None, nombre=None, descripcion=None):
        self.ejecutar_algoritmo(lambda estado, objetivo: a_star(estado, objetivo, heuristica), nombre if nombre else "A*")

    def ejecutar_greedy(self):
        self.ejecutar_algoritmo(greedy, "Greedy")

    def ejecutar_algoritmo(self, algoritmo, nombre):
        if self.animando:
            return

        self.animando = True
        self.info.config(text=f"Resolviendo con {nombre}...")

        solucion, tiempo = algoritmo(self.estado, estado_objetivo)

        if solucion is None:
            self.info.config(text=f"{nombre}: No se encontró solución")
            self.animando = False
            return

        self.movimientos = len(solucion) - 1
        self.tiempo = tiempo
        self.animar_solucion(solucion, nombre)

    def animar_solucion(self, solucion, nombre, i=0):
        if i >= len(solucion):
            self.info.config(
                text=f"{nombre} | Movimientos: {self.movimientos} | Tiempo: {self.tiempo:.4f}s"
            )
            self.animando = False
            return

        self.estado = solucion[i]
        self.actualizar_tablero()
        self.root.after(400, self.animar_solucion, solucion, nombre, i + 1)

    def reset(self):
        self.animando = False
        self.estado = estado_inicial
        self.info.config(text="Tablero reiniciado")
        self.actualizar_tablero()
    
    def comparacion_general(self):
        resultados = ""

        for nombre, algoritmo in [
            ("BFS", bfs),
            ("DFS", dfs),
            ("A*", lambda e, o: a_star(e, o, manhattan)),
            ("Greedy", greedy)
        ]:
            solucion, tiempo = algoritmo(self.estado, estado_objetivo)

            if solucion:
                movimientos = len(solucion) - 1
                resultados += f"{nombre} → Movimientos: {movimientos} | Tiempo: {tiempo:.4f}s\n"
            else:
                resultados += f"{nombre} → No encontró solución\n"

        ventana = tk.Toplevel(self.root)
        ventana.title("Comparación de Algoritmos")
        ventana.geometry("500x300")

        texto = tk.Text(ventana, wrap="word", font=("Segoe UI", 11))
        texto.insert("1.0", resultados)
        texto.config(state="disabled")
        texto.pack(expand=True, fill="both", padx=10, pady=10)
    
    def submenu_a_star(self):
        menu = tk.Toplevel(self.root)
        menu.title("Seleccionar heurística A*")
        menu.geometry("350x300")

        tk.Label(menu, text="Seleccione la heurística:", font=("Segoe UI", 12, "bold")).pack(pady=10)

        def boton(texto, heuristica, descripcion):
            tk.Button(menu, text=texto, width=25,
                      command=lambda: [menu.destroy(), self.ejecutar_a_star(heuristica, texto, descripcion)]
                      ).pack(pady=5)

        boton("Distancia Manhattan", manhattan,
               "Suma de distancias horizontales y verticales.")
        boton("Distancia Euclidiana", euclidiana,
               "Distancia en línea recta.")
        boton("Distancia Chebyshev", chebyshev,
               "Máximo desplazamiento horizontal o vertical.")
        
    def ejecutar_a_star(self, heuristica, nombre, descripcion):
        self.mostrar_descripcion_panel(f"A* ({nombre}) — {descripcion}")
        solucion, tiempo = a_star(self.estado, estado_objetivo, heuristica)
        self.movimientos = len(solucion) - 1
        self.tiempo = tiempo
        self.animar_solucion(solucion, f"A* ({nombre})")

    
        # -------- TABLERO ALEATORIO --------

    def tablero_aleatorio(self, pasos=50):
        if self.animando:
            return

        estado = estado_objetivo

        for _ in range(pasos):
            vecinos = self.obtener_vecinos_local(estado)
            estado = random.choice(vecinos)

        self.estado = estado
        self.info.config(text="Tablero aleatorio generado (resoluble)")
        self.actualizar_tablero()

    def obtener_vecinos_local(self, estado):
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
    
    # -------- DESCRIPCIONES ALGORITMOS --------
    
    desc_bfs = (
    "BFS — Búsqueda en Anchura | "
    "Explora por niveles | "
    "f(n)=g(n) | "
    "Garantiza solución óptima, alto uso de memoria"
    )

    desc_dfs = (
        "DFS — Búsqueda en Profundidad | "
        "Explora un camino a máxima profundidad | "
        "No garantiza solución óptima"
    )

    desc_greedy = (
        "Greedy — Búsqueda Voraz | "
        "Selecciona el nodo con menor heurística | "
        "f(n)=h(n) | "
        "Rápido pero no óptimo"
    )

    desc_astar = (
        "A* — Búsqueda Informada | "
        "Combina costo real y heurística | "
        "f(n)=g(n)+h(n) | "
        "Óptimo con heurísticas admisibles"
    )



# -------- EJECUCIÓN --------
if __name__ == "__main__":
    root = tk.Tk()
    app = PuzzleGUI(root)
    root.mainloop()
