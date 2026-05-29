class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print(f"Название: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")
class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name):
        super().__init__(restaurant_name, "Кафе-мороженое")
        self.flavors = ["Ванильное", "Шоколадное", "Клубничное"]
        self.location = "ул. Большая морская, 67"
        self.work_hours = "10:00 – 22:00"
        self.ice_types = ["На палочке", "Мягкое"]
    def add_flavor(self, flavor):
        if flavor and flavor not in self.flavors:
            self.flavors.append(flavor)
            print(f"Добавлен сорт: {flavor}")
        else:
            print("Сорт уже есть или название пустое")
    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            print(f"Удалён сорт: {flavor}")
        else:
            print(f"Сорт '{flavor}' не найден")
    def has_flavor(self, flavor):
        result = "есть" if flavor in self.flavors else "нет"
        print(f"Сорт '{flavor}': {result}")
        return flavor in self.flavors
    def add_type(self, ice_type):
        if ice_type and ice_type not in self.ice_types:
            self.ice_types.append(ice_type)
            print(f"Добавлен тип: {ice_type}")
    def remove_type(self, ice_type):
        if ice_type in self.ice_types:
            self.ice_types.remove(ice_type)
            print(f"Удалён тип: {ice_type}")
    def show_info(self):
        self.describe_restaurant()
        print(f"Адрес: {self.location}")
        print(f"Часы работы: {self.work_hours}")
        print(f"Сорта: {', '.join(self.flavors)}")
        print(f"Типы: {', '.join(self.ice_types)}")
stand = IceCreamStand("Мороженое Радуга")
stand.show_info()
print()
stand.add_flavor("Фисташковое")
stand.remove_flavor("Шоколадное")
stand.has_flavor("Ванильное")
stand.has_flavor("Шоколадное")
print()
stand.add_type("В рожке")
stand.show_info()