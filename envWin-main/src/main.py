# filepath: /envWin-main (2)/envWin-main/src/main.py

import tkinter as tk # Importamos el motor gráfico
from views.view import View # CORRECCIÓN: Buscamos en la carpeta 'views' el archivo 'view'
from controllers.controller import Controller # CORRECCIÓN: Buscamos en 'controllers' el archivo 'controller'
from models.model import DataModel as Model # CORRECCIÓN: Buscamos en 'models' el archivo 'model'

def main(): # Función de arranque
    root = tk.Tk() # Creamos la base de la ventana
    root.title("Simulador de Conjuntos y Relaciones") # Título de la aplicación
    
    model = Model() # Instanciamos el cerebro (Modelo)
    view = View(root) # Instanciamos la interfaz (Vista)
    controller = Controller(view, model) # Conectamos ambos mediante el controlador
    
    root.mainloop() # Mantenemos la aplicación abierta

if __name__ == "__main__": # Verificación de ejecución directa
    main() # Llamamos a la función principal