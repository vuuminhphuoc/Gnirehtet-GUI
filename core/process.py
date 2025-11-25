import subprocess
import threading
import time
import os
from .downloader import get_adb_path, get_gnirehtet_path

class GnirehtetManager:
    def __init__(self, log_callback=None):
        self.process = None
        self.log_callback = log_callback
        self.running = False

    def log(self, message):
        if self.log_callback:
            self.log_callback(message)
        else:
            print(message)

    def check_device(self):
        """Checks if an Android device is connected and authorized."""
        adb = get_adb_path()
        try:
            result = subprocess.run([adb, 'devices'], capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
            output = result.stdout.strip().split('\n')
            # Output format:
            # List of devices attached
            # <serial>    device
            
            devices = []
            for line in output[1:]:
                if line.strip():
                    parts = line.split()
                    if len(parts) >= 2 and parts[1] == 'device':
                        devices.append(parts[0])
            
            return devices
        except Exception as e:
            self.log(f"Error checking devices: {e}")
            return []

    def start(self):
        if self.running:
            self.log("Gnirehtet is already running.")
            return

        gnirehtet = get_gnirehtet_path()
        adb = get_adb_path()
        
        # Ensure ADB is running
        subprocess.run([adb, 'start-server'], creationflags=subprocess.CREATE_NO_WINDOW)

        cmd = [gnirehtet, 'run']
        self.log(f"Starting Gnirehtet: {' '.join(cmd)}")

        # Add ADB path to environment variables for the subprocess
        env = os.environ.copy()
        adb_dir = os.path.dirname(adb)
        env["PATH"] = adb_dir + os.pathsep + env["PATH"]

        try:
            gnirehtet_dir = os.path.dirname(gnirehtet)
            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                creationflags=subprocess.CREATE_NO_WINDOW,
                env=env,
                cwd=gnirehtet_dir
            )
            self.running = True
            
            # Start a thread to read output
            threading.Thread(target=self._read_output, args=(self.process.stdout,), daemon=True).start()
            threading.Thread(target=self._read_output, args=(self.process.stderr,), daemon=True).start()
            
        except Exception as e:
            self.log(f"Failed to start Gnirehtet: {e}")
            self.running = False

    def stop(self):
        if self.process and self.running:
            self.log("Stopping Gnirehtet...")
            self.process.terminate()
            self.process = None
            self.running = False
            self.log("Gnirehtet stopped.")

    def _read_output(self, pipe):
        for line in iter(pipe.readline, ''):
            if line:
                self.log(line.strip())
                if "Permission Denial" in line and "SecurityException" in line:
                    self.log(">>> LỖI QUYỀN HẠN PHÁT HIỆN! <<<")
                    self.log("1. Xiaomi/Poco: Bật 'USB debugging (Security settings)'.")
                    self.log("2. Realme/Oppo: Bật 'Disable Permission Monitoring' (Tắt giám sát cho phép) ở cuối Developer Options.")
                    self.log("   Hoặc bật 'Allow ADB control' nếu có.")
            else:
                break
