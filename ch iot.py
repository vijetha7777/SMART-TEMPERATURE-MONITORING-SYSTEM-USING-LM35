import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

class LM35ProjectDemo:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Temperature Monitoring System (LM35)")
        self.root.geometry("1000x650")
        self.root.configure(bg="#0f172a")

        self.reading_no = 0
        self.running = False

        # ===============================
        # HEADER
        # ===============================
        header = tk.Label(root,
                          text="SMART TEMPERATURE MONITORING SYSTEM USING LM35",
                          font=("Helvetica", 20, "bold"),
                          bg="#0f172a",
                          fg="white")
        header.pack(pady=10)

        # ===============================
        # LIVE CLOCK
        # ===============================
        self.clock_label = tk.Label(root,
                                    font=("Helvetica", 14),
                                    bg="#0f172a",
                                    fg="#38bdf8")
        self.clock_label.pack()
        self.update_clock()

        # ===============================
        # STATUS PANEL
        # ===============================
        status_frame = tk.Frame(root, bg="#1e293b", bd=2, relief="ridge")
        status_frame.pack(pady=15, ipadx=20, ipady=10)

        self.temp_display = tk.Label(status_frame,
                                     text="Temperature: -- °C",
                                     font=("Helvetica", 18, "bold"),
                                     bg="#1e293b",
                                     fg="#facc15")
        self.temp_display.pack()

        self.status_display = tk.Label(status_frame,
                                       text="System Idle",
                                       font=("Helvetica", 16),
                                       bg="#1e293b",
                                       fg="#22c55e")
        self.status_display.pack(pady=5)

        # ===============================
        # TABLE SECTION
        # ===============================
        table_frame = tk.Frame(root)
        table_frame.pack(pady=20)

        columns = ("Reading", "Voltage (V)", "Temperature (°C)", "Condition")

        self.tree = ttk.Treeview(table_frame,
                                 columns=columns,
                                 show="headings",
                                 height=12)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame,
                                  orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        self.tree.pack(side="left")
        scrollbar.pack(side="right", fill="y")

        # Row color styles
        self.tree.tag_configure("normal", background="#dcfce7")
        self.tree.tag_configure("warning", background="#fef9c3")
        self.tree.tag_configure("critical", background="#fecaca")

        # ===============================
        # BUTTON SECTION
        # ===============================
        button_frame = tk.Frame(root, bg="#0f172a")
        button_frame.pack(pady=15)

        tk.Button(button_frame, text="▶ Start Monitoring",
                  command=self.start_monitoring,
                  bg="#22c55e", fg="white",
                  font=("Helvetica", 12, "bold")).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="⏹ Stop",
                  command=self.stop_monitoring,
                  bg="#ef4444", fg="white",
                  font=("Helvetica", 12)).grid(row=0, column=1, padx=10)

        tk.Button(button_frame, text="🗑 Clear Table",
                  command=self.clear_table,
                  bg="#3b82f6", fg="white",
                  font=("Helvetica", 12)).grid(row=0, column=2, padx=10)

    # ===============================
    # CLOCK FUNCTION
    # ===============================
    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.clock_label.config(text=f"Live Time: {current_time}")
        self.root.after(1000, self.update_clock)

    # ===============================
    # START / STOP
    # ===============================
    def start_monitoring(self):
        self.running = True
        self.generate_data()

    def stop_monitoring(self):
        self.running = False
        self.status_display.config(text="Monitoring Stopped", fg="#f87171")

    # ===============================
    # GENERATE SENSOR DATA
    # ===============================
    def generate_data(self):
        if not self.running:
            return

        self.reading_no += 1

        temperature = random.uniform(15, 100)
        voltage = temperature * 0.01

        if temperature < 40:
            condition = "Normal"
            tag = "normal"
            color = "#22c55e"
        elif temperature < 70:
            condition = "Warning"
            tag = "warning"
            color = "#eab308"
        else:
            condition = "Critical"
            tag = "critical"
            color = "#ef4444"

        self.temp_display.config(
            text=f"Temperature: {temperature:.2f} °C"
        )
        self.status_display.config(
            text=f"Status: {condition}",
            fg=color
        )

        self.tree.insert("",
                         "end",
                         values=(self.reading_no,
                                 f"{voltage:.3f}",
                                 f"{temperature:.2f}",
                                 condition),
                         tags=(tag,))

        self.root.after(1500, self.generate_data)

    # ===============================
    # CLEAR TABLE
    # ===============================
    def clear_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

# ===============================
# RUN PROGRAM
# ===============================
if __name__ == "__main__":
    root = tk.Tk()
    app = LM35ProjectDemo(root)
    root.mainloop()
