class DataModel:
    def __init__(self):
        self.datos = []

    def operar_conjuntos(self, a, b, operacion):
        # Convertimos a números enteros para que la comparación sea matemática
        # Si no son números, los dejamos como texto
        try:
            set_a = {int(x) for x in a}
            set_b = {int(x) for x in b}
        except ValueError:
            set_a = set(a)
            set_b = set(b)
        
        # Ejecución de operaciones
        if operacion == "Unión": 
            resultado = set_a | set_b
        elif operacion == "Intersección": 
            resultado = set_a & set_b
        elif operacion == "Diferencia (A-B)": 
            resultado = set_a - set_b
        elif operacion == "Diferencia Simétrica": 
            resultado = set_a ^ set_b
        else:
            resultado = set()

        # Ordenamos el resultado para que sea fácil de leer: {1, 2, 3}
        lista_ordenada = sorted(list(resultado))
        return "{" + ", ".join(map(str, lista_ordenada)) + "}" if lista_ordenada else "{}"

    def analizar_relacion(self, universo, pares):
        try:
            u = {int(x) for x in universo}
            r = {(int(x), int(y)) for x, y in pares}
        except ValueError:
            u = set(universo)
            r = set(pares)
            
        refl = all((x, x) in r for x in u)
        sim = all((y, x) in r for (x, y) in r)
        # Transitividad: Si (a,b) y (b,c) están, entonces (a,c) debe estar
        trans = True
        for (a, b) in r:
            for (c, d) in r:
                if b == c:
                    if (a, d) not in r:
                        trans = False
                        break
        
        return f"Reflexiva: {'Sí' if refl else 'No'}\nSimétrica: {'Sí' if sim else 'No'}\nTransitiva: {'Sí' if trans else 'No'}"
    def obtener_zonas_venn(self, a, b):
        set_a = set(a)
        set_b = set(b)
        
        return {
            "solo_a": list(set_a - set_b),
            "interseccion": list(set_a & set_b),
            "solo_b": list(set_b - set_a)
        }