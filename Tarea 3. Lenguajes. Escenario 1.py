"""
Tarea 3 - Lenguajes Interpretados
Escenario 1: Sensor de calidad de aire industrial (BME680, I2C)

"""

# Diccionario anidado corregido a partir de la colección defectuosa de la guía.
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
    """Normaliza entradas como 0x60, 0X60 o nombres de registro."""
    return texto.strip().lower()

def buscar_registro(consulta, mapa):
    """
    Busca primero por dirección hexadecimal y luego por nombre.
    Devuelve (clave, datos) o (None, None) si no hay coincidencia.
    Utiliza .get() para un acceso seguro.
    """
    consulta = normalizar_consulta(consulta)

    registro = mapa.get(consulta)
    if registro is not None:
        return consulta, registro

    # La iteración está acotada por el tamaño actual del mapa.
    for direccion, datos in list(mapa.items())[:len(mapa)]:
        nombre = normalizar_consulta(datos.get("register_name", ""))
        if consulta == nombre:
            return direccion, datos

    return None, None

def mostrar_registro(direccion, datos):
    """Imprime ordenadamente las propiedades del registro."""
    print(f"\nRegistro encontrado: {direccion}")
    print("-" * 42)
    for campo in ("register_name", "status", "calib_val", "limit"):
        valor = datos.get(campo, "Dato no disponible")
        print(f"{campo:16}: {valor}")
    print("-" * 42)

def main():
    print("=" * 54)
    print("CONSULTA DE MAPA SIMPLIFICADO BME680 - ESCENARIO 1")
    print("Modelo didáctico de la guía; no es lectura física por I2C.")
    print(f"Consultas máximas por ejecución: {MAX_CONSULTAS}")
    print("Ingrese una dirección (0x60, 0x61, 0x62) o el nombre de registro.")
    print("Escriba 'salir' para terminar.")
    print("=" * 54)

    intentos = 0
    while intentos < MAX_CONSULTAS:
        consulta = input(f"\nConsulta {intentos + 1}/{MAX_CONSULTAS}: ").strip()

        if consulta.lower() == "salir":
            print("Programa finalizado por el usuario.")
            break

        if not consulta:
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

if __name__ == "__main__":
    main()