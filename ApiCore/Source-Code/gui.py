import os
import glob
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

from engine import run_scan
from report import generate_report


# =====================================================
# Window
# =====================================================

root = tk.Tk()

root.title("ApiCore")

root.geometry("1050x800")

root.minsize(900,700)

root.configure(bg="#1E1E2F")


# =====================================================
# Scrollable Page
# =====================================================

canvas = tk.Canvas(
    root,
    bg="#1E1E2F",
    highlightthickness=0
)

scrollbar = ttk.Scrollbar(
    root,
    orient="vertical",
    command=canvas.yview
)

scrollable_frame = tk.Frame(
    canvas,
    bg="#1E1E2F"
)

scrollable_frame.bind(

    "<Configure>",

    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )

)

canvas_window = canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="n"
)

def resize_frame(event):
    canvas.itemconfig(canvas_window, width=event.width)

canvas.bind("<Configure>", resize_frame)

def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)


# =====================================================
# Header
# =====================================================

# =====================================================
# Header
# =====================================================

header_frame = tk.Frame(
    scrollable_frame,
    bg="#1E1E2F"
)

header_frame.pack(fill="x", pady=(20,10))


# Left spacer

left_frame = tk.Frame(
    header_frame,
    bg="#1E1E2F",
    width=150
)

left_frame.pack(side="left")


# Center Title

center_frame = tk.Frame(
    header_frame,
    bg="#1E1E2F"
)

center_frame.pack(side="left", expand=True)


title = tk.Label(

    center_frame,

    text="       ApiCore",

    font=("Segoe UI",30,"bold"),

    bg="#1E1E2F",

    fg="#00BFFF"

)

title.pack()


subtitle = tk.Label(

    center_frame,

    text="            API Security Analysis Platform",

    font=("Segoe UI",14),

    bg="#1E1E2F",

    fg="white"

)

subtitle.pack()


# Right Side

developer = tk.Label(

    header_frame,

    text="ApiCore v1.0\nDeveloped by Shaan Memon",

    justify="right",

    font=("Segoe UI",9),

    bg="#1E1E2F",

    fg="lightgray"

)

developer.pack(
    side="right",
    padx=25,
    anchor="ne"
)


# =====================================================
# Target URL
# =====================================================

url_label = tk.Label(

    scrollable_frame,

    text="Target API URL",

    font=("Segoe UI",12,"bold"),

    bg="#1E1E2F",

    fg="white"

)

url_label.pack()


url_entry = tk.Entry(

    scrollable_frame,

    width=60,

    font=("Segoe UI",12)

)

url_entry.pack(
    pady=10
)
url_entry.pack(
    pady=10
)

# =====================================================
# Scan Button
# =====================================================

def scan_api():

    global scan_results

    url = url_entry.get().strip()

    if url == "":
        messagebox.showerror(
            "Error",
            "Please enter an API URL."
        )
        return

    result_box.delete("1.0", tk.END)

    result_box.insert(tk.END, "Starting API Security Assessment...\n\n")

    root.update()

    scan_results = run_scan(url)

    if scan_results is None:

        messagebox.showerror(
            "Connection Failed",
            "Unable to connect to the target API."
        )

        return

    result_box.insert(tk.END,"✔ Connectivity\n")
    result_box.insert(tk.END,"✔ Authentication Analysis\n")
    result_box.insert(tk.END,"✔ Security Headers Analysis\n")
    result_box.insert(tk.END,"✔ HTTP Methods Analysis\n")
    result_box.insert(tk.END,"✔ CORS Analysis\n")
    result_box.insert(tk.END,"✔ Rate Limiting Analysis\n")
    result_box.insert(tk.END,"✔ Information Disclosure Analysis\n")
    result_box.insert(tk.END,"✔ BOLA Analysis\n")
    result_box.insert(tk.END,"✔ Mass Assignment Analysis\n\n")

    result_box.insert(
        tk.END,
        "Security Assessment Completed Successfully.\n\n"
    )

    result_box.insert(
        tk.END,
        f"Overall Risk : {scan_results['risk']['risk']}\n"
    )

    result_box.insert(
        tk.END,
        f"Estimated CVSS : {scan_results['risk']['cvss']}/10\n"
    )

    result_box.insert(
        tk.END,
        f"Risk Score : {scan_results['risk']['score']}\n"
    )

    risk_label.config(
        text=f"🛡 Overall Risk : {scan_results['risk']['risk']}"
    )

    cvss_label.config(
        text=f"📊 Estimated CVSS : {scan_results['risk']['cvss']}/10"
    )

    generate_button.config(
        state="normal"
    )


scan_button = tk.Button(
    scrollable_frame,
    text="Scan API",
    width=20,
    font=("Segoe UI",12,"bold"),
    bg="#007ACC",
    fg="white",
    pady=8,
    command= scan_api
)
scan_button.pack(pady=15)


# =====================================================
# Results
# =====================================================

results_frame = tk.LabelFrame(

    scrollable_frame,

    text=" Security Assessment Results ",

    font=("Segoe UI",11,"bold"),

    bg="#1E1E2F",

    fg="white",

    padx=10,

    pady=10

)

results_frame.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=20
)


result_box = scrolledtext.ScrolledText(

    results_frame,

    width=110,

    height=16,

    font=("Consolas",10),

    bg="#25253A",

    fg="white",

    insertbackground="white",

    wrap=tk.WORD

)

result_box.pack(
    fill="both",
    expand=True
)


# =====================================================
# Overall Risk
# =====================================================

info_frame = tk.Frame(

    scrollable_frame,

    bg="#1E1E2F"

)

info_frame.pack(
    fill="x",
    padx=30,
    pady=15
)


risk_label = tk.Label(

    info_frame,

    text="🛡 Overall Risk : --",

    font=("Segoe UI",12,"bold"),

    bg="#1E1E2F",

    fg="white"

)

risk_label.pack(
    side="left"
)


cvss_label = tk.Label(

    info_frame,

    text="📊 Estimated CVSS : --",

    font=("Segoe UI",12,"bold"),

    bg="#1E1E2F",

    fg="white"

)

cvss_label.pack(
    side="right",
    padx=(0, 40)
)


# =====================================================
# Generate Report Function
# =====================================================

def generate_pdf():

    global scan_results

    if scan_results is None:
        messagebox.showerror(
            "Error",
            "Please run a scan first."
        )
        return

    try:

        # Generate PDF Report
        generate_report(

            url_entry.get(),

            scan_results["connectivity"],
            scan_results["headers"],
            scan_results["authentication"],
            scan_results["methods"],
            scan_results["cors"],
            scan_results["rate"],
            scan_results["information"],
            scan_results["bola"],
            scan_results["mass"],
            scan_results["risk"]

        )

        # Open the latest generated report automatically
        latest_pdf = max(
            glob.glob("API_Report_*.pdf"),
            key=os.path.getctime
        )

        os.startfile(latest_pdf)

        messagebox.showinfo(
            "Success",
            "API Security Assessment Report generated successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"Failed to generate report.\n\n{e}"
        )


# =====================================================
# Generate Report Button
# =====================================================

generate_button = tk.Button(

    scrollable_frame,

    text="Generate Report",

    width=18,

    font=("Segoe UI",12,"bold"),

    bg="#28A745",

    fg="white",

    pady=10,

    command=generate_pdf,

    state="disabled"

)

generate_button.pack(pady=20)


# =====================================================
# Global Variable
# =====================================================

scan_results = None

root.mainloop()
