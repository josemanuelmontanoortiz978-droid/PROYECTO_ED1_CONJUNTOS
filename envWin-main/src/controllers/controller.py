class Controller:
    def __init__(self, view, model):
        self.view = view
        self.model = model
        
        # 1. CONECTAR BOTONES DE CONJUNTOS
        # Usamos 'lambda' para pasar el nombre de la operación como argumento
        self.view.btn_union.config(command=lambda: self.gestionar_operacion("Unión"))
        self.view.btn_inter.config(command=lambda: self.gestionar_operacion("Intersección"))
        self.view.btn_diff.config(command=lambda: self.gestionar_operacion("Diferencia (A-B)"))
        
        # 2. CONECTAR BOTÓN DE GRÁFICO
        self.view.btn_graficar.config(command=self.gestionar_grafico)
        
        # 3. CONECTAR BOTÓN DE RELACIONES
        self.view.btn_rel.config(command=self.gestionar_relaciones)

    def _obtener_listas_limpias(self):
        """Función interna para leer A y B, quitando espacios y elementos vacíos"""
        raw_a = self.view.ent_a.get().split(",")
        raw_b = self.view.ent_b.get().split(",")
        
        # Limpiamos cada elemento y eliminamos los que queden vacíos
        lista_a = [x.strip() for x in raw_a if x.strip()]
        lista_b = [x.strip() for x in raw_b if x.strip()]
        
        return lista_a, lista_b

    def gestionar_operacion(self, tipo_op):
        """Maneja los clics en Unión, Intersección y Diferencia"""
        a, b = self._obtener_listas_limpias()
        
        if not a and not b:
            self.view.update_sets("Error: Ingresa datos en A o B")
            return
            
        # Pedimos el cálculo al modelo
        resultado = self.model.operar_conjuntos(a, b, tipo_op)
        
        # Actualizamos la etiqueta en la vista
        self.view.update_sets(f"{tipo_op}: {resultado}")

    def gestionar_grafico(self):
        """Maneja el botón 'Ver Gráfico' dibujando en el Canvas"""
        a, b = self._obtener_listas_limpias()
        
        # Obtenemos las zonas (Solo A, Intersección, Solo B) desde el modelo
        zonas = self.model.obtener_zonas_venn(a, b)
        
        # Le pedimos a la vista que use su Canvas para dibujar
        self.view.dibujar_venn(zonas)

    def gestionar_relaciones(self):
        """Maneja el análisis de propiedades de la relación R"""
        universo, _ = self._obtener_listas_limpias()
        raw_rel = self.view.ent_rel.get().split(";")
        
        pares = []
        for item in raw_rel:
            # Cada par debe ser 'x,y'
            partes = item.split(",")
            if len(partes) == 2:
                x = partes[0].strip()
                y = partes[1].strip()
                if x and y:
                    pares.append((x, y))
        
        if not universo or not pares:
            self.view.update_rel("Error: Se requiere Conjunto A (Universo) y Pares en R")
            return

        # Pedimos el análisis al modelo
        analisis = self.model.analizar_relacion(universo, pares)
        
        # Mostramos el resultado en la zona de relaciones
        self.view.update_rel(analisis)
    