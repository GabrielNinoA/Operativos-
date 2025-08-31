Simulador de Procesos (Python + Tkinter)

Descripción

Este proyecto es un simulador simple de procesos que implementa los estados de la imagen provista: Listo, En ejecución y Bloqueado.
Permite ingresar procesos con el formato: P1-5-Y donde:
- P1 es el nombre del proceso
- 5 es el tiempo de ejecucion (burst time)
- Y/N indica si el proceso puede pasar por Bloqueado (Y) o no (N)

Características

- Interfaz gráfica en Tkinter, diseñada para ejecutarse en pantalla completa.
- Agregar procesos mediante entrada de texto.
- Ajustar el quantum (tiempo de procesamiento) antes de ejecutar.
- Ejecutar en modo paso (step) o modo automático.
- Simulación de despacho, expiración de tiempo, bloqueo y despertar según lo solicitado.
- Genera 8 reportes en formato CSV: logs por estado (3), logs por transición (4) y un resumen.

Uso

1. Ejecutar la app:

```powershell
python .\main.py
```

2. En la UI:
- Ingrese procesos en el campo "Agregar proceso" con el formato "P1-5-Y".
- Configure el "Quantum" (tiempo de procesamiento) y haga clic en "Aplicar Quantum".
- Use "Paso (Step)" para avanzar un paso o "Auto: ON" para ejecución automática.
- Use "Exportar 8 reportes" para guardar los CSVs en una carpeta seleccionada.
- Presione ESC para salir de la vista de pantalla completa y cerrar la app.

Notas y supuestos

- Supuse que si el tiempo restante del proceso es mayor que el quantum, la ejecución "expira": el proceso consume el quantum y se reencola al fondo; si el proceso tiene marcador "Y" de posibilidad de bloqueo, se registra la transición Bloquear y luego se reencola inmediatamente (por simplicidad), tal como solicitó.
- Los reportes se exportan como CSV en la carpeta elegida.

Requisitos

- Python 3.8+ (Tkinter incluida por defecto en la mayoría de instalaciones)

Siguientes pasos

- Mejorar los estilos y temas visuales (colores, animaciones).
- Agregar tests unitarios para la lógica del simulador.
- Persistencia de sesiones o carga/guardado de procesos.

