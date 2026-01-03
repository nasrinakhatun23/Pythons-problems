# class Car:
#     color ="blue"

# car1 =Car()
# print(car1.color)


# class Car:
#     color ="blue"
#     brand = "mercedes"

# car1 =Car()
# print(car1.color)
# print(car1.brand)


# __init__ function
# class Student:
#     def __init__(self,fullname):
#         self.name = fullname
#         print("adding new Student in Database..")

# s1 = Student("karan")
# print(s1.name) 

# s2 = Student("arjun")
# print(s2.name)   
    

#same
# __init__ function
# class Student:
#     def __init__(self,name):
#         self.name = name
#         print("adding new Student in Database..")

# s1 = Student("karan")
# print(s1.name) 

# s2 = Student("arjun")
# print(s2.name)


#same
# __init__ function
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#         print("adding new Student in Database..")

# s1 = Student("karan",97)
# print(s1.name, s1.marks) 

# s2 = Student("arjun",88)
# print(s2.name,s2.marks)



#same
# __init__ function
# class Student:
     
     #default constructor
    #  def __init__(self):
    #       pass
     #parameterized constructor
#      def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#         print("adding new Student in Database..")

# s1 = Student("karan",97)
# print(s1.name, s1.marks) 

# s2 = Student("arjun",88)
# print(s2.name,s2.marks)



#same
# __init__ function
# class Student:

#     college_name = "ABC College"
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
       
#     def welcome(self):
#         print("welcome student,",self.name)

#     def get_marks(self):
#         return self.marks    


# s1 = Student("karan",97)
# s1.welcome()
# print(s1.get_marks())


# Let's Practice
# Create student class that taken name & marks of 3 subjects as argument in construcor.
# Then create a method  to print the average .



##class and method used(class and object using python)
# class employee:
#     def putdata(self):             #method1
#         self.id=int(input("enter employee id"))
#         self.name=input("enter employee name")

#         self.salary=float(input("enter employee salary"))
#     def display(self):                   #method2
#             print("employee id:",self.id)
#             print("employee name:",self.name)
#             print("employee salary:",self.salary)
# a=employee()
# a.putdata()
# a.display()


# class employee: 
#     def pudata(self):
#         self.id = int(input("enter  employee id"))
#         self.name = input("enter employee name")
#         self.salary = float(input("enter employee salary"))
#     def display(self):
#         print ("employee id:",self.id)
#         print("employee name:",self.name)
#         print("employee salary:",self.salary)
# a=employee()
# a.pudata()
# a.display()




# class employee:
#     def putdata(self):
#         self.id = int(input("enter employee id"))
#         self.name = input("enter employee name")
#         self.salary =float(input("enter employee salary"))

#     def display(self):
#         print("employee id:",self.id)
#         print("employee name :",self.name)
#         print ("employee salary:",self.salary)
# a=employee()
# a.putdata()
# a.display() 