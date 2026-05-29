class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print(f"Название: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")
    def open_restaurant(self):
        print(f"Ресторан {self.restaurant_name} открыт!")
class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name):
        super().__init__(restaurant_name, "Кафе-мороженое")
        self.flavors = ["Ванильное", "Шоколадное", "Клубничное"]
    def show_flavors(self):
        print("Доступные сорта мороженого:")
        for f in self.flavors:
            print(f"  - {f}")
stand = IceCreamStand("Мороженое Радуга")
stand.describe_restaurant()
stand.open_restaurant()
print()
stand.show_flavors()
 