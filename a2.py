class car:
    def __init__(self, brand, color):
        self.brand = brand 
        self.color = color 

    # method 
    def show_info(self):
        print(f"the car brand is {self.brand} and the color is {self.color}")

car1 = car("BMW", "blue")
car1.show_info()

car2 = car ("BMW M5", "BLACK")
car2.show_info()