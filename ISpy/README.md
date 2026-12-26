# iSpy – Network Port Scanner

## Overview

iSpy is a Python-based GUI Network Port Scanner developed as part of the LabMentix Cybersecurity Training Program.

The application scans a target IP address to identify open ports and their associated services. It provides two scanning modes: Priority Scan for commonly used ports and Detailed Scan for scanning ports from 1 to 1024.

The application uses Python socket programming and multithreading, with a graphical interface developed using CustomTkinter.

## Features

- **Priority Scan:** Scans 15 commonly used ports.
- **Detailed Scan:** Scans ports 1–1024.
- **TCP Port Scanning:** Checks port availability through TCP connection attempts.
- **Multithreading:** Uses ThreadPoolExecutor with 100 worker threads.
- **Graphical Interface:** Provides a simple interface for entering target IP addresses and starting scans.
- **Scan Results:** Displays open ports, associated services, timestamps, and scan statistics.
- **Standalone Application:** Packaged as a Windows executable using PyInstaller.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Socket Library | TCP port scanning |
| CustomTkinter | GUI development |
| concurrent.futures | Multithreading |
| PyInstaller | Executable packaging |
| Visual Studio Code | Development environment |

## How It Works

1. Enter the target IP address.
2. Select Priority Scan or Detailed Scan.
3. The application attempts TCP connections to the selected ports.
4. Open ports and their associated service names are identified.
5. The results and scan statistics are displayed through the GUI.

## Testing

The application was tested on a Windows 11 system using a local test environment with a custom HTTP server running on port 80.

The testing demonstrated:
- Detection of an active HTTP service.
- Identification of open ports during scanning.
- Display of scan statistics and timestamps.
- Faster detailed scanning through multithreading.

## Repository Structure

- `Source-Code/` – Python source code.
- `Application/` – Packaged Windows executable.
- `Documentation/` – Detailed project report.
- `Visual Demonstration/` – Demonstration.

## Running the Application

Download `iSpy.exe` from the `Application` folder and run it on a compatible Windows system.

## Future Improvements

- Service version detection
- Banner grabbing
- Custom port selection
- CSV/PDF scan report generation
- Service fingerprinting

## Disclaimer

This project was developed for educational purposes and authorized network testing. Only scan systems for which you have permission.
