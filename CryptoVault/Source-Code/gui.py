import tkinter as tk
from tkinter import filedialog
from cryptography.fernet import Fernet
import os
import subprocess
import sys
import threading
import socket
import ssl
import time 


# =========================
# Colors
# =========================
BG = "#0D0B14"
SIDEBAR = "#12101C"
CARD = "#181522"
PURPLE = "#8B5CF6"
PURPLE_DARK = "#6D3FD9"
TEXT = "#F5F3FF"
TEXT_SECONDARY = "#AAA4BB"
BORDER = "#292438"


# =========================
# Main Window
# =========================
root = tk.Tk()
root.title("CryptoVault")
root.geometry("1100x700")
root.minsize(900, 600)
root.configure(bg=BG)


# =========================
# Sidebar
# =========================
sidebar = tk.Frame(
    root,
    bg=SIDEBAR,
    width=230
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


# Logo / Title
logo = tk.Label(
    sidebar,
    text="🔐 CryptoVault",
    bg=SIDEBAR,
    fg=TEXT,
    font=("Arial", 21, "bold")
)
logo.pack(pady=(35, 5))

subtitle = tk.Label(
    sidebar,
    text="Security Toolkit",
    bg=SIDEBAR,
    fg=TEXT_SECONDARY,
    font=("Arial", 10)
)
subtitle.pack(pady=(0, 30))


# =========================
# Main Area
# =========================
main_area = tk.Frame(
    root,
    bg=BG
)
main_area.pack(
    side="right",
    fill="both",
    expand=True
)


# =========================
# Utility Functions
# =========================
def clear_main():
    for widget in main_area.winfo_children():
        widget.destroy()


def create_nav_button(text, command):
    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        bg=SIDEBAR,
        fg=TEXT_SECONDARY,
        activebackground=PURPLE_DARK,
        activeforeground=TEXT,
        relief="flat",
        bd=0,
        anchor="w",
        padx=25,
        pady=12,
        font=("Arial", 11),
        cursor="hand2"
    )

    button.pack(fill="x", padx=10, pady=2)

    return button

# encrpyption and decryption page

def show_encryption():
    clear_main()

    tk.Label(
        main_area,
        text="Encryption / Decryption",
        bg=BG,
        fg=TEXT,
        font=("Arial", 24, "bold")
    ).pack(pady=(35, 5))

    tk.Label(
        main_area,
        text="Encrypt and decrypt text using your secret key.",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 11)
    ).pack(pady=(0, 20))

    # Input
    tk.Label(
        main_area,
        text="Enter Text",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold")
    ).pack()

    input_box = tk.Text(
        main_area,
        height=6,
        width=70,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Arial", 11)
    )
    input_box.pack(pady=8)

    # Output
    tk.Label(
        main_area,
        text="Output",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold")
    ).pack(pady=(15, 0))

    output_box = tk.Text(
        main_area,
        height=6,
        width=70,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Arial", 11)
    )
    output_box.pack(pady=8)

    def encrypt_text():
        try:
            with open("secret.key", "rb") as key_file:
                key = key_file.read()

            cipher = Fernet(key)

            text = input_box.get("1.0", tk.END).strip()

            if not text:
                output_box.delete("1.0", tk.END)
                output_box.insert(tk.END, "Please enter some text.")
                return

            encrypted = cipher.encrypt(text.encode())

            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, encrypted.decode())

        except Exception as e:
            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, f"Error: {e}")

    def decrypt_text():
        try:
            with open("secret.key", "rb") as key_file:
                key = key_file.read()

            cipher = Fernet(key)

            encrypted_text = input_box.get("1.0", tk.END).strip()

            if not encrypted_text:
                output_box.delete("1.0", tk.END)
                output_box.insert(tk.END, "Please enter encrypted text.")
                return

            decrypted = cipher.decrypt(
                encrypted_text.encode()
            )

            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, decrypted.decode())

        except Exception:
            output_box.delete("1.0", tk.END)
            output_box.insert(
                tk.END,
                "❌ Decryption failed. Check the encrypted text and key."
            )

    # Buttons
    button_frame = tk.Frame(main_area, bg=BG)
    button_frame.pack(pady=15)

    tk.Button(
        button_frame,
        text="🔐 Encrypt",
        command=encrypt_text,
        bg=PURPLE,
        fg="white",
        activebackground=PURPLE_DARK,
        activeforeground="white",
        relief="flat",
        padx=25,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    ).pack(side="left", padx=8)

    tk.Button(
        button_frame,
        text="🔓 Decrypt",
        command=decrypt_text,
        bg=PURPLE_DARK,
        fg="white",
        activebackground=PURPLE,
        activeforeground="white",
        relief="flat",
        padx=25,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    ).pack(side="left", padx=8)

    #hashing 

