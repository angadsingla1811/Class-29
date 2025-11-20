#Inheritance + Your own property
class Person:
    def __init__(self, name, idnumber):
        
        self.name = name
        self.idnumber = idnumber

    def Display(self):
        print(self.name)
        print(self.idnumber)

class Employee (Person):
    def __init__(self, name, idnumber, salary, post):
        super().__init__(name, idnumber)
        self.salary = salary
        self.post = post

obj = Employee("Angad the best employee", 67 , 9999999999999999, "Boss")

obj.Display()