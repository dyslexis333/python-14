class Restaurant:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def describe_restaurant(self):
        print(f"Ресторан '{self.a}' — Кухня: {self.b}")
    def open_restaurant(self):
        print(f"Ресторан '{self.a}' Открыт!")
class IceCreamStand(Restaurant):
    def __init__(self, a, b, flavors, location, work_time):
        super().__init__(a, b)
        self.flavors = flavors
        self.location = location
        self.work_time = work_time
        self.ice_types = {
            "стаканчик": [],
            "эскимо": [],
            "рожок": [],
        }
    def show_flavors(self):
        print("Сорта мороженого:")
        for вкус in self.flavors:
            print(f"- {вкус}")
    def add_flavor(self, вкус):
        self.flavors.append(вкус)
        print(f"Добавлен сорт: {вкус}")
    def remove_flavor(self, вкус):
        if вкус in self.flavors:
            self.flavors.remove(вкус)
            print(f"Удалён сорт: {вкус}")
        else:
            print(f"Сорта '{вкус}' нет в списке")
    def check_flavor(self, вкус):
        if вкус in self.flavors:
            print(f"Сорт '{вкус}' есть в наличии")
            return True
        else:
            print(f"Сорта '{вкус}' нет в наличии")
            return False
    def add_ice_type(self, тип, название):
        if тип in self.ice_types:
            self.ice_types[тип].append(название)
            print(f"Добавлено '{название}' в тип '{тип}'")
        else:
            print(f"Типа '{тип}' не существует")
    def remove_ice_type(self, тип, название):
        if тип in self.ice_types and название in self.ice_types[тип]:
            self.ice_types[тип].remove(название)
            print(f"Удалено '{название}' из типа '{тип}'")
        else:
            print(f"Не найдено")
    def show_ice_types(self):
        for тип, список in self.ice_types.items():
            print(f"{тип}: {список if список else 'нет'}")
    def show_info(self):
        print(f"Локация: {self.location}")
        print(f"Время работы: {self.work_time}")

кафе = IceCreamStand("Дис", "Кафе-мороженое",
                     ["Фисташковое", "Шоколадное", "Ванильное"],
                     "ул. Дислексис, 67", "09:00 - 21:00")
кафе.show_info()
кафе.show_flavors()
кафе.add_flavor("Карамельное")
кафе.check_flavor("Карамельное")
кафе.remove_flavor("Шоколадное")
кафе.show_flavors()
кафе.add_ice_type("на палочке", "Фруктовый лёд")
кафе.add_ice_type("мягкое", "Пломбир мягкий")
кафе.show_ice_types()