from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name: str, salary: float):
        self.name = name 
        self.salary = salary

    @abstractmethod
    def get_details(self):
        pass

    @abstractmethod
    def calculate_bonus(self):
        pass

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department 

    def get_details(self):
        return f"Manager: {self.name}, Department: {self.department}, Salary: {self.salary}"
    
    def  calculate_bonus(self):
        return self.salary * 0.10
    
class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def get_details(self):
        return f"Developer: {self.name}, Programming Language: {self.programming_language},Salary: {self.salary}"

    def calculate_bonus(self):
        return self.salary * 0.05

# Klassdan foydalanish
manager = Manager(name="Alice", salary=120000, department="Sales")
# Yangi Manager yaratildi, ism: Alice, maosh: 120000, bo'lim: Sales

developer = Developer(name="Bob", salary=100000, programming_language="Python")
# Yangi Developer yaratildi, ism: Bob, maosh: 100000, dasturlash tili: Python

print(manager.get_details())
# Manager: Alice, Department: Sales, Salary: 120000
print(developer.get_details())
# Developer: Bob, Programming Language: Python, Salary: 100000

print(manager.calculate_bonus())
# Manager uchun bonus: 12000 so'm (10%)
print(developer.calculate_bonus())
# Developer uchun bonus: 5000 so'm (5%)