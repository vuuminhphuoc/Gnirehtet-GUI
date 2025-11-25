# USB Network Share (Gnirehtet GUI)

A simple Python GUI wrapper for [Gnirehtet](https://github.com/Genymobile/gnirehtet), allowing Android devices to share PC internet connection via USB (Reverse Tethering).

![Screenshot](https://i.imgur.com/example.png)

## Features
- **Auto-setup**: Automatically downloads ADB and Gnirehtet tools.
- **Easy Interface**: Simple Start/Stop button.
- **No Root Required**: Works on standard Android devices.

## Requirements
- Windows 10/11
- Python 3.x (if running from source)
- Android Device with **USB Debugging** enabled.

## Installation & Usage

1.  Clone the repository:
    ```bash
    git clone https://github.com/vuuminhphuoc/Gnirehtet-GUI.git
    cd Gnirehtet-GUI
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the app:
    ```bash
    python main.py
    ```
    *(Or use `run.bat`)*

4.  Connect your phone via USB.
5.  Click **"Install/Check Dependencies"**.
6.  Click **"Start Sharing"**.
7.  Accept the VPN request on your phone.

## Troubleshooting / Khắc phục lỗi

### 1. Xiaomi / Redmi / Poco
If you see "Permission Denial" or "SecurityException":
- Go to **Settings > Developer Options**.
- Enable **USB debugging (Security settings)** / **Gỡ lỗi USB (Cài đặt bảo mật)**.
- *Note: You must insert a SIM card and sign in to Mi Account to enable this.*

### 2. Realme / Oppo (ColorOS)
If the app fails to start or shows permission errors:
- Go to **Settings > Developer Options**.
- Scroll to the bottom.
- Enable **Disable Permission Monitoring** / **Tắt giám sát cho phép**.
- Enable **Allow ADB control** (if available).

### 3. "No device found"
- Check your USB cable.
- Re-enable USB Debugging.
- Install proper drivers for your phone.

## Credits
- [Gnirehtet](https://github.com/Genymobile/gnirehtet) by Genymobile.
