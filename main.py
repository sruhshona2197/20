
# 41
class User:
    def __init__(self, username):
        self.username = username

    @property
    def upper(self):
        return self.username.upper()

u = User("admin")
print(u.upper)


# 42
class Product:
    def __init__(self, price):
        self.price = price

    def discount(self):
        return self.price * 0.9

p = Product(200)
print(p.discount())


# 43
class Parent:
    def show(self):
        return "Parent"

class Child(Parent):
    def show(self):
        return "Child"

c = Child()
print(c.show())


# 44
class School:
    def __init__(self, students):
        self.students = students

    def total(self):
        return len(self.students)

s = School(["Ali", "Vali"])
print(s.total())


# 45
class Robot:
    def action(self):
        return "Working"

r = Robot()
print(r.action())

