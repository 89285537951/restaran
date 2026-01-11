# class Student:
#     total_students = 0
#
#     def __init__(self, name, age):
#
#         self.name = name
#         self.age = age
#
#         Student.total_students += 1
#
#     def display_info(self):
#         print(f"Имя: {self.name}, Возраст: {self.age}")
#
#
# if __name__ == "__main__":
#     student1 = Student("Алексей", 20)
#     student2 = Student("Мария", 21)
#
#
#     student1.display_info()
#     student2.display_info()
#
#     print(f"\nОбщее количество студентов: {Student.total_students}")

#                                                  ЗАДАНИЕ 2
# class Book:
#     total_books = 0
#     def __init__(self, title, author):
#
#         self.title = title
#         self.author = author
#
#         Book.total_books += 1
#
#         self.book_id = Book.total_books
#
#     def display_info(self):
#
#         print(f"ID: {self.book_id}")
#         print(f"Название: {self.title}")
#         print(f"Автор: {self.author}")
#         print("-" * 30)
#
#     @classmethod
#     def get_total_books(cls):
#
#         return cls.total_books
#
# if __name__ == "__main__":
#     print("Добавление книг в библиотеку:\n")
#
#     book1 = Book("Война и мир", "Лев Толстой")
#     book2 = Book("Преступление и наказание", "Федор Достоевский")
#     book3 = Book("Мастер и Маргарита", "Михаил Булгаков")
#
#     book1.display_info()
#     book2.display_info()
#     book3.display_info()
#
#     print(f"Всего книг в библиотеке: {Book.get_total_books()}")
#
#     book4 = Book("1984", "Джордж Оруэлл")
#     book4.display_info()
#
#     print(f"Теперь всего книг в библиотеке: {Book.get_total_books()}")

#                                                  ЗАДАНИЕ 3

# class Car:
#     def __init__(self, brand: str, model: str, year: int):
#
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.is_rented = False
#     def get_info(self) -> str:
#
#         rented_status = "Да" if self.is_rented else "Нет"
#
#         return f"Марка: {self.brand}, Модель: {self.model}, Год: {self.year}, В аренде: {rented_status}"
#
#     def rent_car(self) -> str:
#
#         if not self.is_rented:
#             self.is_rented = True
#             return "Автомобиль арендован!"
#         else:
#             return "Автомобиль уже в аренде."
#
#     def return_car(self) -> str:
#
#         if self.is_rented:
#             self.is_rented = False
#             return "Автомобиль возвращен!"
#         else:
#             return "Автомобиль уже доступен."
#
#
# if __name__ == "__main__":
#     print("Тестирование класса Car:")
#     print("=" * 40)
#
#     car1 = Car("Toyota", "Camry", 2022)
#     car2 = Car("BMW", "X5", 2023)
#
#     print("Информация об автомобилях:")
#     print(f"1. {car1.get_info()}")
#     print(f"2. {car2.get_info()}")
#
#     print("\nТестирование аренды:")
#     print(f"Попытка арендовать car1: {car1.rent_car()}")
#     print(f"Повторная попытка арендовать car1: {car1.rent_car()}")
#     print(f"Статус car1: {car1.get_info()}")
#
#     print("\nТестирование возврата:")
#     print(f"Попытка вернуть car1: {car1.return_car()}")
#     print(f"Повторная попытка вернуть car1: {car1.return_car()}")
#     print(f"Статус car1: {car1.get_info()}")
#
#     print("\nДополнительное тестирование:")
#     print(f"Попытка вернуть неарендованный car2: {car2.return_car()}")
#     print(f"Арендуем car2: {car2.rent_car()}")
#     print(f"Статус car2: {car2.get_info()}")
#     print(f"Возвращаем car2: {car2.return_car()}")
#     print(f"Финальный статус car2: {car2.get_info()}")

#                                                  ЗАДАНИЕ 4
# import datetime
# class Task:
#     def __init__(self, description: str, priority: int = 3):
#         self.description = description
#
#         if 1 <= priority <= 5:
#             self.priority = priority
#         else:
#             self.priority = 3
#
#         self.is_completed = False
#
#         self.created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#
#     def mark_completed(self) -> str:
#
#         if not self.is_completed:
#             self.is_completed = True
#             return "Задача выполнена!"
#         else:
#             return "Задача уже была выполнена."
#
#     def update_priority(self, new_priority: int) -> str:
#
#         if 1 <= new_priority <= 5:
#             self.priority = new_priority
#             return f"Приоритет обновлен до {new_priority}!"
#         else:
#             return "Ошибка: приоритет должен быть от 1 до 5."
#
#     def edit_description(self, new_description: str) -> str:
#
#         self.description = new_description
#         return "Описание задачи обновлено!"
#
#     def get_task_info(self) -> str:
#
#         completed_status = "Да" if self.is_completed else "Нет"
#
#         return f"Задача: {self.description}, Приоритет: {self.priority}, Выполнена: {completed_status}, Создана: {self.created_at}"
#
# if __name__ == "__main__":
#     print("Тестирование класса Task:")
#     print("=" * 50)
#
#     task1 = Task("Сделать домашнее задание по Python", 1)
#     task2 = Task("Купить продукты", 4)
#     task3 = Task("Прочитать книгу")
#
#     print("Созданные задачи:")
#     print(f"1. {task1.get_task_info()}")
#     print(f"2. {task2.get_task_info()}")
#     print(f"3. {task3.get_task_info()}")
#
#     print("\nТестирование обновления приоритета:")
#     print(f"Попытка изменить приоритет task1 на 2: {task1.update_priority(2)}")
#     print(f"Попытка изменить приоритет task2 на 6: {task2.update_priority(6)}")
#     print(f"Статус task2: {task2.get_task_info()}")
#
#     print("\nТестирование изменения описания:")
#     print(f"Изменяем описание task3: {task3.edit_description('Прочитать новую книгу по Python')}")
#     print(f"Статус task3: {task3.get_task_info()}")
#
#     print("\nТестирование отметки о выполнении:")
#     print(f"Помечаем task1 как выполненную: {task1.mark_completed()}")
#     print(f"Повторная попытка: {task1.mark_completed()}")
#     print(f"Статус task1: {task1.get_task_info()}")
#
#     print("\nДополнительное тестирование:")
#     print(f"Помечаем task2 как выполненную: {task2.mark_completed()}")
#     print(f"Изменяем приоритет task2: {task2.update_priority(5)}")
#     print(f"Финальный статус task2: {task2.get_task_info()}")
