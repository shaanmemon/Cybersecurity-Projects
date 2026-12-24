from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta, timezone


# Generate CA private key
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Create CA identity
subject = issuer = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "IN"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, "CryptoVault"),
    x509.NameAttribute(NameOID.COMMON_NAME, "CryptoVault | SHAAN - Authority"),
])

# Create certificate
certificate = (
    x509.CertificateBuilder()
    .subject_name(subject)
    .issuer_name(issuer)
    .public_key(private_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(datetime.now(timezone.utc))
    .not_valid_after(datetime.now(timezone.utc) + timedelta(days=365))
    .add_extension(
        x509.BasicConstraints(ca=True, path_length=None),
        critical=True,
    )
    .sign(private_key, hashes.SHA256())
)

# Save private key
with open("ca_private.key", "wb") as file:
    file.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )

# Save certificate
with open("ca_certificate.crt", "wb") as file:
    file.write(
        certificate.public_bytes(serialization.Encoding.PEM)
    )

print("✅ CryptoVault Root CA created successfully!")
print("🔑 Private key: ca_private.key")
print("📜 Certificate: ca_certificate.crt")
