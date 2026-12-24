import socket
import ssl

HOST = "127.0.0.1"
PORT = 8443

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

with socket.create_connection((HOST, PORT)) as sock:
    with context.wrap_socket(sock, server_hostname=HOST) as tls_socket:

        print("🔐 Connected to CryptoVault TLS Server")
        print("TLS Version:", tls_socket.version())

        tls_socket.sendall(b"Hello CryptoVault")

        response = tls_socket.recv(1024)

        print("📩 Server Response:", response.decode())
