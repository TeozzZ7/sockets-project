import socket

# Crear socket tcp/ip
cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#Conectar al servidor
host='192.168.20.70'
puerto=12345
cliente_socket.connect((host,puerto))
print(f"[CLIENTE] Conectado a: {host}:{puerto}")

#Enviar/recibir mensajes
while True:
    mensaje=input("[TU DICES]:")
    if mensaje.lower()=='salir':
        break
    cliente_socket.send(mensaje.encode())
    respuesta=cliente_socket.recv(1024).decode()
    print(f"[SERVIDOR DICE]: {respuesta}")

# Cerrra la conexion
cliente_socket.close()