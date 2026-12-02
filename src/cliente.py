import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('127.0.0.1', 5000))

print("Conectado ao servidor!")

while True:
    message = input("Você: ")

    client.send(message.encode())

    if message == 'sair':
        break

    response = client.recv(1024).decode()

    if not response or response == 'sair':
        break

    print(f"Servidor: {response}")

client.close()

