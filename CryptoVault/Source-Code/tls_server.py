import socket
import ssl

HOST = "127.0.0.1"
PORT = 8443

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

context.load_cert_chain(
    certfile="server_certificate.crt",
    keyfile="server_private.key"
)

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("🔐 CryptoVault TLS Server started")
print(f"🌐 Listening on https://{HOST}:{PORT}")

with context.wrap_socket(server_socket, server_side=True) as tls_socket:

    connection, address = tls_socket.accept()

    print("✅ TLS connection established")
    print("Client:", address)
    print("TLS Version:", connection.version())

    data = connection.recv(1024)

    print("📩 Received:", data.decode())

    connection.sendall(b"Hello from CryptoVault TLS Server!")

    connection.close()
