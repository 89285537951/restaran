#                                                              задания1
# class LandVehicle:
#     def __init__(self, max_land_speed: float):
#
#         self.max_land_speed = max_land_speed
#
#     def move_on_land(self) -> str:
#
#         return f"Движется по земле со скоростью до {self.max_land_speed} км/ч"
#
# class WaterVehicle:
#     def __init__(self, max_water_speed: float):
#
#         self.max_water_speed = max_water_speed
#
#     def move_on_water(self) -> str:
#
#         return f"Движется по воде со скоростью до {self.max_water_speed} узлов"
#
# class AmphibiousVehicle(LandVehicle, WaterVehicle):
#     def __init__(self, name: str, max_land_speed: float, max_water_speed: float):
#
#         self.name = name
#         LandVehicle.__init__(self, max_land_speed)
#         WaterVehicle.__init__(self, max_water_speed)
#
#     def describe(self) -> str:
#
#         return (f"Амфибийное транспортное средство: {self.name}\n"
#                 f"Максимальная скорость на суше: {self.max_land_speed} км/ч\n"
#                 f"Максимальная скорость на воде: {self.max_water_speed} узлов")
#
# if __name__ == "__main__":
#     print("=" * 60)
#     print("СИСТЕМА ОПИСАНИЯ ТРАНСПОРТНЫХ СРЕДСТВ")
#     print("=" * 60)
#
#     print("\n1. Создаем отдельные транспортные средства:")
#     print("-" * 40)
#
#     car = LandVehicle(180)
#     print(f"Наземное транспортное средство: {car.move_on_land()}")
#
#     boat = WaterVehicle(40)
#     print(f"Водное транспортное средство: {boat.move_on_water()}")
#
#     print("\n2. Создаем амфибийное транспортное средство:")
#     print("-" * 40)
#
#     amphibious_car = AmphibiousVehicle("ВАЗ-2122 Река", 100, 5)
#
#     print(amphibious_car.describe())
#
#     print("\n3. Демонстрация всех методов амфибии:")
#     print("-" * 40)
#
#     print(f"Движение по земле: {amphibious_car.move_on_land()}")
#     print(f"Движение по воде: {amphibious_car.move_on_water()}")
#
#     print("\n4. Проверка наследования:")
#     print("-" * 40)
#
#     print(f"AmphibiousVehicle является LandVehicle: {isinstance(amphibious_car, LandVehicle)}")
#     print(f"AmphibiousVehicle является WaterVehicle: {isinstance(amphibious_car, WaterVehicle)}")
#     print(f"AmphibiousVehicle является AmphibiousVehicle: {isinstance(amphibious_car, AmphibiousVehicle)}")
#
#     print("\n5. Создаем другую амфибию:")
#     print("-" * 40)
#
#     amphibious_tank = AmphibiousVehicle("ПТ-76", 44, 10)
#     print(amphibious_tank.describe())
#     print(f"Движение по земле: {amphibious_tank.move_on_land()}")
#     print(f"Движение по воде: {amphibious_tank.move_on_water()}")
#
#     print("\n" + "=" * 60)
#     print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
#     print("=" * 60)
#                                                            задания2
# class Pet:
#     def __init__(self, name: str, age: int):
#
#         self.name = name
#         self.age = age
#         self.is_hungry = True
#
#     def feed(self) -> str:
#
#         if self.is_hungry:
#             self.is_hungry = False
#             return f"{self.name} покормлен!"
#         else:
#             return f"{self.name} не голоден."
#
#     def make_sound(self) -> str:
#
#         return "Неизвестный звук"
#
#     def get_info(self) -> str:
#
#         hungry_status = "Да" if self.is_hungry else "Нет"
#         return f"Имя: {self.name}, Возраст: {self.age}, Голоден: {hungry_status}"
#
# class Dog(Pet):
#     def __init__(self, name: str, age: int, breed: str):
#
#         super().__init__(name, age)
#         self.breed = breed
#
#     def make_sound(self) -> str:
#
#         return "Гав-гав!"
#
#     def fetch_ball(self) -> str:
#
#         return f"{self.name} приносит мяч!"
#
#     def get_info(self) -> str:
#
#         hungry_status = "Да" if self.is_hungry else "Нет"
#         return f"Имя: {self.name}, Возраст: {self.age}, Порода: {self.breed}, Голоден: {hungry_status}"
# if __name__ == "__main__":
#     print("=" * 60)
#     print("СИСТЕМА УПРАВЛЕНИЯ ДОМАШНИМИ ПИТОМЦАМИ")
#     print("=" * 60)
#
#     print("\n1. Тестирование базового класса Pet:")
#     print("-" * 40)
#
#     generic_pet = Pet("Кот", 2)
#     print(f"Информация: {generic_pet.get_info()}")
#     print(f"Звук: {generic_pet.make_sound()}")
#     print(f"Попытка покормить: {generic_pet.feed()}")
#     print(f"Повторная попытка покормить: {generic_pet.feed()}")
#     print(f"Обновленная информация: {generic_pet.get_info()}")
#
#     print("\n2. Тестирование производного класса Dog:")
#     print("-" * 40)
#
#     dog = Dog("Барсик", 3, "Лабрадор")
#     print(f"Информация о собаке: {dog.get_info()}")
#     print(f"Звук собаки: {dog.make_sound()}")
#     print(f"Игра с собакой: {dog.fetch_ball()}")
#
#     print("\n3. Тестирование методов кормления собаки:")
#     print("-" * 40)
#     print(f"Начальный статус голода: {dog.is_hungry}")
#     print(f"Первое кормление: {dog.feed()}")
#     print(f"Статус после кормления: {dog.is_hungry}")
#     print(f"Второе кормление: {dog.feed()}")
#     print(f"Финальная информация: {dog.get_info()}")
#
#     print("\n4. Проверка наследования:")
#     print("-" * 40)
#
#     print(f"Собака является Pet: {isinstance(dog, Pet)}")
#     print(f"Собака является Dog: {isinstance(dog, Dog)}")
#
#     print("\n5. Сравнение методов Pet и Dog:")
#     print("-" * 40)
#
#     print(f"Pet.make_sound(): {generic_pet.make_sound()}")
#     print(f"Dog.make_sound(): {dog.make_sound()}")
#
#     print(f"\nPet.get_info(): {generic_pet.get_info()}")
#     print(f"Dog.get_info(): {dog.get_info()}")
#
#     print("\n6. Создаем еще одну собаку:")
#     print("-" * 40)
#
#     dog2 = Dog("Шарик", 5, "Овчарка")
#     print(f"Информация: {dog2.get_info()}")
#     print(f"Звук: {dog2.make_sound()}")
#     print(f"Игра: {dog2.fetch_ball()}")
#
#     print(f"Кормление: {dog2.feed()}")
#     print(f"Статус после кормления: {dog2.get_info()}")
#
#     print("\n" + "=" * 60)
#     print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
#     print("=" * 60)