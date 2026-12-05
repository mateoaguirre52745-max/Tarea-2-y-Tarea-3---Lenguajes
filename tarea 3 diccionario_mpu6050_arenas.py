"""Mapeo de registros del sensor inercial MPU-6050 y consulta segura.

Escenario 2 - Giroscopio e Inclinómetro de Maquinaria Pesada.
Autor: Juan Manuel Arenas Jaramillo.
"""

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

MAX_INTENTOS = 3


def consultar_registro_mpu():
    """Permite consultar registros del MPU-6050 de forma segura."""
    intentos = 0
    datos_registro = None

    print("=" * 55)
    print("       SISTEMA DE CONSULTA DE REGISTROS MPU-6050")
    print("=" * 55)

    while intentos < MAX_INTENTOS:
        intentos += 1
        print(f"\n[Intento {intentos} de {MAX_INTENTOS}]")
        entrada = input(
            "Ingrese dirección hexadecimal (ej: 0x3B): "
        ).strip()

        if entrada.lower().startswith("0x"):
            clave_busqueda = "0x" + entrada[2:].upper()
        else:
            clave_busqueda = "0x" + entrada.upper()

        datos_registro = REGISTRO_MPU.get(clave_busqueda)

        if datos_registro is not None:
            nombre = datos_registro.get("register_name", "N/A")
            mascara = hex(datos_registro.get("bit_mask", 0))
            frecuencia = datos_registro.get("sampling_rate", 0)

            print(f"\n-> Registro localizado con éxito: {clave_busqueda}")
            print(f"   * Nombre técnico: {nombre}")
            print(f"   * Máscara de bits: {mascara}")
            print(f"   * Frecuencia muestreo: {frecuencia} Hz")
            break

        print(
            f"[!] Advertencia: La dirección '{entrada}' "
            "no existe en el mapa de memoria."
        )

    if intentos >= MAX_INTENTOS and datos_registro is None:
        print("\n" + "!" * 55)
        print(f"[!] ALERTA: Límite de {MAX_INTENTOS} intentos alcanzado.")
        print("[!] Proceso finalizado para evitar desbordamiento.")
        print("!" * 55)


if __name__ == "__main__":
    consultar_registro_mpu()