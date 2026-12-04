# 🟢 Easy (warm-up)
# Q1. 🐾 Animal Sound
# Abstract class Animal, abstract method sound()
# Child: Dog, Cat, Cow
# Sabko ek list mein daalo aur loop chalao
# Expected output:

# Bhow Bhow
# Meow
# Moo

from abc import ABC,abstractmethod

class Animal(ABC):

    @abstractmethod
    def Sound(self):
        pass

class Dog(Animal):

    def Sound(self):
        print("Bhow Bhow")

class Cat(Animal):

    def Sound(self):
        print("Meow")

class Cow(Animal):

    def Sound(self):
        print("Moo")

animals = [Dog(), Cat(), Cow()]     # 👈 list mein 3 objects

for a in animals:                   # 👈 har animal ek-ek karke
    a.Sound()                    # 👈 uski awaaz nikalo