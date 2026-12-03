# type: ignore
# UNAD - Lenguajes Interpretados
# Tarea 2 - Reto
# Escenario 1 - Control de Temperatura en Autoclave
# Estudiante: Mateo Aguirre Giraldo
# Sensor: MAX31855
# Version de Python: 3.14.7

# CONSTANTES DEL SISTEMA

TEMPERATURA_MINIMA = 115
TEMPERATURA_MAXIMA = 121
TEMPERATURA_CRITICA = 130
MAX_LECTURAS = 20

# FUNCION DE CONTROL

def controlar_autoclave(temperatura_inicial):

    temperatura = float(temperatura_inicial)
    lectura = 0
    sistema_activo = True

    print()
    print("=" * 60)
    print("CONTROL DE TEMPERATURA DE AUTOCLAVE")
    print("Sensor: MAX31855")
    print("Temperatura inicial:", temperatura, "C")
    print("=" * 60)

    while sistema_activo and lectura < MAX_LECTURAS:

        lectura = lectura + 1

        # CONDICION CRITICA

        if temperatura > TEMPERATURA_CRITICA:

            print(
                "Lectura:", lectura,
                "| Temperatura:", temperatura, "C",
                "| ALERTA CRITICA - PARADA DE EMERGENCIA"
            )

            sistema_activo = False

        # ZONA DE CALENTAMIENTO

        elif temperatura < TEMPERATURA_MINIMA:

            print(
                "Lectura:", lectura,
                "| Temperatura:", temperatura, "C",
                "| Estado: CALENTANDO"
            )

            temperatura = temperatura + 2

        # ZONA ESTABLE

        elif temperatura <= TEMPERATURA_MAXIMA:

            print(
                "Lectura:", lectura,
                "| Temperatura:", temperatura, "C",
                "| Estado: ESTERILIZACION ESTABLE"
            )

            temperatura = temperatura + 1

        # ZONA DE ENFRIAMIENTO

        else:

            print(
                "Lectura:", lectura,
                "| Temperatura:", temperatura, "C",
                "| Estado: ENFRIAMIENTO"
            )

            temperatura = temperatura - 3

    print()
    print("=" * 60)
    print("FIN DE LA SIMULACION")
    print("Temperatura final:", temperatura, "C")
    print("=" * 60)

# PRUEBAS DE VALIDACION

def ejecutar_pruebas():

    print()
    print("#" * 60)
    print("PRUEBAS DE VALIDACION DEL SISTEMA")
    print("#" * 60)

    print()
    print("PRUEBA 1: TEMPERATURA MENOR A 115 C")
    controlar_autoclave(110)

    print()
    print("PRUEBA 2: TEMPERATURA ENTRE 115 C Y 121 C")
    controlar_autoclave(120)

    print()
    print("PRUEBA 3: TEMPERATURA MAYOR A 121 C")
    controlar_autoclave(125)

    print()
    print("PRUEBA 4: TEMPERATURA MAYOR A 130 C")
    controlar_autoclave(131)

# PROGRAMA PRINCIPAL

def main():

    ejecutar_pruebas()

# INICIO DEL PROGRAMA

if __name__ == "__main__":
    main()
