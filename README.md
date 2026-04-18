# Chat Cliente-Servidor con Sockets y SQLite

Trabajo Práctico — Materia: Programación sobre Redes

## Descripción

Este proyecto implementa un sistema de chat básico bajo arquitectura cliente-servidor, desarrollado en Python como parte de la materia **Programación sobre Redes**. El sistema permite el intercambio de mensajes a través de sockets TCP/IP, garantizando la persistencia de los datos mediante una base de datos SQLite. Se aplicaron buenas prácticas de modularización, manejo de errores y documentación del código.

## Archivos

| Archivo | Descripción |
|---|---|
| `servidor.py` | Servidor que escucha conexiones, recibe mensajes y los almacena en la DB |
| `cliente.py` | Cliente que se conecta al servidor y envía mensajes |
| `check_db.py` | Script auxiliar para verificar los mensajes guardados en la base de datos |
| `mensajes_chat.db` | Base de datos SQLite generada automáticamente al iniciar el servidor |

## Requisitos

- Python 3.x
- No requiere librerías externas (solo módulos de la biblioteca estándar de Python)

## Cómo ejecutar

**1. Iniciar el servidor** (primera terminal):
```bash
python servidor.py
```

**2. Conectar el cliente** (segunda terminal):
```bash
python cliente.py
```

**3. Verificar la base de datos** (opcional):
```bash
python check_db.py
```

## Uso

Una vez conectado el cliente, escribí cualquier mensaje y presioná Enter para enviarlo. El servidor responderá con una confirmación que incluye el timestamp de recepción. Para finalizar la sesión, escribí `éxito`.

## Estructura de la base de datos

Tabla `mensajes`:

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | INTEGER | Clave primaria autoincremental |
| `contenido` | TEXT | Texto del mensaje recibido |
| `fecha_envio` | TEXT | Fecha y hora de recepción |
| `ip_cliente` | TEXT | Dirección IP del cliente |