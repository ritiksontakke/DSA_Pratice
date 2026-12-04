# Q2. 🚗 Vehicle Start/Stop
# Abstract class Vehicle, abstract methods start(), stop()
# Normal method horn() → print "Pee Pee!"
# Child: Car, Bike
# Bonus: Vehicle() banake error dekho

# 💡 Hint: horn() pe @abstractmethod mat lagana.

from abc import ABC , abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def Start(self):
        pass

    @abstractmethod
    def Stop(self):
        pass

class Car(Vehicle):

    def Start(self):
        print("car start!")

    def horn(self):
        print("pee pee")
    def Stop(self):
        print("car stop")

class bike(Vehicle):

    def Start(self):
        print("car start!")

    def horn(self):
        print("pee pee")
    def Stop(self):
        print("car stop")

vech = [Car() , bike()]

for a in vech:
    a.Start()
    a.Stop()
    a.horn()