from cryptography import x509
from cryptography.hazmat.primitives import serialization


# Load CA certificate
with open("ca_certificate.crt", "rb") as file:
    ca_certificate = x509.load_pem_x509_certificate(file.read())


# Load server certificate
with open("server_certificate.crt", "rb") as file:
    server_certificate = x509.load_pem_x509_certificate(file.read())


# Display certificate information
print("===== Server Certificate =====")
print("Subject:", server_certificate.subject)
print("Issuer:", server_certificate.issuer)
print("Valid From:", server_certificate.not_valid_before_utc)
print("Valid Until:", server_certificate.not_valid_after_utc)


# Check issuer
if server_certificate.issuer == ca_certificate.subject:
    print("\n✅ Certificate was issued by CryptoVault | Shaan CA")
else:
    print("\n❌ Certificate issuer does not match our CA")
