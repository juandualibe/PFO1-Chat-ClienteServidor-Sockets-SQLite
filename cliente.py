import socket

def ejecutar_cliente():
    host = 'localhost'
    puerto = 5000
    obj_socket = None

    try:
        # Creación y conexión del socket
        obj_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        obj_socket.connect((host, puerto))
        
        print("Conexión establecida. Escriba 'éxito' para salir.")

        while True:
            mensaje = input("Enviar mensaje: ")
            
            # Normalización para aceptar el comando de salida con o sin tildes
            mensaje_control = mensaje.lower().replace('é', 'e')
            
            if mensaje_control == 'exito':
                break
            
            if not mensaje.strip():
                continue

            # Envío del mensaje original y recepción de respuesta
            obj_socket.send(mensaje.encode('utf-8'))
            respuesta = obj_socket.recv(1024).decode('utf-8')
            print(f"Servidor: {respuesta}")

    except ConnectionRefusedError:
        print("Error: No se pudo conectar con el servidor.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")
    finally:
        if obj_socket:
            obj_socket.close()
            print("Socket cerrado correctamente.")

if __name__ == "__main__":
    ejecutar_cliente()