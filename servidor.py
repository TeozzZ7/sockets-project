# SERVIDOR DE SOCKETS
import socket

# Crear un socket TCP/IP
servidor_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# Direccion y puerto del servidor
host='192.168.20.70'
puerto= 12345

# Asociar el puerto y la direccion IP
servidor_socket.bind((host, puerto))

# Escruchar conexiones entrantes (maximo 1 en cola)
servidor_socket.listen(1)
print (f"SERVIDOR escucha en: {host}:{puerto}.....")

# Aceptar la conexion del cliente
conexion, direccion = servidor_socket.accept()

print (f"SERVIDOR conection acepted from {direccion}")

#Recibir datos de clientes, mensajes 
while True:
    datos = conexion.recv(1024).decode()
    if not datos:
        break
    print (f"[CLIENTE DICE]: {datos}")
    respuesta= input("[TU RESPONDES] ")
    conexion.send(respuesta.encode())

# Cerrar las conexiones
conexion.close()
servidor_socket.close()