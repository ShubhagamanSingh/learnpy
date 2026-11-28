"""Question 7: Single, multilevel, multiple, and hierarchical inheritance.

Inheritance lets a child class reuse and extend a parent class. Single
inheritance has one direct parent. Multilevel inheritance forms a chain.
Multiple inheritance combines more than one parent (Python resolves methods
using the method-resolution order, or MRO). Hierarchical inheritance gives one
parent multiple children. The compact examples below demonstrate all four.
"""


# Single inheritance: Dog has one parent, Animal.
class Animal:
    def speak(self) -> str:
        return "Some animal sound"


class Dog(Animal):
    def speak(self) -> str:
        return "Woof"


# Multilevel inheritance: LivingThing -> Person -> Teacher.
class LivingThing:
    def status(self) -> str:
        return "alive"


class Person(LivingThing):
    def introduce(self) -> str:
        return "I am a person"


class Teacher(Person):
    def teach(self) -> str:
        return "Teaching Python"


# Multiple inheritance: SmartPhone combines Camera and Phone.
class Camera:
    def take_photo(self) -> str:
        return "Photo captured"


class Phone:
    def call(self) -> str:
        return "Calling..."


class SmartPhone(Camera, Phone):
    pass


# Hierarchical inheritance: Circle and Rectangle share Shape.
class Shape:
    def color(self) -> str:
        return "blue"


class Circle(Shape):
    pass


class Rectangle(Shape):
    pass


if __name__ == "__main__":
    print("Single:", Dog().speak())
    teacher = Teacher()
    print("Multilevel:", teacher.status(), teacher.introduce(), teacher.teach())
    phone = SmartPhone()
    print("Multiple:", phone.take_photo(), phone.call())
    print("Hierarchical:", Circle().color(), Rectangle().color())
    print("SmartPhone MRO:", [item.__name__ for item in SmartPhone.mro()])
