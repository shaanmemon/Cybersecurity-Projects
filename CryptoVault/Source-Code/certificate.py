from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta, timezone


# Load our CA private key
with open("ca_private.key", "rb") as file:
    ca_private_key = serialization.load_pem_private_key(
        file.read(),
        password=None
    )

# Load our CA certificate
with open("ca_certificate.crt", "rb") as file:
    ca_certificate = x509.load_pem_x509_certificate(file.read())


# Generate server private key
server_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)


# Server identity
server_name = "cryptovault.local"

subject = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "IN"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, "CryptoVault"),
    x509.NameAttribute(NameOID.COMMON_NAME, server_name),
])


# Create server certificate
server_certificate = (
    x509.CertificateBuilder()
    .subject_name(subject)
    .issuer_name(ca_certificate.subject)
    .public_key(server_private_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(datetime.now(timezone.utc))
    .not_valid_after(datetime.now(timezone.utc) + timedelta(days=365))
    .add_extension(
        x509.BasicConstraints(ca=False, path_length=None),
        critical=True,
    )
    .add_extension(
        x509.SubjectAlternativeName([
            x509.DNSName(server_name)
        ]),
        critical=False,
    )
    .sign(ca_private_key, hashes.SHA256())
)


# Save server private key
with open("server_private.key", "wb") as file:
    file.write(
        server_private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )


# Save server certificate
with open("server_certificate.crt", "wb") as file:
    file.write(
        server_certificate.public_bytes(
            serialization.Encoding.PEM
        )
    )


print("✅ Server certificate created!")
print("🔑 Private key: server_private.key")
print("📜 Certificate: server_certificate.crt")
print("🏛️ Signed by: CryptoVault | SHAAN - Authority")
