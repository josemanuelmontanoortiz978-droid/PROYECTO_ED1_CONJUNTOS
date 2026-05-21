import tkinter as tk
from tkinter import ttk

class View:
    def __init__(self, master):
        self.master = master
        self.master.title("Simulador de Conjuntos y Relaciones")
        
        # Establecemos un tamaño de ventana grande y centrado
        self.master.geometry("700x850")
        self.master.configure(bg="#f5f5f5")

        # Contenedor principal con scroll o margen
        self.main = tk.Frame(master, bg="#f5f5f5", padx=20, pady=20)
        self.main.pack(expand=True, fill="both")

        # --- SECCIÓN 1: ENTRADA DE DATOS ---
        entry_frame = tk.LabelFrame(self.main, text=" Datos de Entrada ", bg="white", padx=15, pady=15)
        entry_frame.pack(fill="x", pady=10)

        tk.Label(entry_frame, text="Conjunto A (ej: 1, 2, 3):", bg="white").grid(row=0, column=0, sticky="w")
        self.ent_a = ttk.Entry(entry_frame, width=50)
        self.ent_a.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(entry_frame, text="Conjunto B (ej: 2, 3, 4):", bg="white").grid(row=1, column=0, sticky="w")
        self.ent_b = ttk.Entry(entry_frame, width=50)
        self.ent_b.grid(row=1, column=1, padx=10, pady=5)

        # --- SECCIÓN 2: BOTONES DE OPERACIONES ---
        self.btn_frame = tk.Frame(self.main, bg="#f5f5f5")
        self.btn_frame.pack(fill="x", pady=10)

        # Estilo de botones de conjuntos
        self.btn_union = tk.Button(self.btn_frame, text="Unión", width=12, bg="#007bff", fg="white", font=("Arial", 9, "bold"))
        self.btn_union.pack(side="left", padx=5)

        self.btn_inter = tk.Button(self.btn_frame, text="Intersección", width=12, bg="#007bff", fg="white", font=("Arial", 9, "bold"))
        self.btn_inter.pack(side="left", padx=5)

        self.btn_diff = tk.Button(self.btn_frame, text="Diferencia (A-B)", width=15, bg="#007bff", fg="white", font=("Arial", 9, "bold"))
        self.btn_diff.pack(side="left", padx=5)

        # Botón para graficar (Verde para resaltar)
        self.btn_graficar = tk.Button(self.btn_frame, text="Ver Gráfico", width=12, bg="#28a745", fg="white", font=("Arial", 9, "bold"))
        self.btn_graficar.pack(side="left", padx=5)

        # Etiqueta para mostrar el resultado de conjuntos
        self.res_sets = tk.Label(self.main, text="Resultado: ", font=("Arial", 11, "bold"), bg="#f5f5f5", fg="#333")
        self.res_sets.pack(pady=10)

        # --- SECCIÓN 3: RELACIONES ---
        rel_frame = tk.LabelFrame(self.main, text=" Análisis de Relaciones ", bg="white", padx=15, pady=15)
        rel_frame.pack(fill="x", pady=10)

        tk.Label(rel_frame, text="Relación R (pares x,y ; z,w):", bg="white").pack(anchor="w")
        self.ent_rel = ttk.Entry(rel_frame)
        self.ent_rel.pack(fill="x", pady=5)

        self.btn_rel = tk.Button(rel_frame, text="Analizar Propiedades", bg="#4a4a4a", fg="white", font=("Arial", 9, "bold"))
        self.btn_rel.pack(fill="x", pady=5)

        self.res_rel = tk.Label(rel_frame, text="Propiedades: -", bg="white", justify="left", font=("Consolas", 10))
        self.res_rel.pack(pady=10)

        # --- SECCIÓN 4: ÁREA DE GRÁFICO (CANVAS) ---
        canvas_label = tk.Label(self.main, text="Diagrama de Venn (Vista Previa)", bg="#f5f5f5", font=("Arial", 10, "italic"))
        canvas_label.pack(pady=(10, 0))
        
        # El Canvas donde se dibujarán los círculos
        self.canvas = tk.Canvas(self.main, width=500, height=300, bg="white", highlightthickness=1, highlightbackground="#ccc")
        self.canvas.pack(pady=10)

    # --- MÉTODOS DE ACTUALIZACIÓN ---

    def update_sets(self, texto):
        """Actualiza la etiqueta de resultado de operaciones"""
        self.res_sets.config(text=f"Resultado: {texto}")

    def update_rel(self, texto):
        """Actualiza la etiqueta de resultado de relaciones"""
        self.res_rel.config(text=texto)

    def dibujar_venn(self, datos_zonas):
        """Dibuja los círculos y coloca los elementos en el Canvas"""
        self.canvas.delete("all") # Limpia el dibujo previo
        
        # Coordenadas y colores para los círculos
        # Círculo A
        self.canvas.create_oval(80, 60, 320, 260, outline="#007bff", width=3)
        self.canvas.create_text(110, 50, text="CONJUNTO A", fill="#007bff", font=("Arial", 10, "bold"))
        
        # Círculo B
        self.canvas.create_oval(180, 60, 420, 260, outline="#dc3545", width=3)
        self.canvas.create_text(390, 50, text="CONJUNTO B", fill="#dc3545", font=("Arial", 10, "bold"))

        # Formatear el texto de los elementos (limitamos a 6 elementos para no saturar)
        txt_a = "\n".join(datos_zonas["solo_a"][:6])
        txt_inter = "\n".join(datos_zonas["interseccion"][:6])
        txt_b = "\n".join(datos_zonas["solo_b"][:6])

        # Ubicar los elementos en las zonas correspondientes
        # Zona Solo A (izquierda)
        self.canvas.create_text(150, 160, text=txt_a, fill="black", font=("Arial", 9), justify="center")
        
        # Zona Intersección (centro)
        self.canvas.create_text(250, 160, text=txt_inter, fill="#6f42c1", font=("Arial", 9, "bold"), justify="center")
        
        # Zona Solo B (derecha)
        self.canvas.create_text(350, 160, text=txt_b, fill="black", font=("Arial", 9), justify="center")

        # Mensaje si hay más de 6 elementos
        if len(datos_zonas["solo_a"]) > 6 or len(datos_zonas["interseccion"]) > 6 or len(datos_zonas["solo_b"]) > 6:
            self.canvas.create_text(250, 280, text="* Se muestran solo los primeros 6 elementos por zona", fill="gray", font=("Arial", 8))
    