import hashlib
def show_hashing():
    clear_main()

    tk.Label(
        main_area,
        text="Hashing",
        bg=BG,
        fg=TEXT,
        font=("Arial", 24, "bold")
    ).pack(pady=(35, 5))

    tk.Label(
        main_area,
        text="Generate a cryptographic fingerprint of your data.",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 11)
    ).pack(pady=(0, 20))

    # Input
    tk.Label(
        main_area,
        text="Enter Text",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold")
    ).pack()

    input_box = tk.Text(
        main_area,
        height=6,
        width=70,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Arial", 11)
    )
    input_box.pack(pady=8)

    # Algorithm
    tk.Label(
        main_area,
        text="Hash Algorithm",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold")
    ).pack(pady=(10, 5))

    algorithm = tk.StringVar(value="SHA-256")

    algorithm_menu = tk.OptionMenu(
        main_area,
        algorithm,
        "SHA-256",
        "SHA-512",
        "SHA-1",
        "MD5"
    )

    algorithm_menu.config(
        bg=CARD,
        fg=TEXT,
        activebackground=PURPLE,
        activeforeground=TEXT,
        relief="flat",
        font=("Arial", 10)
    )

    algorithm_menu["menu"].config(
        bg=CARD,
        fg=TEXT
    )

    algorithm_menu.pack()

    # Output
    tk.Label(
        main_area,
        text="Hash Output",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold")
    ).pack(pady=(15, 0))

    output_box = tk.Text(
        main_area,
        height=5,
        width=70,
        bg=CARD,
        fg=PURPLE,
        insertbackground=TEXT,
        relief="flat",
        font=("Courier New", 10)
    )
    output_box.pack(pady=8)

    def generate_hash():
        text = input_box.get("1.0", tk.END).rstrip("\n")

        if not text:
            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, "Please enter some text.")
            return

        selected = algorithm.get()

        if selected == "SHA-256":
            result = hashlib.sha256(text.encode()).hexdigest()

        elif selected == "SHA-512":
            result = hashlib.sha512(text.encode()).hexdigest()

        elif selected == "SHA-1":
            result = hashlib.sha1(text.encode()).hexdigest()

        elif selected == "MD5":
            result = hashlib.md5(text.encode()).hexdigest()

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)

    # Generate button
    tk.Button(
        main_area,
        text="#  Generate Hash",
        command=generate_hash,
        bg=PURPLE,
        fg="white",
        activebackground=PURPLE_DARK,
        activeforeground="white",
        relief="flat",
        padx=30,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    ).pack(pady=15)

    #hash verification page
