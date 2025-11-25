import os
import requests
import zipfile
import io
import shutil
import platform

# Constants
BIN_DIR = os.path.join(os.getcwd(), 'bin')
ADB_URL_WIN = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
GNIREHTET_URL = "https://github.com/Genymobile/gnirehtet/releases/download/v2.5.1/gnirehtet-java-v2.5.1.zip"

def check_dependencies():
    """Checks if ADB and Gnirehtet are installed in the bin directory."""
    if not os.path.exists(BIN_DIR):
        os.makedirs(BIN_DIR)

    adb_path = os.path.join(BIN_DIR, 'platform-tools', 'adb.exe')
    gnirehtet_path = os.path.join(BIN_DIR, 'gnirehtet-java', 'gnirehtet.jar') # Check for jar file as we use java version usually or the wrapper script

    # Gnirehtet zip contains a folder 'gnirehtet-java-v2.5.1' usually, let's verify extraction structure later.
    # Actually, let's look for the executable wrapper or jar.
    # The windows release of gnirehtet (rust version) is a single exe, but the java version is a zip.
    # The user prompt mentioned "Gnirehtet for Android" which usually implies the Java one or Rust one.
    # Rust version is easier as it doesn't require Java installed on PC, but the plan mentioned Java.
    # Let's stick to the plan but maybe the Rust version is better?
    # Wait, the plan said "This application relies on Gnirehtet (Java version)".
    # Actually, the Rust version is the standard now for desktop. "gnirehtet-run.cmd" is in the Java version.
    # Let's use the Rust version for Windows if possible as it's self-contained?
    # No, the Rust version is 'gnirehtet-run.exe' (compiled).
    # Let's check the URL I put in constants. It is the Java version.
    # Let's switch to the Rust version for Windows which is simpler (no Java requirement on PC).
    # URL: https://github.com/Genymobile/gnirehtet/releases/download/v2.5.1/gnirehtet-rust-win64-v2.5.1.zip
    
    # REVISION: Using Rust version for Windows to avoid Java dependency on PC.
    # This makes it much easier for the user.
    
    return os.path.exists(adb_path) and os.path.exists(os.path.join(BIN_DIR, 'gnirehtet.exe'))

def download_file(url, dest_folder):
    print(f"Downloading {url}...")
    response = requests.get(url)
    response.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(response.content)) as z:
        z.extractall(dest_folder)
    print("Download and extraction complete.")

def install_dependencies(status_callback=None):
    if not os.path.exists(BIN_DIR):
        os.makedirs(BIN_DIR)

    # ADB
    adb_path = os.path.join(BIN_DIR, 'platform-tools', 'adb.exe')
    if not os.path.exists(adb_path):
        if status_callback: status_callback("Downloading ADB...")
        download_file(ADB_URL_WIN, BIN_DIR)
    
    # Gnirehtet (Rust version for Windows)
    gnirehtet_exe = os.path.join(BIN_DIR, 'gnirehtet.exe')
    if not os.path.exists(gnirehtet_exe):
        if status_callback: status_callback("Downloading Gnirehtet...")
        # Rust version URL
        rust_url = "https://github.com/Genymobile/gnirehtet/releases/download/v2.5.1/gnirehtet-rust-win64-v2.5.1.zip"
        download_file(rust_url, BIN_DIR)
        
        # Move files from extracted folder to bin root for easier access
        # The zip extracts to 'gnirehtet-rust-win64' (without version in some cases) or with version
        # Let's try to find the directory
        extracted_name = 'gnirehtet-rust-win64'
        extracted_folder = os.path.join(BIN_DIR, extracted_name)
        
        # Fallback if it has version
        if not os.path.exists(extracted_folder):
             extracted_folder = os.path.join(BIN_DIR, 'gnirehtet-rust-win64-v2.5.1')

        if os.path.exists(extracted_folder):
            for file in os.listdir(extracted_folder):
                shutil.move(os.path.join(extracted_folder, file), BIN_DIR)
            os.rmdir(extracted_folder)

    if status_callback: status_callback("Dependencies ready.")

def get_adb_path():
    return os.path.join(BIN_DIR, 'platform-tools', 'adb.exe')

def get_gnirehtet_path():
    return os.path.join(BIN_DIR, 'gnirehtet.exe')
