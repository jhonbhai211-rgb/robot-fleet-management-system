"""
Basic Tkinter desktop app for the Robot Fleet Management System.
It uses the same classes from logic.py as the console and web apps.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from logic import Robot, DeliveryRobot, Fleet

DATA_FILE = "fleet_data.json"


class FleetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Robot Fleet Management System")
        self.root.geometry("760x520")
        self.fleet = Fleet.load_from_file(DATA_FILE)

        # --- Input form (left side) ---
        form = ttk.Frame(root, padding=12)
        form.pack(side="left", fill="y")

        ttk.Label(form, text="Robot ID").grid(row=0, column=0, sticky="w", pady=3)
        self.id_entry = ttk.Entry(form)
        self.id_entry.grid(row=0, column=1, pady=3)

        ttk.Label(form, text="Name").grid(row=1, column=0, sticky="w", pady=3)
        self.name_entry = ttk.Entry(form)
        self.name_entry.grid(row=1, column=1, pady=3)

        ttk.Label(form, text="Type").grid(row=2, column=0, sticky="w", pady=3)
        self.type_box = ttk.Combobox(
            form, values=["General Robot", "Delivery Robot"], state="readonly")
        self.type_box.current(0)
        self.type_box.grid(row=2, column=1, pady=3)

        ttk.Label(form, text="Battery %").grid(row=3, column=0, sticky="w", pady=3)
        self.battery_entry = ttk.Entry(form)
        self.battery_entry.insert(0, "100")
        self.battery_entry.grid(row=3, column=1, pady=3)

        ttk.Label(form, text="Capacity kg").grid(row=4, column=0, sticky="w", pady=3)
        self.capacity_entry = ttk.Entry(form)
        self.capacity_entry.insert(0, "10")
        self.capacity_entry.grid(row=4, column=1, pady=3)

        ttk.Label(form, text="Task / Destination").grid(
            row=5, column=0, sticky="w", pady=3)
        self.task_entry = ttk.Entry(form)
        self.task_entry.grid(row=5, column=1, pady=3)

        ttk.Label(form, text="Package kg").grid(row=6, column=0, sticky="w", pady=3)
        self.weight_entry = ttk.Entry(form)
        self.weight_entry.insert(0, "2")
        self.weight_entry.grid(row=6, column=1, pady=3)

        buttons = [
            ("Add Robot", self.add_robot),
            ("Assign Task", self.assign_task),
            ("Assign Delivery", self.assign_delivery),
            ("Complete Task", self.complete_task),
            ("Recharge", self.recharge),
            ("Refresh Status", self.refresh),
        ]
        for index, (label, command) in enumerate(buttons):
            ttk.Button(form, text=label, command=command).grid(
                row=7 + index, column=0, columnspan=2, sticky="ew", pady=3)

        # --- Fleet status (right side) ---
        right = ttk.Frame(root, padding=12)
        right.pack(side="right", fill="both", expand=True)
        ttk.Label(right, text="Fleet Status",
                  font=("TkDefaultFont", 13, "bold")).pack(anchor="w")
        self.status_list = tk.Listbox(right, width=62, height=24)
        self.status_list.pack(fill="both", expand=True, pady=6)
        self.refresh()

    # ---------- helpers ----------
    def save_and_refresh(self, message):
        self.fleet.save_to_file(DATA_FILE)
        self.refresh()
        messagebox.showinfo("Robot Fleet", message)

    def refresh(self):
        self.status_list.delete(0, tk.END)
        for line in self.fleet.show_status():
            self.status_list.insert(tk.END, line)

    def selected_id(self):
        return self.id_entry.get().strip()

    # ---------- button actions ----------
    def add_robot(self):
        try:
            battery = int(self.battery_entry.get() or 100)
            if self.type_box.get() == "Delivery Robot":
                capacity = float(self.capacity_entry.get() or 10)
                robot = DeliveryRobot(self.selected_id(),
                                      self.name_entry.get().strip(),
                                      battery, capacity)
            else:
                robot = Robot(self.selected_id(),
                              self.name_entry.get().strip(), battery)
        except ValueError:
            messagebox.showerror("Robot Fleet", "Please enter valid numbers.")
            return
        self.save_and_refresh(self.fleet.add_robot(robot))

    def assign_task(self):
        message = self.fleet.assign_task(
            self.selected_id(), self.task_entry.get().strip())
        self.save_and_refresh(message)

    def assign_delivery(self):
        try:
            weight = float(self.weight_entry.get() or 0)
        except ValueError:
            messagebox.showerror("Robot Fleet", "Please enter a valid weight.")
            return
        message = self.fleet.assign_delivery(
            self.selected_id(), self.task_entry.get().strip(), weight)
        self.save_and_refresh(message)

    def complete_task(self):
        self.save_and_refresh(self.fleet.complete_task(self.selected_id()))

    def recharge(self):
        self.save_and_refresh(self.fleet.recharge_robot(self.selected_id(), 50))


if __name__ == "__main__":
    window = tk.Tk()
    FleetApp(window)
    window.mainloop()