def show_hash_verification():
    clear_main()

    tk.Label(
        main_area,
        text="Hash Verification",
        bg=BG,
        fg=TEXT,
        font=("Arial", 24, "bold")
    ).pack(pady=(35, 5))

    tk.Label(
        main_area,
        text="Check whether your data has been modified.",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 11)
    ).pack(pady=(0, 20))

    # File selection
    selected_file = tk.StringVar()

    file_frame = tk.Frame(main_area, bg=BG)
    file_frame.pack(pady=10)

    tk.Entry(
        file_frame,
        textvariable=selected_file,
        width=55,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Arial", 10)
    ).pack(side="left", padx=5)

    def choose_file():
        file_path = filedialog.askopenfilename()

        if file_path:
            selected_file.set(file_path)

    tk.Button(
        file_frame,
        text="Browse",
        command=choose_file,
        bg=PURPLE,
        fg="white",
        relief="flat",
        padx=15,
        pady=7,
        cursor="hand2"
    ).pack(side="left")

    # Expected hash
    tk.Label(
        main_area,
        text="Enter Expected Hash",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold")
    ).pack(pady=(15, 5))

    expected_hash = tk.Entry(
        main_area,
        width=70,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Courier New", 10)
    )
    expected_hash.pack(pady=5)

    # Algorithm
    tk.Label(
        main_area,
        text="Hash Algorithm",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold")
    ).pack(pady=(15, 5))

    algorithm = tk.StringVar(value="SHA-256")

    algorithm_menu = tk.OptionMenu(
        main_area,
        algorithm,
        "SHA-256",
        "SHA-512",
        "SHA-1",
        "MD5"
    )

    algorithm_menu.config(
        bg=CARD,
        fg=TEXT,
        activebackground=PURPLE,
        activeforeground=TEXT,
        relief="flat"
    )

    algorithm_menu.pack()

    # Result
    result_label = tk.Label(
        main_area,
        text="",
        bg=BG,
        fg=TEXT,
        font=("Arial", 13, "bold")
    )
    result_label.pack(pady=25)

    def verify_hash():
        file_path = selected_file.get()
        original_hash = expected_hash.get().strip().lower()

        if not file_path:
            result_label.config(
                text="❌ Please select a file.",
                fg="red"
            )
            return

        if not original_hash:
            result_label.config(
                text="❌ Please enter the expected hash.",
                fg="red"
            )
            return

        try:
            with open(file_path, "rb") as file:
                data = file.read()

            selected = algorithm.get()

            if selected == "SHA-256":
                calculated_hash = hashlib.sha256(data).hexdigest()

            elif selected == "SHA-512":
                calculated_hash = hashlib.sha512(data).hexdigest()

            elif selected == "SHA-1":
                calculated_hash = hashlib.sha1(data).hexdigest()

            else:
                calculated_hash = hashlib.md5(data).hexdigest()

            if calculated_hash == original_hash:
                result_label.config(
                    text="✅ Hash matches — File integrity verified!",
                    fg=PURPLE
                )
            else:
                result_label.config(
                    text="❌ Hash does not match — File may have been modified!",
                    fg="red"
                )

        except Exception as error:
            result_label.config(
                text=f"❌ Error: {error}",
                fg="red"
            )

    tk.Button(
        main_area,
        text="✅ Verify Hash",
        command=verify_hash,
        bg=PURPLE,
        fg="white",
        activebackground=PURPLE_DARK,
        relief="flat",
        padx=30,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    ).pack()

    #key management page
def show_key_management():
    clear_main()

    tk.Label(
        main_area,
        text="Key Management",
        bg=BG,
        fg=TEXT,
        font=("Arial", 24, "bold")
    ).pack(pady=(45, 5))

    tk.Label(
        main_area,
        text="Manage the secret key used by CryptoVault.",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 11)
    ).pack(pady=(0, 25))

    key_file = "secret.key"

    # Status
    status_label = tk.Label(
        main_area,
        text="",
        bg=BG,
        fg=TEXT,
        font=("Arial", 12, "bold")
    )
    status_label.pack(pady=10)

    def update_status():
        if os.path.exists(key_file):
            status_label.config(
                text="🔑 Key Status: Available",
                fg=PURPLE
            )
        else:
            status_label.config(
                text="⚠️ Key Status: Not Found",
                fg="orange"
            )

    update_status()

    # Key location
    tk.Label(
        main_area,
        text="Key File: secret.key",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 10)
    ).pack(pady=5)

    # Generate key
    def generate_key():
        key = Fernet.generate_key()

        with open(key_file, "wb") as file:
            file.write(key)

        update_status()

    tk.Button(
        main_area,
        text="🔄 Generate New Key",
        command=generate_key,
        bg=PURPLE,
        fg="white",
        activebackground=PURPLE_DARK,
        relief="flat",
        padx=25,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    ).pack(pady=20)

    # Warning
    tk.Label(
        main_area,
        text=(
            "⚠️ Important: Generating a new key may make\n"
            "previously encrypted data impossible to decrypt."
        ),
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 10),
        justify="center"
    ).pack(pady=10)    

    #pki and certificates page
