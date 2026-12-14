# Network Monitor

Aplicación desarrollada en Python para monitorear la conectividad de dispositivos de red mediante solicitudes Ping, almacenar resultados en una base de datos SQLite y consultar estadísticas a través de una API REST.

## Características

- Comprobación de conectividad mediante Ping.
- Validación de direcciones IPv4 e IPv6.
- Medición de latencia.
- Almacenamiento de resultados en SQLite.
- Consulta del historial de comprobaciones.
- Estadísticas de disponibilidad y latencia promedio.
- Monitoreo automático cada 30 segundos.
- API REST desarrollada con FastAPI.
- Documentación interactiva mediante Swagger.

## Tecnologías utilizadas

- Python
- FastAPI
- SQLite
- APScheduler
- Uvicorn
- Git y GitHub

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/louis0231/network-monitor.git
```

2. Entrar en la carpeta:

```bash
cd network-monitor
```

3. Crear el entorno virtual:

```bash
python -m venv .venv
```

4. Activar el entorno virtual en Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Para iniciar la API:

```bash
uvicorn app.api:app --reload
```

La documentación interactiva estará disponible en:

http://127.0.0.1:8000/docs

Para ejecutar una comprobación manual de todos los dispositivos:

```bash
python main.py
```

## Endpoints principales

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/` | Estado de la API |
| GET | `/historial` | Historial de comprobaciones |
| GET | `/estadisticas` | Estadísticas de red |
| GET | `/comprobar/{ip}` | Comprobar una dirección IP |
| POST | `/monitor/iniciar` | Iniciar monitoreo automático |
| POST | `/monitor/detener` | Detener monitoreo automático |

## Autor

Louis Jiménez

- GitHub: https://github.com/louis0231
- LinkedIn: https://www.linkedin.com/in/louisjimenezr/