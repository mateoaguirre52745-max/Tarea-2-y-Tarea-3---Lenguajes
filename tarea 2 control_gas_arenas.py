"""Simulación de lógica de control de presión en red de gas natural.

Escenario 2 - Transductor XMLP010BC71F.
Autor: Juan Manuel Arenas Jaramillo.
"""


def ejecutar_control_presion(presion_inicial=1.0, total_lecturas=10):
    """Ejecuta el ciclo de monitoreo y control de presión de gas."""
    presion = presion_inicial

    for lectura in range(total_lecturas):
        print(f"Muestra #{lectura + 1} | Presión: {presion:.2f} Bar")

        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break
        elif presion < 2.0:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif 2.0 <= presion <= 4.5:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= 0.8


if __name__ == "__main__":
    ejecutar_control_presion()
