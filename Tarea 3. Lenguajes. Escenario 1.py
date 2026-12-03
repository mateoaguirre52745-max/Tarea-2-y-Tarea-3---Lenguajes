"""
UNAD - Lenguajes Interpretados
Tarea 3 - Escenario 1: Sensor de calidad de aire industrial
BME680 - I2C

Este es un mapa didáctico de registros; no realiza lecturas físicas por I2C.
"""

import sys

mapa_bme680 = {
    "0x60": {
        "register_name": "Configuración de filtro (modelo de la guía)",
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "register_name": "Control de gas (modelo de la guía)",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "register_name": "Datos de humedad (modelo de la guía)",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

MAX_CONSULTAS = 5


def normalizar_consulta(texto):
    """Normaliza direcciones y nombres de registros."""
    return texto.strip().lower()


def buscar_registro(consulta, mapa):
    """Busca por dirección hexadecimal y después por nombre."""
    consulta_normalizada = normalizar_consulta(consulta)

    registro = mapa.get(consulta_normalizada)
    if registro is not None:
        return consulta_normalizada, registro

    for direccion, datos in mapa.items():
        nombre = normalizar_consulta(datos.get("register_name", ""))
        if consulta_normalizada == nombre:
            return direccion, datos

    return None, None


def mostrar_registro(direccion, datos):
    """Imprime los campos conocidos del registro."""
    print(f"\nRegistro encontrado: {direccion}")
    print("-" * 42)
    for campo in ("register_name", "status", "calib_val", "limit"):
        valor = datos.get(campo, "Dato no disponible")
        print(f"{campo:16}: {valor}")
    print("-" * 42)


def procesar_consultas(consultas):
    """Procesa como máximo MAX_CONSULTAS consultas y permite probar en CI."""
    intentos = 0
    for consulta in consultas:
        if intentos >= MAX_CONSULTAS:
            break

        print(f"\nConsulta {intentos + 1}/{MAX_CONSULTAS}: {consulta}")

        if consulta.strip().lower() == "salir":
            print("Programa finalizado por el usuario.")
            break

        if not consulta.strip():
            print("Entrada vacía. Escriba una dirección o un nombre.")
            intentos += 1
            continue

        direccion, datos = buscar_registro(consulta, mapa_bme680)
        if datos is None:
            print("Consulta no encontrada. Direcciones válidas: 0x60, 0x61, 0x62.")
        else:
            mostrar_registro(direccion, datos)

        intentos += 1

    if intentos >= MAX_CONSULTAS:
        print(f"\nSe alcanzó el límite de {MAX_CONSULTAS} consultas.")
    print("Fin del programa.")


def main():
    print("=" * 54)
    print("CONSULTA DE MAPA SIMPLIFICADO BME680 - ESCENARIO 1")
    print("Modelo didáctico; no es lectura física por I2C.")
    print(f"Consultas máximas por ejecución: {MAX_CONSULTAS}")
    print("Ingrese una dirección (0x60, 0x61, 0x62) o el nombre de registro.")
    print("Escriba 'salir' para terminar.")
    print("=" * 54)

    if sys.stdin.isatty():
        # Ejecución interactiva normal desde una terminal.
        consultas = []
        for numero in range(MAX_CONSULTAS):
            try:
                consulta = input(f"\nConsulta {numero + 1}/{MAX_CONSULTAS}: ")
            except EOFError:
                break
            consultas.append(consulta)
            if consulta.strip().lower() == "salir":
                break
        procesar_consultas(consultas)
    else:
        # GitHub Actions no dispone de teclado interactivo: ejecuta casos de prueba.
        print("\nEjecución automática de prueba (GitHub Actions).")
        procesar_consultas(["0x60", "0x61", "0x62", "registro inexistente", "salir"])


if __name__ == "__main__":
    main()
