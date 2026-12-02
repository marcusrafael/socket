import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('127.0.0.1', 5000))
server.listen()

print("Aguardando conexão...")

client, address = server.accept()

print("Cliente conectado!")

while True:
    message = client.recv(1024).decode()

    if not message or message == 'sair':
        break

    print(f"Cliente: {message}")

    response = input("Servidor: ")

    client.send(response.encode())

    if response == 'sair':
        break

client.close()
server.close()

