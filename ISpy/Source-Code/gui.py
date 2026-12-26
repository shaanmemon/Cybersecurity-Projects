import customtkinter as ctk
import scanner 
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("iSpy v1.0 - Network Port Scanner")
app.state("zoomed")
app.after(100, lambda: app.state("zoomed"))
app.configure(fg_color="#050505")

# ===== WIDGETS =====
ip_entry = None
results_box = None
status_label = None
progress = None

def priority_scan():

    results_box.delete("1.0", "end")

    status_label.configure(
        text="● SCANNING",
        text_color="yellow"
    )
    app.update_idletasks()
    progress.set(0)

    target = ip_entry.get()

    start_timestamp = datetime.now()
    ports, scan_time, total_ports, closed_ports = scanner.priority_scan(target)
    end_timestamp = datetime.now()

    results_box.insert("end", "=== PRIORITY SCAN ===\n\n")
    results_box.insert("end", f"Target IP: {target}\n\n")
    results_box.insert(
        "end",
        f"Scan Started : {start_timestamp.strftime('%d-%m-%Y %H:%M:%S')}\n"
    )

    results_box.insert(
        "end",
        f"Scan Ended   : {end_timestamp.strftime('%d-%m-%Y %H:%M:%S')}\n\n"
    )

    results_box.insert(
        "end",
        f"Total Ports Scanned : {total_ports}\n"
    )

    results_box.insert(
        "end",
        f"Open Ports Found    : {len(ports)}\n"
    )

    results_box.insert(
        "end",
        f"Closed Ports        : {closed_ports}\n\n"
    )

    if len(ports) > 0:

        results_box.insert(
            "end",
            f"Open Ports Found: {len(ports)}\n\n"
        )

        for port, service in ports:

            results_box.insert(
                "end",
                f"Port {port} OPEN - {service}\n"
            )

            description = scanner.priority_descriptions.get(
                port,
                "No description available."
            )

            results_box.insert(
                "end",
                f"Description: {description}\n\n"
            )

    else:

        results_box.insert(
            "end",
            "No Open Ports Found.\n"
        )

    results_box.insert(
        "end",
        f"\nScan Time: {scan_time} seconds"
    )

    progress.set(1)

    status_label.configure(
        text="● COMPLETE",
        text_color="#00ff41"
    )
   
def detailed_scan():

    results_box.delete("1.0", "end")

    status_label.configure(
        text="● SCANNING",
        text_color="yellow"
    )
    app.update_idletasks()
    progress.set(0)

    target = ip_entry.get()

    start_timestamp = datetime.now()
    ports, scan_time, total_ports, closed_ports = scanner.detailed_scan(target)
    end_timestamp = datetime.now()

    results_box.insert("end", "=== DETAILED SCAN ===\n\n")
    results_box.insert("end", f"Target IP: {target}\n\n")
    results_box.insert(
        "end",
        f"Scan Started : {start_timestamp.strftime('%d-%m-%Y %H:%M:%S')}\n"
    )

    results_box.insert(
        "end",
        f"Scan Ended   : {end_timestamp.strftime('%d-%m-%Y %H:%M:%S')}\n\n"
    )

    results_box.insert(
        "end",
        f"Total Ports Scanned : {total_ports}\n"
    )

    results_box.insert(
        "end",
        f"Open Ports Found    : {len(ports)}\n"
    )

    results_box.insert(
        "end",
        f"Closed Ports        : {closed_ports}\n\n"
    )

    if len(ports) > 0:

        results_box.insert(
            "end",
            f"Open Ports Found: {len(ports)}\n\n"
        )

        for port, service in ports:

            results_box.insert(
                "end",
                f"Port {port} OPEN - {service}\n"
            )

    else:

        results_box.insert(
            "end",
            "No Open Ports Found.\n"
        )

    results_box.insert(
        "end",
        f"\nScan Time: {scan_time} seconds"
    )

    progress.set(1)

    status_label.configure(
        text="● COMPLETE",
        text_color="#00ff41"
    )
    
app = ctk.CTk()
app.title("iSpy v1.0 - Network Port Scanner")
app.geometry("1400x1000")
app.configure(fg_color="#050505")

version_label = ctk.CTkLabel(
    app,
    text="root@Shaan:iSpy v1.0",
    font=("Consolas", 12),
    text_color="#808080"
)

version_label.place(
    relx=0.98,
    rely=0.02,
    anchor="ne"
)


# ===== HEADER =====

header_frame = ctk.CTkFrame(app, fg_color="transparent")
header_frame.pack(pady=(0, 0))

logo = ctk.CTkLabel(
    header_frame,
    text="iSpy👁",
    text_color="#00ff41",
    font=("Consolas", 70, "bold")
)
logo.pack(side="left", padx=5)

subtitle = ctk.CTkLabel(
    app,
    text="NETWORK PORT SCANNER",
    font=("Consolas", 13)
)
subtitle.pack(pady=(0, 5))


# ===== TARGET IP =====

ip_label = ctk.CTkLabel(
    app,
    text="Target IP Address",
    text_color="#ff3131",
    font=("Consolas", 16, "bold")
)
ip_label.pack()

ip_entry = ctk.CTkEntry(
    app,
    width=900,
    height=30,
    placeholder_text="Enter Target IP"
)
ip_entry.pack(pady=5)


# ===== BUTTONS =====

button_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)
button_frame.pack(pady=1)

priority_button = ctk.CTkButton(
    button_frame,
    text="PRIORITY SCAN",
    width=220,
    height=42,
    fg_color="#ffd300",
    hover_color="#ffd300",
    text_color="#000000",
    font=("Consolas", 15, "bold"),
    command=priority_scan
)
priority_button.grid(row=0, column=0, padx=20)

detailed_button = ctk.CTkButton(
    button_frame,
    text="DETAILED SCAN",
    width=220,
    height=42,
    fg_color="#008cff",
    hover_color="#008cff",
    text_color="#000000",
    font=("Consolas", 15, "bold"),
    command=detailed_scan
)
detailed_button.grid(row=0, column=1, padx=20)


# ===== STATUS =====

status_label = ctk.CTkLabel(
    app,
    text="● READY",
    text_color="#00ff41",
    font=("Consolas", 16, "bold")
)
status_label.pack(pady=3)


# ===== PROGRESS =====

progress = ctk.CTkProgressBar(
    app,
    width=1200,
    height=10
)
progress.pack(pady=5)

progress.set(0)


# ===== RESULTS TITLE =====

results_label = ctk.CTkLabel(
    app,
    text="SCAN RESULTS",
    font=("Consolas", 22, "bold")
)
results_label.pack(pady=(2, 1))


# ===== RESULTS BOX =====

results_box = ctk.CTkTextbox(
    app,
    fg_color="#000000",
    border_color="#00ff41",
    border_width=2,
    font=("Consolas", 16)
)

results_box.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 5)
)

app.mainloop()
