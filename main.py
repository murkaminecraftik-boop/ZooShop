from typing import List, Optional, override


class PetShopError(Exception):
    pass


class Animal:
    def __init__(self, name: str, species: str, price: float, age: int, is_domestic: bool):
        if not name.strip():
            raise ValueError("Имя не может быть пустым.")
        if not species.strip():
            raise ValueError("Вид не может быть пустым.")
        if price < 0:
            raise ValueError("Цена не может быть отрицательной.")
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным.")

        self.name: str = name.strip()
        self.species: str = species.strip()
        self.price: float = price
        self.age: int = age
        self.is_domestic: bool = is_domestic

    def make_sound(self) -> str:
        return ""

    def get_environment_type(self) -> str:
        return "Домашнее" if self.is_domestic else "Экзотика/Дикое"

    def __str__(self) -> str:
        return f"{self.species} {self.name} ({self.age} г.) [{self.get_environment_type()}] — {self.price} руб."


class Mammal(Animal):
    def __init__(self, name: str, species: str, price: float, age: int, fur_color: str, is_domestic: bool):
        super().__init__(name, species, price, age, is_domestic)
        if not fur_color.strip():
            raise ValueError("Окрас не может быть пустым.")
        self.fur_color: str = fur_color
        self.family: str = "Млекопитающее"


class Bird(Animal):
    def __init__(self, name: str, species: str, price: float, age: int, wingspan_cm: float, is_domestic: bool):
        super().__init__(name, species, price, age, is_domestic)
        if wingspan_cm <= 0:
            raise ValueError("Размах крыльев должен быть больше нуля.")
        self.wingspan_cm: float = wingspan_cm
        self.family: str = "Птица"


class Reptile(Animal):
    def __init__(self, name: str, species: str, price: float, age: int, is_venomous: bool, is_domestic: bool):
        super().__init__(name, species, price, age, is_domestic)
        self.is_venomous: bool = is_venomous
        self.family: str = "Рептилия"


class Aquatic(Animal):
    def __init__(self, name: str, species: str, price: float, age: int, water_type: str, is_domestic: bool):
        super().__init__(name, species, price, age, is_domestic)
        if water_type not in ("Пресная", "Морская"):
            raise ValueError("Тип воды должен быть 'Пресная' или 'Морская'.")
        self.water_type: str = water_type
        self.family: str = "Водное"


class Dog(Mammal):
    def __init__(self, name: str, price: float, age: int, fur_color: str, breed: str):
        super().__init__(name, "Собака", price, age, fur_color, is_domestic=True)
        if not breed.strip():
            raise ValueError("Порода не может быть пустой.")
        self.breed: str = breed

    @override
    def make_sound(self) -> str:
        return "Гав-гав!"

    @override
    def __str__(self) -> str:
        return f"{super().__str__()} [Порода: {self.breed}]"


class Cat(Mammal):
    def __init__(self, name: str, price: float, age: int, fur_color: str, breed: str):
        super().__init__(name, "Кошка", price, age, fur_color, is_domestic=True)
        if not breed.strip():
            raise ValueError("Порода не может быть пустой.")
        self.breed: str = breed

    @override
    def make_sound(self) -> str:
        return "Мяу!"

    @override
    def __str__(self) -> str:
        return f"{super().__str__()} [Порода: {self.breed}]"


class Hamster(Mammal):
    def __init__(self, name: str, price: float, age: int, fur_color: str, breed: str):
        super().__init__(name, "Хомяк", price, age, fur_color, is_domestic=True)
        self.breed: str = breed

    @override
    def make_sound(self) -> str:
        return "Пи-пи-пи!"


class Parrot(Bird):
    def __init__(self, name: str, price: float, age: int, wingspan_cm: float, breed: str, can_speak: bool):
        super().__init__(name, "Попугай", price, age, wingspan_cm, is_domestic=True)
        self.breed: str = breed
        self.can_speak: bool = can_speak

    @override
    def make_sound(self) -> str:
        return "Попка дурак!" if self.can_speak else "Чирик!"


