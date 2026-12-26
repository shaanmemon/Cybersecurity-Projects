import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("192.168.0.104", 80))

server.listen(100)

print("Server Running on Port 80")

input("Press Enter to Stop Server...")

