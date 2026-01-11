#                                                                                                 задания 1
# numbers = [1, 2, 3, 4, 5]
# doubled = [x * 2 for x in numbers]
# print(doubled)
#                                                                                                 задания 2
# words = ["hello", "world", "python", "programming"]
# uppercase = [word.upper() for word in words]
# print(uppercase)
#                                                                                                 задания 3
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# squares_odd = [x**2 for x in numbers if x % 2 != 0]
# print(squares_odd)
#                                                                                                 задания 4
# numbers = [10, 20, 30, 40, 50]
# strings = [str(x) for x in numbers]
# print(strings)
#                                                                                                 задания 5
# words = ["apple", "cat", "dog", "banana", "house", "car", "phone"]
# five_letters = [word for word in words if len(word) == 5]
# print(five_letters)
#                                                                                                 задания 6
# original = {"a": 1, "b": 2, "c": 3}
# swapped = {value: key for key, value in original.items()}
# print(swapped)
#                                                                                                 задания 7
# list1 = [1, 2, 3, 4]
# list2 = ['a', 'b', 'c', 'd']
# result = list(zip(list1, list2))
# print(result)
#                                                                                                 задания 8
# text = "hello world"
# char_count = {}
# for char in text:
#     if char != ' ':
#         char_count[char] = char_count.get(char, 0) + 1
# print(char_count)