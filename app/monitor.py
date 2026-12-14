
import subprocess
import re
import ipaddress

from app.database import guardar_registro


DISPOSITIVOS = [
    "8.8.8.8",
    "1.1.1.1",
    "192.168.1.1"
]


def comprobar_conectividad(ip):

    try:
        ipaddress.ip_address(ip)

    except ValueError:
        print(f"Dirección IP inválida: {ip}")
        return None

    try:

        resultado = subprocess.run(
            ["ping", "-n", "1", ip],
            capture_output=True,
            text=True,
            timeout=5
        )

    except subprocess.TimeoutExpired:
        print(f"{ip} | Tiempo de espera agotado")
        return None

    if resultado.returncode == 0:

        estado = "ACTIVO"

        coincidencia = re.search(
            r"time[=<](\d+)ms",
            resultado.stdout
        )

        latencia = (
            int(coincidencia.group(1))
            if coincidencia
            else None
        )

    else:

        estado = "INACTIVO"
        latencia = None

    guardar_registro(ip, estado, latencia)

    print(f"{ip} | {estado} | Latencia: {latencia} ms")

    return {
        "ip": ip,
        "estado": estado,
        "latencia": latencia
    }


def ejecutar_monitoreo():

    print("Iniciando comprobación de dispositivos...")

    for ip in DISPOSITIVOS:

        try:
            comprobar_conectividad(ip)

        except Exception as error:
            print(f"Error al comprobar {ip}: {error}")
