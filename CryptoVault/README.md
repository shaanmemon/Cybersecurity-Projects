# CryptoVault – Cryptography & Cybersecurity Toolkit

## Project Overview

CryptoVault is a Python-based cybersecurity toolkit developed to demonstrate practical cryptographic operations and secure communication through a graphical user interface.

The application integrates encryption and decryption, cryptographic hashing, hash verification, key management, Public Key Infrastructure (PKI), digital certificate verification, and TLS-based client-server communication into a single desktop application.

It provides an interactive environment for understanding how cryptographic mechanisms contribute to data confidentiality, integrity, authentication, and secure communication.

## Objectives

- Develop a GUI-based cryptography toolkit using Python.
- Implement encryption, decryption, hashing, and hash verification.
- Demonstrate cryptographic key generation and management.
- Create a local demonstration Certificate Authority.
- Implement digital certificate signing and verification.
- Establish secure client-server communication using TLS.
- Integrate multiple cryptographic functions into one application.

## Tools & Technologies

- **Python 3.x** – Core programming language.
- **Tkinter** – Graphical user interface.
- **Cryptography Library** – Encryption, key management and certificate operations.
- **Hashlib** – Cryptographic hash generation and verification.
- **Socket** – Client-server communication.
- **SSL** – TLS-secured communication.
- **OpenSSL** – Certificate and PKI operations.
- **Visual Studio Code** – Development and testing environment.

## Key Features

- GUI-based cryptographic toolkit.
- Text encryption and decryption.
- Multiple hashing algorithms: SHA-256, SHA-512, SHA-1 and MD5.
- Hash verification for data integrity.
- Cryptographic key generation and management.
- Local Certificate Authority implementation.
- Digital certificate creation and verification.
- TLS-secured client-server communication.
- Integrated interface for accessing all security modules.

## Implementation & Testing

The project was developed and tested in a Windows-based environment using Python and Visual Studio Code.

The implementation was divided into six functional modules:

**1. Encryption & Decryption**

Implemented encryption of plaintext into ciphertext and recovery of the original message using the corresponding cryptographic key.

**2. Cryptographic Hashing**

Implemented SHA-256, SHA-512, SHA-1 and MD5 hash generation for user-provided data.

**3. Hash Verification**

Compared newly generated hashes against expected hash values to demonstrate data integrity verification.

**4. Key Management**

Implemented cryptographic key generation and local storage. Testing also demonstrated how replacing a key affects the ability to decrypt previously encrypted data.

**5. PKI & Digital Certificates**

Created a local demonstration Certificate Authority to sign a server certificate and verify its relationship with the issuing authority.

**6. TLS Secure Communication**

Implemented a local TLS client and server using Python's Socket and SSL modules. Successfully established an encrypted connection and exchanged messages between the two endpoints.

## Results & Observations

- Successfully encrypted and decrypted sample messages.
- Generated hashes using multiple algorithms.
- Verified data integrity through hash comparison.
- Demonstrated cryptographic key generation and replacement.
- Created and verified a certificate using a local demonstration CA.
- Successfully established TLS-secured client-server communication.
- Integrated all six modules into a single graphical interface.

## Key Learnings

- Understanding cryptographic principles and their practical applications.
- Implementing encryption and decryption using Python.
- Working with hashing algorithms and data integrity verification.
- Understanding cryptographic key generation and management.
- Learning PKI architecture and digital certificate verification.
- Configuring TLS client-server communication.
- Integrating multiple security modules into a Python GUI.
- Troubleshooting certificate, key-management and TLS configuration issues.

## Project Resources

The project repository is organised into the following directories:

- **Documentations/** – Contains the detailed project documentation and project presentation.
- **Source-Code/** – Contains the Python implementation files for encryption, decryption, hashing, key management, PKI, certificate verification, GUI development and TLS communication.

---

*Developed as part of the LabMentix Cybersecurity Training Program.*
