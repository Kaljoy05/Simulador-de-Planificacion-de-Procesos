import tkinter as tk
from tkinter import ttk
import random
from proceso import Proceso
from simulador import MotorSimulador

class SimuladorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Planificación de Procesos")
        self.root.geometry("900x650")
        
        self.procesos = []
        self.motor = None
        self.crear_interfaz()

    def crear_interfaz(self):
        frame_controles = tk.Frame(self.root, padx=10, pady=10)
        frame_controles.pack(fill=tk.X)

        tk.Label(frame_controles, text="Procesos:").pack(side=tk.LEFT, padx=5)
        self.entry_cantidad = tk.Entry(frame_controles, width=5)
        self.entry_cantidad.insert(0, "5")
        self.entry_cantidad.pack(side=tk.LEFT, padx=5)

        tk.Button(frame_controles, text="Generar", command=self.generar_procesos).pack(side=tk.LEFT, padx=5)
        
        tk.Label(frame_controles, text="Algoritmo:").pack(side=tk.LEFT, padx=5)
        self.combo_algo = ttk.Combobox(frame_controles, values=["FCFS", "SJF", "Round Robin", "SRTF", "Prioridad", "Aleatorio"], width=12)
        self.combo_algo.current(0)
        self.combo_algo.pack(side=tk.LEFT, padx=5)

        self.btn_iniciar = tk.Button(frame_controles, text="Iniciar Simulación", state=tk.DISABLED, bg="lightgreen", command=self.iniciar_simulacion)
        self.btn_iniciar.pack(side=tk.RIGHT, padx=10)

        frame_vista = tk.Frame(self.root, padx=10, pady=10)
        frame_vista.pack(fill=tk.BOTH, expand=True)
        tk.Label(frame_vista, text="Consola de Eventos y Estadísticas:").pack(anchor=tk.W)
        
        self.text_log = tk.Text(frame_vista, state=tk.DISABLED, bg="#1e1e1e", fg="#00ff00", font=("Consolas", 10))
        self.text_log.pack(fill=tk.BOTH, expand=True)

    def generar_procesos(self):
        cantidad = int(self.entry_cantidad.get()) if self.entry_cantidad.get().isdigit() else 5
        self.procesos.clear()
        
        self.log_mensaje(f"\n--- Generando {cantidad} procesos ---")
        for i in range(1, cantidad + 1):
            t_llegada = random.randint(0, 10)
            t_rafaga = random.randint(2, 8)
            t_es = random.randint(0, 3)
            prioridad = random.randint(1, 5)
            
            p = Proceso(i, t_llegada, t_rafaga, t_es, prioridad)
            self.procesos.append(p)
            self.log_mensaje(str(p))
            
        self.log_mensaje("Listo. Selecciona algoritmo y presiona 'Iniciar Simulación'.")
        self.btn_iniciar.config(state=tk.NORMAL)

    def log_mensaje(self, mensaje):
        self.text_log.config(state=tk.NORMAL)
        self.text_log.insert(tk.END, mensaje + "\n")
        self.text_log.see(tk.END)
        self.text_log.config(state=tk.DISABLED)

    def iniciar_simulacion(self):
        self.btn_iniciar.config(state=tk.DISABLED)
        self.combo_algo.config(state=tk.DISABLED)
        
        algoritmo = self.combo_algo.get()
        self.log_mensaje(f"\n==========================================")
        self.log_mensaje(f"INICIANDO SIMULADOR | ALGORITMO: {algoritmo}")
        self.log_mensaje(f"==========================================")
        
        for p in self.procesos:
            p.tiempo_restante = p.tiempo_rafaga
            p.tiempo_es_restante = p.tiempo_es_total
            p.estado = 'Nuevo'
            p.t_espera = p.t_bloqueo = p.t_retorno = p.t_finalizacion = 0
            
        self.motor = MotorSimulador(self.procesos, algoritmo, quantum=3, log_callback=self.log_mensaje)
        self.procesar_ciclo()

    def procesar_ciclo(self):
        terminado = self.motor.simular_tick()
        
        if terminado:
            self.log_mensaje(self.motor.obtener_estadisticas())
            self.btn_iniciar.config(state=tk.NORMAL)
            self.combo_algo.config(state=tk.NORMAL)
        else:
            self.root.after(1000, self.procesar_ciclo)

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorGUI(root)
    root.mainloop()