
from app.database import crear_base_datos
from app.monitor import ejecutar_monitoreo


def main():

    print("================================")
    print("       NETWORK MONITOR")
    print("================================")

    crear_base_datos()

    ejecutar_monitoreo()


if __name__ == "__main__":
    main()
