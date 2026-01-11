#                                                                          задания 1
# class SmartLight:
#     def __init__(self, name):
#         self.name = name
#         self.is_on = False
#     def turn_on(self):
#         if not self.is_on:
#             self.is_on = True
#             return f"Лампа '{self.name}' включена."
#         return f"Лампа '{self.name}' уже была включена."
#     def turn_off(self):
#         if self.is_on:
#             self.is_on = False
#             return f"Лампа '{self.name}' выключена."
#         return f"Лампа '{self.name}' уже была выключена."
#     def get_status(self): return f"Лампа '{self.name}': {'ВКЛ' if self.is_on else 'ВЫКЛ'}"
#
# class SmartHome:
#     def __init__(self, name):
#         self.name = name
#         self.lights = []
#     def add_light(self, light): self.lights.append(light)
#     def get_total_lights(self): return len(self.lights)
#     def turn_on_all_lights(self): return [light.turn_on() for light in self.lights]
#     def display_home_status(self):
#         result = [f"=== Умный дом: {self.name} ===", f"Всего ламп: {self.get_total_lights()}", "Статус ламп:"]
#         result.extend([f"  - {light.get_status()}" for light in self.lights])
#         return "\n".join(result)
#
# home = SmartHome("Мой дом")
# home.add_light(SmartLight("Кухня"))
# home.add_light(SmartLight("Гостиная"))
# home.turn_on_all_lights()
# print(home.display_home_status())

#                                                                          задания 2
# class TaskManager:
#     def __init__(self):
#         self.tasks = []
#
#     @staticmethod
#     def is_valid_id(task_id):
#         return str(task_id).isdigit()
#
#     def add_task(self, task_id, description):
#
#         if not self.is_valid_id(task_id):
#             return f"Ошибка: ID '{task_id}' невалиден. Используйте только цифры."
#
#         task = {"id": task_id, "description": description}
#         self.tasks.append(task)
#         return f"Задача {task_id} добавлена: {description}"
#
#     def get_tasks(self):
#         return self.tasks
#
# manager = TaskManager()
# print(manager.add_task("123", "Сделать домашку"))  # ОК
# print(manager.add_task("abc", "Купить продукты"))  # Ошибка
# print(manager.add_task("456", "Позвонить маме"))  # ОК
# print("Все задачи:", manager.get_tasks())