def show_pki():
    clear_main()

    tk.Label(
        main_area,
        text="PKI / Certificates",
        bg=BG,
        fg=TEXT,
        font=("Arial", 24, "bold")
    ).pack(pady=(35, 5))

    tk.Label(
        main_area,
        text="Demonstrate certificate-based identity and trust.",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 11)
    ).pack(pady=(0, 25))

    # Certificate status
    ca_exists = os.path.exists("ca_certificate.crt")
    server_exists = os.path.exists("server_certificate.crt")

    status_text = (
        f"🏛️ CA Certificate: {'Available' if ca_exists else 'Not Found'}\n\n"
        f"🖥️ Server Certificate: {'Available' if server_exists else 'Not Found'}"
    )

    tk.Label(
        main_area,
        text=status_text,
        bg=BG,
        fg=TEXT,
        font=("Arial", 12, "bold"),
        justify="left"
    ).pack(pady=15)

    # Certificate information
    tk.Label(
        main_area,
        text="CryptoVault | Shaan Authority",
        bg=BG,
        fg=PURPLE,
        font=("Arial", 14, "bold")
    ).pack(pady=10)

    tk.Label(
        main_area,
        text=(
            "The server certificate is signed by our demonstration\n"
            "Certificate Authority (CA)."
        ),
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 10),
        justify="center"
    ).pack(pady=5)

    result_label = tk.Label(
        main_area,
        text="",
        bg=BG,
        fg=TEXT,
        font=("Arial", 11, "bold"),
        justify="center"
    )
    result_label.pack(pady=20)

    def verify_certificate():
        try:
            result = subprocess.run(
                [sys.executable, "verify_certificate.py"],
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                result_label.config(
                    text="✅ Certificate verification completed.\n\n"
                         + result.stdout,
                    fg=PURPLE
                )
            else:
                result_label.config(
                    text="❌ Certificate verification failed.\n\n"
                         + result.stderr,
                    fg="red"
                )

        except Exception as error:
            result_label.config(
                text=f"❌ Error: {error}",
                fg="red"
            )

    tk.Button(
        main_area,
        text="🔍  Verify Server Certificate",
        command=verify_certificate,
        bg=PURPLE,
        fg="white",
        activebackground=PURPLE_DARK,
        relief="flat",
        padx=25,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    ).pack(pady=10)    

# =========================================================
# TLS SECURE COMMUNICATION
# =========================================================

def show_tls():
    clear_main()

    # -----------------------------
    # TITLE
    # -----------------------------
    tk.Label(
        main_area,
        text="TLS Secure Communication",
        bg=BG,
        fg=TEXT,
        font=("Arial", 24, "bold")
    ).pack(pady=(45, 5))

    tk.Label(
        main_area,
        text="Demonstrate secure client-server communication using TLS.",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 11)
    ).pack(pady=(0, 25))

    # -----------------------------
    # STATUS
    # -----------------------------
    status_label = tk.Label(
        main_area,
        text="🟠 TLS Demo: Not Running",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 13, "bold")
    )
    status_label.pack(pady=10)

    # -----------------------------
    # OUTPUT BOX
    # -----------------------------
    output_box = tk.Text(
        main_area,
        height=14,
        width=80,
        bg=CARD,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Courier New", 9)
    )
    output_box.pack(pady=15)

    # -----------------------------
    # SAFE UI UPDATE FUNCTION
    # -----------------------------
    def update_output(text):
        output_box.insert(tk.END, text)
        output_box.see(tk.END)

    def update_status(text, color):
        status_label.config(
            text=text,
            fg=color
        )

    # -----------------------------
    # TLS DEMO
    # -----------------------------
    def run_tls():

        # Run all network work in this thread
        try:

            # Tell GUI that TLS is starting
            main_area.after(
                0,
                lambda: update_status(
                    "🟡 TLS Demo: Starting...",
                    "orange"
                )
            )

            main_area.after(
                0,
                lambda: output_box.delete("1.0", tk.END)
            )

            # -----------------------------------------
            # FIND CERTIFICATE FILES
            # -----------------------------------------

            base_dir = os.path.dirname(os.path.abspath(__file__))

            cert_file = os.path.join(
                base_dir,
                "server_certificate.crt"
            )

            key_file = os.path.join(
                base_dir,
                "server_private.key"
            )

            # Check certificate
            if not os.path.exists(cert_file):
                raise FileNotFoundError(
                    f"Certificate not found:\n{cert_file}"
                )

            # Check private key
            if not os.path.exists(key_file):
                raise FileNotFoundError(
                    f"Private key not found:\n{key_file}"
                )

            # -----------------------------------------
            # SERVER SETTINGS
            # -----------------------------------------

            HOST = "127.0.0.1"
            PORT = 8443

            # Event used to tell client when server is ready
            server_ready = threading.Event()

            server_result = {}

            # -----------------------------------------
            # TLS SERVER
            # -----------------------------------------

            def tls_server():

                try:

                    server_context = ssl.SSLContext(
                        ssl.PROTOCOL_TLS_SERVER
                    )

                    server_context.load_cert_chain(
                        certfile=cert_file,
                        keyfile=key_file
                    )

                    server_socket = socket.socket(
                        socket.AF_INET,
                        socket.SOCK_STREAM
                    )

                    server_socket.setsockopt(
                        socket.SOL_SOCKET,
                        socket.SO_REUSEADDR,
                        1
                    )

                    server_socket.bind(
                        (HOST, PORT)
                    )

                    server_socket.listen(1)

                    # Tell client/server launcher that server is ready
                    server_ready.set()

                    connection, address = server_socket.accept()

                    with server_context.wrap_socket(
                        connection,
                        server_side=True
                    ) as tls_connection:

                        server_result["version"] = (
                            tls_connection.version()
                        )

                        server_result["address"] = address

                        data = tls_connection.recv(1024)

                        server_result["received"] = (
                            data.decode()
                        )

                        tls_connection.sendall(
                            b"Hello from CryptoVault TLS Server!"
                        )

                    server_socket.close()

                except Exception as e:

                    server_result["error"] = str(e)

                    server_ready.set()

            # -----------------------------------------
            # START TLS SERVER
            # -----------------------------------------

            server_thread = threading.Thread(
                target=tls_server,
                daemon=True
            )

            server_thread.start()

            # Wait until server starts
            if not server_ready.wait(timeout=5):
                raise TimeoutError(
                    "TLS server did not start."
                )

            # If server failed
            if "error" in server_result:
                raise Exception(
                    "TLS Server Error: "
                    + server_result["error"]
                )

            main_area.after(
                0,
                lambda: update_output(
                    "=== TLS SERVER ===\n\n"
                    "🔐 CryptoVault TLS Server started\n"
                    f"🌐 Listening on {HOST}:{PORT}\n\n"
                )
            )

            # -----------------------------------------
            # TLS CLIENT
            # -----------------------------------------

            client_context = ssl.create_default_context()

            # Our certificate is for demonstration
            # and is not trusted by the public CA system.
            client_context.check_hostname = False
            client_context.verify_mode = ssl.CERT_NONE

            with socket.create_connection(
                (HOST, PORT),
                timeout=5
            ) as sock:

                with client_context.wrap_socket(
                    sock,
                    server_hostname=HOST
                ) as tls_client:

                    tls_version = tls_client.version()

                    main_area.after(
                        0,
                        lambda: update_output(
                            "=== TLS CLIENT ===\n\n"
                            "🔐 Connected to CryptoVault TLS Server\n"
                            f"🌐 Server: {HOST}:{PORT}\n"
                            f"🔒 TLS Version: {tls_version}\n\n"
                        )
                    )

                    # Send encrypted message
                    tls_client.sendall(
                        b"Hello CryptoVault"
                    )

                    main_area.after(
                        0,
                        lambda: update_output(
                            "📤 Client sent:\n"
                            "Hello CryptoVault\n\n"
                        )
                    )

                    # Receive server response
                    response = tls_client.recv(1024)

                    response_text = response.decode()

                    main_area.after(
                        0,
                        lambda: update_output(
                            "📩 Server response:\n"
                            f"{response_text}\n\n"
                        )
                    )

            # -----------------------------------------
            # WAIT FOR SERVER THREAD
            # -----------------------------------------

            server_thread.join(timeout=3)

            server_version = server_result.get(
                "version",
                "Unknown"
            )

            main_area.after(
                0,
                lambda: update_output(
                    "=== TLS CONNECTION DETAILS ===\n\n"
                    f"🔒 TLS Version: {server_version}\n"
                    "🔐 Secure client-server channel established\n"
                    "✅ Data was transmitted through TLS\n\n"
                    "TLS demonstration completed successfully."
                )
            )

            main_area.after(
                0,
                lambda: update_status(
                    "🟢 TLS Demo: Completed",
                    PURPLE
                )
            )

        except Exception as error:

            error_message = str(error)

            main_area.after(
                0,
                lambda: update_status(
                    "🔴 TLS Demo: Failed",
                    "red"
                )
            )

            main_area.after(
                0,
                lambda: update_output(
                    "=== TLS ERROR ===\n\n"
                    f"{error_message}\n"
                )
            )

    # -----------------------------
    # START BUTTON
    # -----------------------------

    tk.Button(
        main_area,
        text="🌐  Start TLS Demo",
        command=lambda: threading.Thread(
            target=run_tls,
            daemon=True
        ).start(),
        bg=PURPLE,
        fg="white",
        activebackground=PURPLE_DARK,
        activeforeground="white",
        relief="flat",
        padx=30,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    ).pack(pady=10)