class Owl(Bird):
    def __init__(self, name: str, price: float, age: int, wingspan_cm: float, breed: str):
        super().__init__(name, "Сова", price, age, wingspan_cm, is_domestic=False)
        self.breed: str = breed

    @override
    def make_sound(self) -> str:
        return "Ух-ух!"


class Snake(Reptile):
    def __init__(self, name: str, price: float, age: int, is_venomous: bool, length_m: float, morph: str):
        super().__init__(name, "Змея", price, age, is_venomous, is_domestic=False)
        if length_m <= 0:
            raise ValueError("Длина должна быть больше нуля.")
        self.length_m: float = length_m
        self.morph: str = morph

    @override
    def make_sound(self) -> str:
        return "Шшш..."


class Turtle(Reptile):
    def __init__(self, name: str, price: float, age: int, shell_size_cm: float):
        super().__init__(name, "Черепаха", price, age, is_venomous=False, is_domestic=True)
        if shell_size_cm <= 0:
            raise ValueError("Размер панциря должен быть больше нуля.")
        self.shell_size_cm: float = shell_size_cm

    @override
    def make_sound(self) -> str:
        return "*фырканье*"


class Fish(Aquatic):
    def __init__(self, name: str, price: float, age: int, water_type: str, species_type: str, is_predator: bool):
        super().__init__(name, "Рыба", price, age, water_type, is_domestic=True)
        self.species_type: str = species_type
        self.is_predator: bool = is_predator

    @override
    def make_sound(self) -> str:
        return "*бульк*"


class PetShop:
    def __init__(self, name: str):
        if not name.strip():
            raise ValueError("Имя магазина не может быть пустым.")
        self.name: str = name.strip()
        self.inventory: List[Animal] = []

    def add_animal(self, animal: Animal) -> None:
        if not isinstance(animal, Animal):
            raise TypeError("В магазин можно добавить только объекты класса Animal и его наследников.")
        self.inventory.append(animal)

    def find_animal(self, name: str) -> Optional[Animal]:
        for animal in self.inventory:
            if animal.name.lower() == name.strip().lower():
                return animal
        return None

    def sell_animal(self, name: str) -> Animal:
        animal = self.find_animal(name)
        if not animal:
            raise PetShopError(f"Животное с именем '{name}' не найдено.")
        self.inventory.remove(animal)
        return animal

    def show_inventory(self) -> None:
        print(f"\n--- {self.name} ---")
        if not self.inventory:
            print("Магазин пуст.")
            return

        for idx, animal in enumerate(self.inventory, 1):
            print(f"{idx}. {animal} | Звук: {animal.make_sound()}")
        print("-" * 30)


if __name__ == "__main__":
    shop = PetShop("Гранд Зоо")

    try:
        shop.add_animal(Dog("Рекс", 25000, 3, "Черный", "Овчарка"))
        shop.add_animal(Cat("Мурка", 5000, 1, "Белый", "Сибирская"))
        shop.add_animal(Hamster("Хома", 500, 0, "Рыжий", "Сирийский"))
        shop.add_animal(Parrot("Кеша", 15000, 2, 25.5, "Жако", True))
        shop.add_animal(Owl("Букля", 45000, 4, 120.0, "Полярная сова"))
        shop.add_animal(Snake("Каа", 12000, 2, False, 1.8, "Альбинос"))
        shop.add_animal(Turtle("Донателло", 3000, 10, 15.0))
        shop.add_animal(Fish("Немо", 1500, 1, "Морская", "Рыба-клоун", False))
        shop.add_animal(Fish("Брюс", 150000, 5, "Морская", "Белая акула", True))

        shop.show_inventory()

        sold_pet = shop.sell_animal("Немо")
        print(f"\nУспешно продан: {sold_pet.species} {sold_pet.name}")

        shop.sell_animal("Несуществующий")

    except ValueError as ve:
        print(f"Ошибка данных: {ve}")
    except TypeError as te:
        print(f"Ошибка типа: {te}")
    except PetShopError as pse:
        print(f"Ошибка магазина: {pse}")