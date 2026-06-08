# Simulador de Planificación de Procesos

Este proyecto es una herramienta de software interactiva que simula y visualiza en tiempo real el comportamiento de diversos algoritmos de planificación de procesos comúnmente utilizados por los sistemas operativos modernos. 

Desarrollado bajo una arquitectura modular, el simulador permite analizar el rendimiento, la gestión de colas de estados y el impacto de las operaciones de Entrada/Salida (E/S) en la CPU.

## 🛠️ Arquitectura del Proyecto

El código está estructurado siguiendo el patrón de diseño **Modelo-Vista-Controlador (MVC)** para garantizar una separación limpia de responsabilidades y un código altamente mantenible:

* **`src/proceso.py` (Modelo):** Define la estructura de datos del Bloque de Control de Proceso (PCB), almacenando parámetros estáticos (tiempos de ráfaga, llegada, prioridad) y métricas dinámicas de rendimiento.
* **`src/simulador.py` (Controlador):** Representa el "motor" o núcleo lógico del procesador. Gestiona el avance del reloj del sistema (*ticks*), la transición de estados de las colas y ejecuta las políticas de planificación.
* **`src/interfaz.py` (Vista/Principal):** Construido con la librería gráfica Tkinter, maneja la interacción con el usuario, el generador aleatorio de procesos y renderiza la consola visual en tiempo real.

## 📊 Algoritmos de Planificación Implementados

El simulador soporta políticas de planificación tanto **no expulsivas (non-preemptive)** como **expulsivas (preemptive)**:

### No Expulsivos
1.  **FCFS (First-Come, First-Served):** Atiende a los procesos estrictamente en el orden de su tiempo de llegada.
2.  **SJF (Shortest Job First):** Selecciona el proceso con la ráfaga de CPU total más corta disponible en la cola de listos.
3.  **Planificación Basada en Prioridades:** Asigna la CPU al proceso con el nivel de prioridad más alto (donde los valores menores representan mayor criticidad).
4.  **Selección Aleatoria:** Introduce un comportamiento estocástico seleccionando al azar el siguiente proceso a ejecutar, ideal para establecer líneas base de comparación.

### Expulsivos
5.  **Round Robin (Turno Rotativo):** Asigna un intervalo de tiempo fijo (*Quantum = 3 ticks*) a cada proceso. Al agotarse el tiempo, el proceso es expulsado al final de la cola de listos.
6.  **SRTF (Shortest Remaining Time First):** Evalúa dinámicamente en cada unidad de tiempo si un proceso recién llegado tiene un tiempo restante menor que el que está en ejecución, provocando una expulsión inmediata si corresponde.

## 🚀 Características Principales

* **Visualización en Tiempo Real:** Consola interactiva que muestra paso a paso (*tick* por *tick*) la ocupación de la CPU, la cola de listos y la cola de bloqueados por operaciones de E/S.
* **Generador Aleatorio Integrado:** Permite parametrizar dinámicamente la cantidad de procesos a simular, asignando de forma aleatoria tiempos de arribo, ráfagas de CPU, tiempos de bloqueo y prioridades.
* **Métricas de Rendimiento Avanzadas:** Al finalizar cada simulación, el sistema calcula de forma exacta:
    * Tiempo total de simulación (Ticks).
    * Porcentaje de uso efectivo del procesador.
    * Tiempo promedio de espera en la cola de listos.
    * Tiempo promedio de bloqueo en operaciones de E/S.
    * Tiempo promedio de retorno (*Turnaround time*).

## 💻 Requisitos e Instalación

El simulador se ejecuta de forma nativa en entornos Windows, Linux o macOS y no requiere la instalación de librerías de terceros pesadas.

### Prerrequisitos
* Python 3.x instalado.
* *Nota para usuarios de Linux:* Asegurarse de tener instalado el soporte de Tkinter (`sudo apt install python3-tk`).

### Ejecución
1. Clona este repositorio o descarga los archivos fuentes.
2. Abre una terminal en la carpeta raíz del proyecto.
3. Ejecuta el archivo principal de la interfaz:

```bash
python src/interfaz.py