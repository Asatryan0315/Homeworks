import random


"""
Create a Computation class with a default constructor (without parameters)
allowing to perform various calculations on integers numbers.
• Create a method called factorial() which allows to calculate the factorial of an
integer.
• Create a method called sum() allowing to calculate the sum of the first n
integers 1 + 2 + 3 + .. + n.
• Create a method called is_prime() allowing to test the primality of a given
integer.
• Create a method called all_is_prime() allowing to display all prime integer
numbers from 2 to n.
• Create a table_mult() method which creates and displays the multiplication
table of a given integer (from 1 to 10).
• Then create an all_tables_mult() method to display all the integer
multiplication tables (from 1 to 10)
"""
#EX1
# class Computation:
#     class Computation:
#         def __init__(self):
#             pass
#     def factorial(self, n):
#         if n <= 0:
#             print("Factorial cannot be negative")
#         result = 1
#         for i in range(1, n + 1):
#             result *= i
#         return result
#
#     def sum(self, n):
#         if n <= 0:
#             print("Sum of integers cannot be negative")
#         result = 0
#         for i in range(1, n + 1):
#             result += i
#         return result
#
#     def is_prime(self, n):
#         if n <= 1:
#             return False
#         if n == 2:
#             return True
#         if n % 2 == 0:
#             return False
#         for i in range(3, int(n ** 0.5) + 1, 2):
#             if n % i == 0:
#                 return False
#         return True
#
#     def all_is_prime(self, n):
#         primes = []
#         for i in range(2, n + 1):
#             if self.is_prime(i):
#                 primes.append(i)
#         return primes
#
#
#     def table_mult(self, n):
#         lst = []
#         for i in range(1, 11):
#             lst.append(f"{n} x {i} = {n * i}")
#         return lst
#
#     def all_tables_mult(self):
#         for i in range(1, 11):
#             line = ""
#             for j in range(1, 11):
#                 line += f"{i * j:4}"
#             print("-----------------------------------------")
#             print(line)
#
# c = Computation()
# print(c.factorial(5))
# print(c.sum(5))
# print(c.all_is_prime(229))
# print(c.table_mult(5))
# print(c.all_tables_mult())



#EX8
"""
Для данной игры необходимо реализовать механику магии, где при соединении двух
элементов получается новый. 

- У нас есть четыре базовых элемента: «Вода», «Воздух», «Огонь», «Земля».
- Из них как раз и получаются новые: «Шторм», «Пар», «Грязь», «Молния», «Пыль», «Лава».

- Вот таблица преобразований:
  -- Вода + Воздух = Шторм
  -- Вода + Огонь = Пар
  -- Вода + Земля = Грязь
  -- Воздух + Огонь = Молния
  -- Воздух + Земля = Пыль
  -- Огонь + Земля = Лава

- Напишите программу, которая реализует все эти элементы. 

- Каждый элемент необходимо организовать как отдельный класс. Если результат не определён, то возвращается None.

- Примечание: сложение объектов можно реализовывать через магический метод __add__.

- Дополнительно: придумайте свой элемент (или элементы), а также реализуйте его взаимодействие с остальными элементами.

"""


class Water:
    def __add__(self, other):
        if isinstance(other, Air):
            return Storm()
        elif isinstance(other, Fire):
            return Steam()
        elif isinstance(other, Earth):
            return Mud()
        else:
            return None

    def __str__(self):
        return "Вода"


class Air:
    def __add__(self, other):
        if isinstance(other, Water):
            return Storm()
        elif isinstance(other, Fire):
            return Lightning()
        elif isinstance(other, Earth):
            return Dust()
        else:
            return None

    def __str__(self):
        return "Воздух"


class Fire:
    def __add__(self, other):
        if isinstance(other, Water):
            return Steam()
        elif isinstance(other, Air):
            return Lightning()
        elif isinstance(other, Earth):
            return Lava()
        else:
            return None

    def __str__(self):
        return "Огонь"


class Earth:
    def __add__(self, other):
        if isinstance(other, Water):
            return Mud()
        elif isinstance(other, Air):
            return Dust()
        elif isinstance(other, Fire):
            return Lava()
        else:
            return None

    def __str__(self):
        return "Земля"


class Storm:
    def __str__(self):
        return "Шторм"


class Steam:
    def __str__(self):
        return "Пар"


class Mud:
    def __str__(self):
        return "Грязь"


class Lightning:
    def __str__(self):
        return "Молния"


class Dust:
    def __str__(self):
        return "Пыль"


class Lava:
    def __str__(self):
        return "Лава"


class Metal:
    def __add__(self, other):
        if isinstance(other, Fire):
            return Gold()
        elif isinstance(other, Water):
            return Rust()
        else:
            return None

    def __str__(self):
        return "Металл"


class Gold:
    def __str__(self):
        return "Золото"


class Rust:
    def __str__(self):
        return "Ржавчина"

w = Water()
f = Fire()
a = Air()
e = Earth()
m = Metal()
print(w + a)
print(w + f)
print(e + f)
print(m + f)
print(m + w)
print(w + m)
print(e + w)
print(f + w)

