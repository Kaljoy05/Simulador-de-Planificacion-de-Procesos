class Proceso:
    def __init__(self, pid, t_llegada, t_rafaga, t_es, prioridad):
        self.pid = pid
        self.tiempo_llegada = t_llegada
        self.tiempo_rafaga = t_rafaga
        self.tiempo_es_total = t_es
        self.prioridad = prioridad
        self.tiempo_restante = t_rafaga
        self.tiempo_es_restante = t_es
        self.estado = 'Nuevo'
        self.t_espera = 0
        self.t_bloqueo = 0
        self.t_retorno = 0
        self.t_finalizacion = 0

    def __str__(self):
        return f"P{self.pid} | Llegada: {self.tiempo_llegada} | Ráfaga: {self.tiempo_rafaga} | E/S: {self.tiempo_es_total} | Prio: {self.prioridad}"