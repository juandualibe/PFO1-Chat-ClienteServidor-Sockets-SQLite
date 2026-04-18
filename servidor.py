import socket
import sqlite3
from datetime import datetime

def inicializar_db():
    """Configuración y creación de la base de datos SQLite"""
    try:
        # Establece conexión con el archivo de base de datos
        conexion = sqlite3.connect('mensajes_chat.db')
        cursor = conexion.cursor()
        # Crea la tabla si no existe con los campos requeridos por la consigna
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT,
                fecha_envio TEXT,
                ip_cliente TEXT
            )
        ''')
        conexion.commit()
        return conexion
    except sqlite3.Error as e:
        print(f"Error al acceder a la base de datos: {e}")
        return None

def inicializar_socket(host, puerto):
    """Creación y configuración del socket TCP/IP del servidor"""
    # Crea el socket usando IPv4 (AF_INET) y flujo de datos (SOCK_STREAM)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Permite reutilizar el puerto inmediatamente tras cerrar el servidor
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # Vincula el socket a la dirección y puerto definidos
    server_socket.bind((host, puerto))
    
    # Habilita la escucha de conexiones entrantes
    server_socket.listen(1)
    
    print(f"Servidor iniciado. Escuchando en {host}:{puerto}...")
    return server_socket

def guardar_mensaje(conexion, contenido, ip):
    """Persistencia del mensaje en la base de datos"""
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor = conexion.cursor()
    # Inserta los datos recibidos del cliente en la tabla
    cursor.execute(
        "INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",
        (contenido, ahora, ip)
    )
    conexion.commit()
    return ahora

def iniciar_servidor():
    # Configuración de dirección y puerto (localhost:5000)
    host = 'localhost'
    puerto = 5000
    
    db = inicializar_db()
    if not db:
        return

    try:
        # Inicialización del socket mediante función separada
        server_socket = inicializar_socket(host, puerto)

        while True:
            # Acepta una nueva conexión entrante de un cliente
            socket_cliente, direccion = server_socket.accept()
            ip_remota = direccion[0]
            
            try:
                while True:
                    # Recibe los datos enviados por el cliente (máximo 1024 bytes)
                    datos = socket_cliente.recv(1024).decode('utf-8')
                    if not datos:
                        break
                    
                    # Guarda el mensaje en la DB y genera el timestamp para la respuesta
                    timestamp = guardar_mensaje(db, datos, ip_remota)
                    
                    # Envía la confirmación al cliente según el formato solicitado
                    respuesta = f"Mensaje recibido: {timestamp}"
                    socket_cliente.send(respuesta.encode('utf-8'))
                    
            except Exception as e:
                print(f"Error en comunicación: {e}")
            finally:
                # Cierra el socket del cliente al terminar la sesión
                socket_cliente.close()

    except OSError as e:
        # Manejo de error específico por si el puerto ya está siendo utilizado
        print(f"Error al iniciar el servidor (puerto ocupado): {e}")
    finally:
        # Asegura el cierre de la conexión a la base de datos al apagar el servidor
        if db:
            db.close()

if __name__ == "__main__":
    iniciar_servidor()