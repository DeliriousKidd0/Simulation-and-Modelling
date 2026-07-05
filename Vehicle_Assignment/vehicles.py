import random


class Vehicle:
    def __init__(self, x, y, size, color):
        self.x = x
        self.y = y
        self.size = size
        self.color = color

        self.make = random.choice(["Volvo", "Toyota", "Ford", "Tesla", "Jeep"])
        self.model_year = random.randint(2015, 2026)
        self.mileage = f"{random.randint(5, 50) * 1000:,} miles"
        self.price = f"${random.randint(15, 60) * 1000 + 500:,}.00"
        self.capacity = random.choice([2, 5, 7])

    def draw_wheels(self, canvas, w_start, w_y, radius, span):
        for offset in [0, span]:
            # Tire
            canvas.create_oval(
                w_start+offset-radius, w_y-radius,
                w_start+offset+radius, w_y+radius,
                fill='#111', outline='black'
            )
            # Rim
            canvas.create_oval(
                w_start+offset-radius*0.6, w_y-radius*0.6,
                w_start+offset+radius*0.6, w_y+radius*0.6,
                fill='#bdc3c7'
            )
            # Hub
            canvas.create_oval(
                w_start+offset-radius*0.2, w_y-radius*0.2,
                w_start+offset+radius*0.2, w_y+radius*0.2,
                fill='#7f8c8d'
            )


class Sedan(Vehicle):
    def draw(self, canvas):
        w, h = 160 * self.size, 35 * self.size

        # Body
        canvas.create_rectangle(
            self.x, self.y-h, self.x+w, self.y, fill=self.color, width=2)

        # Roof
        canvas.create_polygon(
            self.x+30*self.size, self.y-h,
            self.x+50*self.size, self.y-h-25*self.size,
            self.x+110*self.size, self.y-h-25*self.size,
            self.x+130*self.size, self.y-h,
            fill=self.color, outline='black', width=2)

        # Window
        canvas.create_rectangle(
            self.x+55*self.size, self.y-h-20*self.size,
            self.x+105*self.size, self.y-h-5*self.size,
            fill='#add8e6')

        # Door line
        canvas.create_line(self.x+80*self.size, self.y-h,
                           self.x+80*self.size, self.y, width=2)

        # Door handle
        canvas.create_rectangle(
            self.x+65*self.size, self.y-h+10*self.size,
            self.x+75*self.size, self.y-h+15*self.size, fill='black')

        # Lights
        canvas.create_rectangle(self.x+w-5*self.size, self.y-h+10*self.size,
                                self.x+w, self.y-h+20*self.size, fill='yellow')
        canvas.create_rectangle(self.x, self.y-h+10*self.size,
                                self.x+5*self.size, self.y-h+20*self.size, fill='red')

        self.draw_wheels(canvas, self.x+35*self.size,
                         self.y, 12*self.size, 90*self.size)


class Truck(Vehicle):
    def draw(self, canvas):
        w, h = 180 * self.size, 45 * self.size

        # Bed
        canvas.create_rectangle(
            self.x, self.y-h, self.x+110*self.size, self.y,
            fill=self.color, width=2)

        # Cabin
        canvas.create_rectangle(
            self.x+110*self.size, self.y-h-30*self.size,
            self.x+w, self.y, fill=self.color, width=2)

        # Window
        canvas.create_rectangle(
            self.x+120*self.size, self.y-h-25*self.size,
            self.x+w-5*self.size, self.y-h,
            fill='#add8e6')

        # Door line
        canvas.create_line(self.x+140*self.size, self.y-h-30*self.size,
                           self.x+140*self.size, self.y, width=2)

        # Lights
        canvas.create_rectangle(self.x+w-5*self.size, self.y-h+5*self.size,
                                self.x+w, self.y-h+20*self.size, fill='yellow')
        canvas.create_rectangle(self.x, self.y-h+10*self.size,
                                self.x+5*self.size, self.y-h+25*self.size, fill='red')

        self.draw_wheels(canvas, self.x+30*self.size,
                         self.y, 15*self.size, 120*self.size)


class SUV(Vehicle):
    def draw(self, canvas):
        w, h = 170 * self.size, 75 * self.size

        # Main body
        canvas.create_rectangle(
            self.x, self.y-h, self.x+w, self.y,
            fill=self.color, width=2)

        # Roof extension
        canvas.create_rectangle(
            self.x+20*self.size, self.y-h-20*self.size,
            self.x+w-20*self.size, self.y-h,
            fill=self.color, width=2)

        # Windows
        for i in range(3):
            canvas.create_rectangle(
                self.x+(25+45*i)*self.size,
                self.y-h-15*self.size,
                self.x+(60+45*i)*self.size,
                self.y-h+20*self.size,
                fill='#add8e6'
            )

        # Door lines
        canvas.create_line(self.x+70*self.size, self.y-h,
                           self.x+70*self.size, self.y, width=2)
        canvas.create_line(self.x+115*self.size, self.y-h,
                           self.x+115*self.size, self.y, width=2)

        # Lights
        canvas.create_rectangle(self.x+w-5*self.size, self.y-h+20*self.size,
                                self.x+w, self.y-h+40*self.size, fill='yellow')
        canvas.create_rectangle(self.x, self.y-h+20*self.size,
                                self.x+5*self.size, self.y-h+40*self.size, fill='red')

        self.draw_wheels(canvas, self.x+30*self.size,
                         self.y, 16*self.size, 100*self.size)
