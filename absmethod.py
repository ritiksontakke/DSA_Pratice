from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def __init__(self,name):
        self.name = name

    @abstractmethod
    def claculated_salary(self):
        pass

class FullTime(Employee):
    def __init__(self, name,monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def claculated_salary(self):
        return self.monthly_salary

class PartTime(Employee):
    def __init__(self, name,hours,rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate

    def claculated_salary(self):
        return self.hours * self.rate

class Intern(Employee):
    def __init__(self, name,stipend):
        super().__init__(name)
        self.stipend = stipend

    def claculated_salary(self):
        return self.stipend

def total_payroll(employees):
    total = 0
    for emp in employees:
        total += emp.claculated_salary()
    return total


staff = [FullTime("Ritik", 50000), PartTime("Aman", 80, 300), Intern("Neha", 10000)]
for e in staff:
    print(f"{e.name}: ₹{e.claculated_salary()}")
print("Total payroll: ₹", total_payroll(staff))