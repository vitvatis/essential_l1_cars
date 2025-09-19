class Car:
    def __init__(self, brand, model, color, year):
        self.brand = brand
        self.model = model
        self.color = color
        self.year = year

    def __str__(self):
        return f'{self.brand} {self.model} {self.color} {self.year}'

class CarDealership:
    def __init__(self):
        self.car_list = []

    def add_car(self, car: Car):
        self.car_list.append(car)

    def sell_car(self, car: Car):
        self.car_list.remove(car)

    def __str__(self):
        if self.car_list:
            car_info = ''
            for car in self.car_list:
                car_info += f'{car}\n'
            return car_info
        return "В салоні немає авто на продаж"

car1 = Car('Hyundai', "Sonata", "White", 2021)
car2 = Car("Toyota", "Corolla", "Black", 2023)
print(car1)
print("-" * 20)

car_dealer = CarDealership()
car_dealer.add_car(car1)
car_dealer.add_car(car2)
print(car_dealer)
print("-" * 20)
car_dealer.sell_car(car1)
print(car_dealer)
print("-" * 20)
