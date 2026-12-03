# UNAD - Lenguajes Interpretados
# Tarea 2 - Reto
# Escenario 1 - Control de Temperatura en Autoclave
# Estudiante: Mateo Aguirre Giraldo
# Sensor: MAX31855
# Versión objetivo de Python: 3.14.7

TEMPERATURA_MINIMA = 115
TEMPERATURA_MAXIMA = 121
TEMPERATURA_CRITICA = 130
MAX_LECTURAS = 20


def controlar_autoclave(temperatura_inicial):
    """Simula el control de temperatura del autoclave."""
    try:
        temperatura = float(temperatura_inicial)
    except (TypeError, ValueError):
        print("Error: la temperatura inicial debe ser un número.")
        return

    lectura = 0
    sistema_activo = True

    print()
    print("=" * 60)
    print("CONTROL DE TEMPERATURA DE AUTOCLAVE")
    print("Sensor: MAX31855")
    print(f"Temperatura inicial: {temperatura:.1f} °C")
    print("=" * 60)

    while sistema_activo and lectura < MAX_LECTURAS:
        lectura += 1

        if temperatura > TEMPERATURA_CRITICA:
            print(
                f"Lectura: {lectura} | Temperatura: {temperatura:.1f} °C "
                "| ALERTA CRÍTICA - PARADA DE EMERGENCIA"
            )
            sistema_activo = False

        elif temperatura < TEMPERATURA_MINIMA:
            print(
                f"Lectura: {lectura} | Temperatura: {temperatura:.1f} °C "
                "| Estado: CALENTANDO"
            )
            temperatura += 2

        elif temperatura <= TEMPERATURA_MAXIMA:
            print(
                f"Lectura: {lectura} | Temperatura: {temperatura:.1f} °C "
                "| Estado: ESTERILIZACIÓN ESTABLE"
            )
            temperatura += 1

        else:
            print(
                f"Lectura: {lectura} | Temperatura: {temperatura:.1f} °C "
                "| Estado: ENFRIAMIENTO"
            )
            temperatura -= 3

    print()
    print("=" * 60)
    print("FIN DE LA SIMULACIÓN")
    print(f"Temperatura final: {temperatura:.1f} °C")
    if lectura >= MAX_LECTURAS and sistema_activo:
        print(f"Se alcanzó el máximo de {MAX_LECTURAS} lecturas.")
    print("=" * 60)


def ejecutar_pruebas():
    print()
    print("#" * 60)
    print("PRUEBAS DE VALIDACIÓN DEL SISTEMA")
    print("#" * 60)

    print("\nPRUEBA 1: TEMPERATURA MENOR A 115 °C")
    controlar_autoclave(110)

    print("\nPRUEBA 2: TEMPERATURA ENTRE 115 °C Y 121 °C")
    controlar_autoclave(120)

    print("\nPRUEBA 3: TEMPERATURA MAYOR A 121 °C")
    controlar_autoclave(125)

    print("\nPRUEBA 4: TEMPERATURA MAYOR A 130 °C")
    controlar_autoclave(131)


def main():
    ejecutar_pruebas()


if __name__ == "__main__":
    main()
