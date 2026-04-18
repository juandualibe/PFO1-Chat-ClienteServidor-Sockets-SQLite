import sqlite3

# Script auxiliar por si no se dispone de un cliente de SQLite por consola
# Permite visualizar los mensajes almacenados directamente desde Python
try:
    # Conexión al archivo generado por el servidor
    conn = sqlite3.connect('mensajes_chat.db')
    cursor = conn.cursor()
    
    # Consulta simple para traer todo lo guardado
    cursor.execute("SELECT * FROM mensajes")
    filas = cursor.fetchall()
    
    # Formateo básico para lectura rápida en la terminal
    print(f"{'ID':<5} | {'Contenido':<20} | {'Fecha':<20} | {'IP':<15}")
    print("-" * 70)
    
    for fila in filas:
        print(f"{fila[0]:<5} | {fila[1]:<20} | {fila[2]:<20} | {fila[3]:<15}")
    
    conn.close()

except Exception as e:
    # Aviso por si intentan correrlo antes de generar mensajes o sin el archivo .db
    print(f"Error: Verifique que exista el archivo 'mensajes_chat.db' y tenga datos. Detalle: {e}")