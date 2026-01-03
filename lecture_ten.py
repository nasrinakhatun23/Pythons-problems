
#class and object using python
# class employee:
#   def putdata(self):
#     self.id = int(input("enter the employee id"))
#     self.name =input("enter the employee name")
#     self.salary = float(input("enter the employee salary"))
  
#   def display(self):
#     print("employee id:",self.id)
#     print("employee name:",self.name)
#     print("employee salary:",self.salary)
    
# a=employee()
# a.putdata()
# a.display()


# class and object using python
class student:
    def __init__(self,my_roll,my_name,my_marks):
        self.rollno = my_roll
        self.name = my_name
        self.marks = my_marks

    def average(self):
        return sum(self.marks)/len(self.marks)


first_student= student(1,'varun',[50,60,70,80,90])

print(first_student.name)
print(first_student.average())    