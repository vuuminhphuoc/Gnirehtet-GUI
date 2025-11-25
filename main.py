import customtkinter as ctk
import threading
import sys
import os
from core.downloader import install_dependencies, check_dependencies
from core.process import GnirehtetManager

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Android USB Network Share")
        self.geometry("600x450")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.manager = GnirehtetManager(log_callback=self.log_message)

        # Header
        self.header_frame = ctk.CTkFrame(self)
        self.header_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.header_label = ctk.CTkLabel(self.header_frame, text="USB Network Share (Gnirehtet)", font=ctk.CTkFont(size=20, weight="bold"))
        self.header_label.pack(pady=10)

        # Controls
        self.control_frame = ctk.CTkFrame(self)
        self.control_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        
        self.status_label = ctk.CTkLabel(self.control_frame, text="Status: Ready", text_color="gray")
        self.status_label.pack(pady=5)

        self.install_btn = ctk.CTkButton(self.control_frame, text="Install/Check Dependencies", command=self.run_install)
        self.install_btn.pack(pady=5)

        self.start_btn = ctk.CTkButton(self.control_frame, text="Start Sharing", command=self.toggle_sharing, state="disabled", fg_color="green", hover_color="darkgreen")
        self.start_btn.pack(pady=5)

        # Log Area
        self.log_textbox = ctk.CTkTextbox(self, width=500, height=200)
        self.log_textbox.grid(row=2, column=0, padx=20, pady=20, sticky="nsew")
        self.log_textbox.configure(state="disabled")

        # Initial Check
        self.check_initial_state()

    def log_message(self, message):
        self.log_textbox.configure(state="normal")
        self.log_textbox.insert("end", message + "\n")
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")

    def check_initial_state(self):
        if check_dependencies():
            self.status_label.configure(text="Status: Dependencies Found", text_color="green")
            self.install_btn.configure(text="Re-check Dependencies")
            self.start_btn.configure(state="normal")
            self.check_device_connection()
        else:
            self.status_label.configure(text="Status: Dependencies Missing", text_color="orange")
            self.start_btn.configure(state="disabled")

    def run_install(self):
        self.install_btn.configure(state="disabled")
        self.status_label.configure(text="Status: Installing...", text_color="yellow")
        threading.Thread(target=self._install_thread, daemon=True).start()

    def _install_thread(self):
        try:
            install_dependencies(status_callback=self.log_message)
            self.after(0, self.check_initial_state)
            self.after(0, lambda: self.install_btn.configure(state="normal"))
        except Exception as e:
            self.after(0, lambda: self.log_message(f"Error: {e}"))
            self.after(0, lambda: self.install_btn.configure(state="normal"))

    def check_device_connection(self):
        devices = self.manager.check_device()
        if devices:
            self.log_message(f"Device found: {devices[0]}")
            self.status_label.configure(text=f"Status: Ready ({len(devices)} device(s))", text_color="green")
        else:
            self.log_message("No device found. Please connect via USB and enable Debugging.")
            self.status_label.configure(text="Status: No Device", text_color="orange")

    def toggle_sharing(self):
        if not self.manager.running:
            # Start
            devices = self.manager.check_device()
            if not devices:
                self.log_message("Cannot start: No device connected.")
                return
            
            self.manager.start()
            self.start_btn.configure(text="Stop Sharing", fg_color="red", hover_color="darkred")
            self.status_label.configure(text="Status: Running", text_color="green")
        else:
            # Stop
            self.manager.stop()
            self.start_btn.configure(text="Start Sharing", fg_color="green", hover_color="darkgreen")
            self.status_label.configure(text="Status: Stopped", text_color="gray")

    def on_closing(self):
        if self.manager.running:
            self.manager.stop()
        self.destroy()

if __name__ == "__main__":
    app = App()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()
