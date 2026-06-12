 #Create a class Employee with: (3 Marks)
#• Private variable __salary = 50000
#• Method increment() fi salary += 10000
#• Method deduct() fi salary -= 5000
#• Method get_salary() fi print salary
#Create 2 objects and call all methods on both.

class Employee:
    def __init__(self):
        self.__salary = 50000 
    def increment(self):
        self.__salary += 10000
    def deduct(self):
        self.__salary -= 5000
    def get_salary(self):
        print("Salary =", self.__salary)
emp1 = Employee()
emp2 = Employee()
print("Employee 1:")
emp1.get_salary()
emp1.increment()
emp1.get_salary()
emp1.deduct()
emp1.get_salary()
print("\nEmployee 2:")
emp2.get_salary()
emp2.increment()
emp2.get_salary()
emp2.deduct()
emp2.get_salary()