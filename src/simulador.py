import random

class MotorSimulador:
    def __init__(self, procesos, algoritmo, quantum=3, log_callback=None):
        self.procesos = procesos
        self.procesos_pendientes = procesos.copy()
        self.algoritmo = algoritmo
        self.quantum = quantum
        self.log_callback = log_callback  
        self.cola_listos = []
        self.cola_bloqueados = []
        self.proceso_cpu = None
        self.procesos_terminados = []
        self.tiempo_actual = 0
        self.tick_quantum = 0
        self.tiempo_cpu_ocupada = 0

    def log(self, mensaje):
        if self.log_callback:
            self.log_callback(mensaje)

    def simular_tick(self):
        para_desbloquear = []
        for p in self.cola_bloqueados:
            p.tiempo_es_restante -= 1
            p.t_bloqueo += 1
            if p.tiempo_es_restante <= 0:
                para_desbloquear.append(p)
                
        for p in para_desbloquear:
            p.estado = 'Listo'
            self.cola_listos.append(p)
            self.cola_bloqueados.remove(p)
            self.log(f"** [Tick {self.tiempo_actual:02d}] P{p.pid} terminó E/S y vuelve a Listos.")

        llegaron_ahora = [p for p in self.procesos_pendientes if p.tiempo_llegada == self.tiempo_actual]
        for p in llegaron_ahora:
            p.estado = 'Listo'
            self.cola_listos.append(p)
            self.procesos_pendientes.remove(p)
            self.log(f"-> [Tick {self.tiempo_actual:02d}] Llegó P{p.pid} a Listos.")

        for p in self.cola_listos:
            p.t_espera += 1

        if self.proceso_cpu is not None:
            self.proceso_cpu.tiempo_restante -= 1
            self.tiempo_cpu_ocupada += 1
            if self.algoritmo == "Round Robin":
                self.tick_quantum += 1

            if self.proceso_cpu.tiempo_restante <= 0:
                if self.proceso_cpu.tiempo_es_restante > 0:
                    self.proceso_cpu.estado = 'Bloqueado'
                    self.cola_bloqueados.append(self.proceso_cpu)
                    self.log(f"<- [Tick {self.tiempo_actual:02d}] P{self.proceso_cpu.pid} va a BLOQUEADOS (E/S).")
                else:
                    self.proceso_cpu.estado = 'Terminado'
                    self.proceso_cpu.t_finalizacion = self.tiempo_actual
                    self.proceso_cpu.t_retorno = self.proceso_cpu.t_finalizacion - self.proceso_cpu.tiempo_llegada
                    self.procesos_terminados.append(self.proceso_cpu)
                    self.log(f"<- [Tick {self.tiempo_actual:02d}] P{self.proceso_cpu.pid} TERMINÓ.")
                self.proceso_cpu = None
                self.tick_quantum = 0
 
            elif self.algoritmo == "Round Robin" and self.tick_quantum >= self.quantum:
                self.log(f"!! [Tick {self.tiempo_actual:02d}] P{self.proceso_cpu.pid} EXPULSADO (Quantum).")
                self.proceso_cpu.estado = 'Listo'
                self.cola_listos.append(self.proceso_cpu)
                self.proceso_cpu = None
                self.tick_quantum = 0
            
            elif self.algoritmo == "SRTF" and len(self.cola_listos) > 0:
                mas_corto = min(self.cola_listos, key=lambda x: x.tiempo_restante)
                if mas_corto.tiempo_restante < self.proceso_cpu.tiempo_restante:
                    self.log(f"!! [Tick {self.tiempo_actual:02d}] P{self.proceso_cpu.pid} EXPULSADO por P{mas_corto.pid} (SRTF).")
                    self.proceso_cpu.estado = 'Listo'
                    self.cola_listos.append(self.proceso_cpu)
                    self.proceso_cpu = None

        if self.proceso_cpu is None and len(self.cola_listos) > 0:
            if self.algoritmo == "SJF":
                self.cola_listos.sort(key=lambda x: x.tiempo_rafaga)
            elif self.algoritmo == "SRTF":
                self.cola_listos.sort(key=lambda x: x.tiempo_restante)
            elif self.algoritmo == "Prioridad":
                self.cola_listos.sort(key=lambda x: x.prioridad)
            elif self.algoritmo == "Aleatorio":
                random.shuffle(self.cola_listos)
            
            self.proceso_cpu = self.cola_listos.pop(0)
            self.proceso_cpu.estado = 'Ejecución'

        terminado = len(self.procesos_terminados) == len(self.procesos)
        
        cpu_str = f"P{self.proceso_cpu.pid} (R:{self.proceso_cpu.tiempo_restante})" if self.proceso_cpu else "Vacía"
        listos_str = f"[{', '.join([f'P{p.pid}' for p in self.cola_listos])}]"
        bloq_str = f"[{', '.join([f'P{p.pid}' for p in self.cola_bloqueados])}]"
        estado_str = f"[Tick {self.tiempo_actual:02d}] CPU: {cpu_str} | Listos: {listos_str} | Bloqueados: {bloq_str}"
        self.log(estado_str)

        self.tiempo_actual += 1
        return terminado

    def obtener_estadisticas(self):
        total_procesos = len(self.procesos)
        if total_procesos == 0: return ""
        
        uso_cpu = (self.tiempo_cpu_ocupada / self.tiempo_actual) * 100 if self.tiempo_actual > 0 else 0
        t_espera_prom = sum(p.t_espera for p in self.procesos) / total_procesos
        t_bloqueo_prom = sum(p.t_bloqueo for p in self.procesos) / total_procesos
        t_retorno_prom = sum(p.t_retorno for p in self.procesos) / total_procesos
        
        stats = f"\n=== ESTADÍSTICAS FINALES ({self.algoritmo}) ===\n"
        stats += f"Tiempo Total (Ticks): {self.tiempo_actual}\n"
        stats += f"Uso de CPU: {uso_cpu:.2f}%\n"
        stats += f"Procesos Completados: {total_procesos}\n"
        stats += f"Tiempo Promedio Espera: {t_espera_prom:.2f}\n"
        stats += f"Tiempo Promedio Bloqueo: {t_bloqueo_prom:.2f}\n"
        stats += f"Tiempo Promedio Retorno: {t_retorno_prom:.2f}\n"
        return stats