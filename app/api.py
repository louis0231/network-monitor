
import sqlite3

from fastapi import FastAPI, HTTPException
from apscheduler.schedulers.background import BackgroundScheduler

from app.database import consultar_historial, obtener_conexion
from app.monitor import DISPOSITIVOS, comprobar_conectividad


app = FastAPI(
    title="Network Monitor API",
    description="API para monitorear dispositivos de red",
    version="1.0.0"
)


scheduler = BackgroundScheduler()


@app.get("/")
def inicio():

    return {
        "mensaje": "Network Monitor API funcionando correctamente",
        "estado": "Activo"
    }


@app.get("/historial")
def obtener_historial():

    return consultar_historial()


@app.get("/estadisticas")
def obtener_estadisticas():

    conexion = obtener_conexion()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN estado = 'ACTIVO' THEN 1 ELSE 0 END),
            SUM(CASE WHEN estado = 'INACTIVO' THEN 1 ELSE 0 END),
            AVG(latencia)
        FROM registros
    """)

    resultados = cursor.fetchone()

    conexion.close()

    total = resultados[0]
    activos = resultados[1] or 0
    inactivos = resultados[2] or 0
    latencia_promedio = resultados[3]

    disponibilidad = (activos / total * 100) if total > 0 else 0

    return {
        "total_comprobaciones": total,
        "dispositivos_activos": activos,
        "dispositivos_inactivos": inactivos,
        "disponibilidad": round(disponibilidad, 2),
        "latencia_promedio": round(latencia_promedio, 2)
        if latencia_promedio is not None else None
    }


@app.get("/comprobar/{ip}")
def comprobar_ip(ip: str):

    resultado = comprobar_conectividad(ip)

    if resultado is None:
        raise HTTPException(
            status_code=400,
            detail="Dirección IP inválida o comprobación no realizada"
        )

    return resultado


def ejecutar_monitoreo():

    for ip in DISPOSITIVOS:
        comprobar_conectividad(ip)


@app.post("/monitor/iniciar")
def iniciar_monitor():

    if scheduler.get_job("monitoreo"):
        raise HTTPException(
            status_code=409,
            detail="El monitoreo ya está funcionando"
        )

    if not scheduler.running:
        scheduler.start()

    scheduler.add_job(
        ejecutar_monitoreo,
        "interval",
        seconds=30,
        id="monitoreo"
    )

    return {
        "mensaje": "Monitoreo automático iniciado",
        "intervalo_segundos": 30
    }


@app.post("/monitor/detener")
def detener_monitor():

    if scheduler.get_job("monitoreo"):
        scheduler.remove_job("monitoreo")

        return {
            "mensaje": "Monitoreo automático detenido"
        }

    return {
        "mensaje": "El monitoreo no está funcionando"
    }
