"""
1․ Գրել MyList class, որը կունենա գրեթե բոլոր այն մեթոդները և ֆունկցիոնալությունը, որը ունի list class-ը առանց ժառանգելու։
Shared in
"""
#
# class MyList:
#     def __init__(self, *args):
#         self.list = []
#
#     def append(self, *args, **kwargs):
#         self.list.append(*args, **kwargs)
#
#     def copy(self):
#         return MyList(self.list)
#
#     def reverse(self):
#         self.list = self.list[::-1]
#
#     def count(self, value):
#         c = 0
#         for i in self.list:
#             if i == value:
#                 c += 1
#         return c
#
#     def extend(self, value):
#         for i in value:
#             self.list.append(i)
#
#     def __repr__(self):
#         return f"MyList({self.list})"
#
#     def __len__(self):
#         return len(self.list)
#
#     def __getitem__(self, item):
#         return self.list[item]
#
#     def __setitem__(self, key, value):
#         self.list[key] = value
#
#     def __delitem__(self, value):
#         del self.list[value]
#
# l = MyList([3, 6, 4])
# l.append(2)
# l.extend([5, 8])
# l.reverse()
# print(l)


"""
9. Совместное проживание

- Чтобы понять, стоит ли ему жить с кем-то или всё же лучше остаться в гордом одиночестве, 
  Артём решил провести довольно необычное исследование. 

- Для этого он реализовал модель человека и модель дома.

- Человек может:
  -- есть (еда -20, сытость +20),
  -- работать (сытость -30, деньги +40, позитив -30),
  -- играть (сытость -15, позитив +30),
  -- ходить в магазин за едой (еда +40, деньги -20, позитив -20),
  -- отдыхать (сытость -10, позитив +10).

- У человека есть:
  -- имя, 
  -- степень сытости (изначально 50),
  -- степень позитива (изначально 50),
  -- дом.

- В доме есть холодильник с едой (изначально 50 еды) и тумбочка с деньгами (изначально 0 денег).
- Если сытость человека или позитив становится меньше нуля, то человек умирает.

- Логика действий человека определяется следующим образом:
  -- Генерируется число кубика от 1 до 6.
  -- Если сытость < 20, то поесть.
  -- Иначе, если позитива < 20, то поиграть.
  -- Иначе, если еды в доме < 20, то сходить в магазин.
  -- Иначе, если денег в доме < 50, то работать.
  -- Иначе, если кубик равен 1, то работать.
  -- Иначе, если кубик равен 2, то поесть.
  -- Иначе, если кубик равен 3, то поиграть.
  -- Иначе отдыхать.
- По такой логике эксперимента человеку надо прожить 365 дней.

- Реализуйте такую программу и создайте двух людей, живущих в одном доме. 
- У каждого человека можете поставить свои значения изменения состояния при разных действий.
- Можете добавить элемент случайности.
- Проверьте работу программы несколько раз. Надеемся, эти люди живы...

"""
# import random
# class House:
#     def __init__(self):
#         self.food = 50
#         self.money = 0
#
# class Person:
#     def __init__(self, name, house):
#         self.name = name
#         self.satiety = 50
#         self.happiness = 50
#         self.house = house
#     def eat(self):
#         if self.house.food >= 20:
#             self.house.food -= 20
#             self.satiety += 20
#
#     def work(self):
#         if self.satiety >= 30:
#             self.satiety -= 30
#             self.house.money += 50
#             self.happiness -= 30
#
#     def play(self):
#         if self.satiety >= 15:
#             self.satiety -= 15
#             self.happiness += 30
#
#
#     def shop(self):
#         if self.house.money >= 20:
#             self.house.money -= 20
#             self.happiness -= 20
#             self.house.food +=40
#
#     def rest(self):
#         if self.satiety >= 10:
#             self.satiety -= 10
#             self.happiness += 30
#
#
#
#
#     def is_alive(self):
#         if self.satiety < 0 and self.happiness < 0:
#             print("К сожалению, они умерли.")
#             return False
#         else:
#             return True
#
#     def act(self):
#         a = random.randint(1, 6)
#         if self.satiety < 20:
#             self.eat()
#             print("надо поесть.")
#         elif self.happiness < 20:
#             self.play()
#             print("надо поиграть.")
#         elif self.house.food < 20:
#             self.shop()
#             print("надо сходить в магазин.")
#         elif self.house.money < 20:
#             self.work()
#             print("надо работать.")
#         elif a == 1:
#             self.work()
#             print("надо работать.")
#         elif a == 2:
#             self.eat()
#             print("надо поесть.")
#         elif a == 3:
#             self.play()
#             print("надо поиграть.")
#         else:
#             self.rest()
#
#         return self.is_alive()
#
# h = House()
# artur = Person("Artur", h)
# maria = Person("Мaria", h)
#
# for i in range(1, 366):
#     print(f"День - {i} ")
#     artur.act()
#     maria.act()
#     if artur.is_alive() == True and maria.is_alive() == True:
#         print("Они продолжают жить.")
#     else:
#         print("К сожалению, они умерли.")
#
#
#
