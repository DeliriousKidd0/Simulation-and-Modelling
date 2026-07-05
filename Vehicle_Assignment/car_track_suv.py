import tkinter as tk
from tkinter import ttk
import random
import math
from vehicles import Sedan, Truck, SUV


class Flower:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.color = random.choice(
            ['#3498db', '#e74c3c', '#1abc9c', '#f1c40f', '#9b59b6'])

    def draw(self, canvas):
        # Stem
        canvas.create_line(self.x, self.y, self.x,
                           self.y + 45, fill='#145a32', width=3)

        # Leaves
        canvas.create_oval(self.x - 6, self.y + 20,
                           self.x + 6, self.y + 30, fill='#1e8449')
        canvas.create_oval(self.x - 6, self.y + 30,
                           self.x + 6, self.y + 40, fill='#1e8449')

        # Petals
        r = 8
        for i in range(6):
            angle = i * (math.pi/3)
            canvas.create_oval(
                self.x + r*math.cos(angle) - r,
                self.y + r*math.sin(angle) - r,
                self.x + r*math.cos(angle) + r,
                self.y + r*math.sin(angle) + r,
                fill=self.color
            )

        # Center
        canvas.create_oval(self.x-4, self.y-4,
                           self.x+4, self.y+4, fill='yellow')


# 🚨 EVERYTHING ELSE REMAINS EXACTLY THE SAME
# (No changes below this point)


class VehicleDrawingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Vehicle & Flower Drawer")
        self.current_vehicle = None

        self.canvas = tk.Canvas(root, width=800, height=600, bg='#87CEEB')
        self.canvas.pack()

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Draw Sedan (Car)", command=lambda: self.spawn(
            "Sedan")).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Draw Truck", command=lambda: self.spawn(
            "Truck")).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Draw SUV", command=lambda: self.spawn(
            "SUV")).pack(side=tk.LEFT, padx=10)

        self.draw_environment()

    def draw_environment(self):
        self.canvas.delete("all")

        self.canvas.create_rectangle(
            0, 450, 800, 600, fill='#2d5a3f', outline='')

        self.canvas.create_rectangle(0, 380, 800, 450, fill='#333', outline='')
        self.canvas.create_line(0, 415, 800, 415,
                                fill='white', dash=(10, 10))

        for i in range(7):
            Flower(80 + i*110, 480 + (i % 2)*20).draw(self.canvas)

    def draw_details(self, v):
        header = f"--- {v.__class__.__name__.upper()} DETAILS ---"
        details = (
            f"Make: {v.make}\n"
            f"Model: {v.model_year}\n"
            f"Mileage: {v.mileage}\n"
            f"Price: {v.price}\n"
            f"Capacity: {v.capacity} passengers"
        )
        self.canvas.create_text(780, 20, text=header,
                                anchor="ne", font=("Courier", 12, "bold"))
        self.canvas.create_text(780, 40, text=details,
                                anchor="ne", font=("Courier", 11),
                                justify=tk.RIGHT)

    def spawn(self, v_type):
        self.draw_environment()
        x, y = 150, 420
        size = random.uniform(0.8, 1.4)
        color = random.choice(
            ['#d35400', '#2980b9', '#7f8c8d', '#27ae60'])

        if v_type == "Sedan":
            self.current_vehicle = Sedan(x, y, size, color)
        elif v_type == "Truck":
            self.current_vehicle = Truck(x, y, size, color)
        else:
            self.current_vehicle = SUV(x, y, size, color)

        self.current_vehicle.draw(self.canvas)
        self.draw_details(self.current_vehicle)


if __name__ == "__main__":
    root = tk.Tk()
    app = VehicleDrawingApp(root)
    root.mainloop()