# =========================
# Dashboard
# =========================
def show_dashboard():
    clear_main()

    # Welcome
    tk.Label(
        main_area,
        text="Welcome to CryptoVault",
        bg=BG,
        fg=TEXT,
        font=("Arial", 28, "bold")
    ).pack(pady=(45, 5))

    tk.Label(
        main_area,
        text="Encrypt • Hash • Verify • Secure",
        bg=BG,
        fg=PURPLE,
        font=("Arial", 14, "bold")
    ).pack(pady=(0, 15))

    # Introduction
    intro = tk.Label(
        main_area,
        text=(
            "CryptoVault is a Python-based cybersecurity toolkit "
            "designed to demonstrate practical cryptographic concepts "
            "such as encryption, hashing, digital certificates and TLS."
        ),
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 11),
        wraplength=750,
        justify="center"
    )
    intro.pack(pady=(0, 30))

    # Section title
    tk.Label(
        main_area,
        text="What CryptoVault Does",
        bg=BG,
        fg=TEXT,
        font=("Arial", 18, "bold")
    ).pack(pady=(0, 15))

    # Feature card area
    card_frame = tk.Frame(
        main_area,
        bg=BG
    )
    card_frame.pack(fill="x", padx=45)

    features = [
        ("🔐", "Encryption", "Protects data by converting it into unreadable form."),
        ("#", "Hashing", "Creates a unique fingerprint for data."),
        ("✅", "Hash Verification", "Checks whether data has been modified."),
        ("🔑", "Key Management", "Generates and manages cryptographic keys."),
        ("📜", "PKI / Certificates", "Demonstrates digital identity and certificate trust."),
        ("🌐", "TLS", "Demonstrates secure communication between systems.")
    ]

    for i, (icon, title, description) in enumerate(features):
        row = i // 2
        column = i % 2

        card = tk.Frame(
            card_frame,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.grid(
            row=row,
            column=column,
            padx=8,
            pady=8,
            sticky="nsew"
        )

        tk.Label(
            card,
            text=f"{icon}  {title}",
            bg=CARD,
            fg=TEXT,
            font=("Arial", 12, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            padx=15,
            pady=(12, 5)
        )

        tk.Label(
            card,
            text=description,
            bg=CARD,
            fg=TEXT_SECONDARY,
            font=("Arial", 9),
            wraplength=320,
            justify="left",
            anchor="w"
        ).pack(
            fill="x",
            padx=15,
            pady=(0, 12)
        )

    card_frame.columnconfigure(0, weight=1)
    card_frame.columnconfigure(1, weight=1)

    # About Me
    tk.Label(
        main_area,
        text="Developed by Shaan Memon",
        bg=BG,
        fg=TEXT,
        font=("Arial", 13, "bold")
    ).pack(pady=(25, 3))

    tk.Label(
        main_area,
        text="Turning Cryptographic Concepts into Practice",
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 9)
    ).pack()


# =========================
# Other Pages
# =========================
def show_page(title, description):
    clear_main()

    tk.Label(
        main_area,
        text=title,
        bg=BG,
        fg=TEXT,
        font=("Arial", 26, "bold")
    ).pack(pady=(80, 15))

    tk.Label(
        main_area,
        text=description,
        bg=BG,
        fg=TEXT_SECONDARY,
        font=("Arial", 12)
    ).pack()


# =========================
# Navigation Buttons
# =========================
create_nav_button(
    "🏠  Dashboard",
    show_dashboard
)

create_nav_button(
    "🔐  Encryption / Decryption",
    show_encryption
    )


create_nav_button(
    "#  Hashing",
    show_hashing
)


create_nav_button(
    "✅  Hash Verification",
    show_hash_verification
)

create_nav_button(
    "🔑  Key Management",
   show_key_management
)

create_nav_button(
    "📜  PKI / Certificates",
    show_pki
)

create_nav_button(
    "🌐  TLS",
    show_tls
)


# =========================
# Start
# =========================
show_dashboard()

root.mainloop()
