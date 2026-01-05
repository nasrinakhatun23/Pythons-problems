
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
# class student:
#     def __init__(self,my_roll,my_name,my_marks):
#         self.rollno = my_roll
#         self.name = my_name
#         self.marks = my_marks

#     def average(self):
#         return sum(self.marks)/len(self.marks)


# first_student= student(1,'varun',[50,60,70,80,90])

# print(first_student.name)
# print(first_student.average())  
  

# class faculty:
#     def __init__(self,a,b,c):
#         self.f_id=a
#         self.name=b
#         self.salary=c
#     def display(self):
#         print("faculty id:", self.f_id)
#         print("faculty name:", self.name)
#         print("faculty slary:",self.salary)

# a=faculty(1,"varunf",10000)
# a.display()           



# class faculty:
#   def __init__(self):
#     self.id =int(input("enter the faculty id"))
#     self.name =input("enter the faculty name")
#     self.salary =float(input("enter the faculty salary"))
#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name:",self.name)
#     print("faculty salary:",self.salary)
    
# b=faculty()
# b.display()
    

# Constructor
# class faculty:
#   def __init__(self):
#     self.id =int(input("enter the faculty id"))
#     self.name =input("enter the faculty name")
#     self.salary =float(input("enter the faculty salary"))
#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name:",self.name)
#     print("faculty salary:",self.salary)
    
# b=faculty()
# b.display()
    

#Constructor with parameters
# class faculty:
#   def __init__(self,a,b,c):
#     self.id =a
#     self.name =b
#     self.salary =c
#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name:",self.name)
#     print("faculty salary:",self.salary)
    
# b=faculty(1,"varun",1000)
# b.display()
      


# class OTTSubcription:
#   def __init__ (self,subscription_id,plan,total_payment):
#     self.id=subscription_id
#     self.name=plan
#     self.total_payment=total_payment
  
#   def Subscribe(self):
#     print(f"Subscriber with{self.id}id Subscribed to the plan{self.name}plan")

#   def UnSubscribe(self):
#     print(f"Subscriber with{self.id}id UnSubscribed to the plan{self.name}plan")

# netflix=OTTSubcription(12211,"monthly",100)
# netflix.name
# netflix.Subscribe()
# netflix.UnSubscribe()


# class PremiumSubcription(OTTSubcription):
#   def __init__ (self,subscription_id,plan,total_payment,screens):
#     self.id=subscription_id
#     self.name=plan
#     self.total_payment=total_payment
#     self.max_screens=screens
  
#   def Subscribe(self):
#     print(f"Subscriber with{self.id}id Subscribed to the plan{self.name}plan")

#   def UnSubscribe(self):
#     print(f"Subscriber with{self.id}id UnSubscribed to the plan{self.name}plan")

#   def set_max_screens(self,screens):
#     self.max_screens=screens
#     print(f"max screens updted to {self.max_screens} in premium Plan")

# netflix=PremiumSubcription(12211,"monthly",1200,1)
# netflix.Subscribe()
# netflix.set_max_screens(4)



# class OTTSubcription:
#   def __init__ (self,subscription_id,plan,total_payment):
#     self.id=subscription_id
#     self.name=plan
#     self.total_payment=total_payment
  
#   def Subscribe(self):
#     print(f"Subscriber with{self.id}id Subscribed to the plan{self.name}plan")
    
#   def UnSubcribe(self):
#     print(f"Subscriber with{self.id}id UnSubscribed to the plan{self.name}plan")
    
# class PremiumSubcription(OTTSubcription):
#   def __init__ (self,subscription_id,plan,total_payment,screens):
#     self.id=subscription_id
#     self.name=plan
#     self.total_payment=total_payment
#     self.max_screens=screens
  
#   def Subscribe(self):
#     print(f"Subscriber with{self.id}id Subscribed to the plan{self.name}plan")

#   def UnSubscribe(self):
#     print(f"Subscriber with{self.id}id UnSubscribed to the plan{self.name}plan")

#   def set_max_screens(self,screens):
#     self.max_screens=screens
#     print(f"max screens updted to {self.max_screens} in premium Plan")

# netflix=PremiumSubcription(12211,"monthly",1200,1)
# netflix.Subscribe()
# netflix.set_max_screens(4)



# class OTTSubcription:
#   def __init__ (self,subscription_id,plan,total_payment):
#     self.id=subscription_id
#     self.name=plan
#     self.total_payment=total_payment
  
#   def Subscribe(self):
#     print(f"Subscriber with{self.id}id Subscribed to the plan{self.name}plan")
    
#   def UnSubcribe(self):
#     print(f"Subscriber with{self.id}id UnSubscribed to the plan{self.name}plan")
    
# class PremiumSubsciption(OTTSubcription):
#   def __init__(self,subscription_id,plan,total_payment,screens):
#     super().__init__(subscription_id,plan,total_payment)
#     self.max_screens = screens

#   def set_max_screens(self,screens):
#     self.max_screens=screens
#     print(f"max screens updated to {self.max_screens} in premium plan")

# netflix=PremiumSubsciption(122211,"monthly",120003,1)
# netflix.Subscribe()
# netflix.set_max_screens(4)




# netflix.Subscribe()
# netflix.set_max_screens(4)

# class faculty:
#   def __init__(self):
#     self.id = int(input("enter the id"))
#     self.name=input("enter the name")
#     self.salary= float(input("enter the salary"))
#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name",self.name)
#     print("faculty salary",self.salary)
    
# b=faculty()
# b.display()

# class faculty:
#   def __init__(self,a,b,c):
#     self.id = a
#     self.name=b
#     self.salary=c
#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name",self.name)
#     print("faculty salary",self.salary)
    
# b=faculty(1,"ankit",80000)
# b.display()


class OOTSubsciption:
  def __init__(self,subscription_id,plan,total_payment):
     self.id=subscription_id
     self.plan=plan
     self.total_payment=total_payment
     
  def Subscribe(self):
    print(f"Subscribe with{self.id} id Subscribed to the {self.plan} plan")
    
  def UnSubscribed(self):
    print(f"Subscribe with {self.id} is UnSubscribed to the {self.plan} plan")


# class PremiumSubsciption(OOTSubsciption):
#   def __init__ (self,subscription_id,plan,total_payment,screens):
#      super().__init__(subscription_id,plan,total_payment,)
#      self.max_screen = screens
  
#   def set_max_screen(self,screens):
#     print(f"max screen updated {self.max_screen} in premium plan")
       
# netflix =PremiumSubsciption(1,"monthly",120000,3)
# netflix.Subscribe()
# netflix.UnSubscribed()
# netflix.set_max_screen(4)




# class faculty:
#   def __init__(self):
#     self.id=int(input("enter the faculty id"))
#     self.name=input("enter the faculty name")
#     self.salary = float(input("enter the faculty salary"))
    

#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name:",self.name)
#     print("faculty salary:",self.salary)
    
# b=faculty()
# b.display()



# class faculty:
#   def __init__(self,a,b,c):
#     self.id=a
#     self.name=b
#     self.salary =c
    

#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name:",self.name)
#     print("faculty salary:",self.salary)
    
# b=faculty(1,"ankit",90000)
# b.display()




# class OOTSubsciption:
#   def __init__(self,subscription_id,plan,total_payment):
#    self.id =subscription_id
#    self.plan=plan
#    self.total_payment=total_payment
  
#   def Subscribe(self):
#     print(f"Subscribe {self.id} with Subscribe {self.plan}")
    
#   def UnSubscribed(self):
#     print(f"Subscribe {self.id} with UnSubscribed{self.plan}")
    

# netflix=OOTSubsciption(122212,"monthly",2000)
# netflix.Subscribe()
# netflix.UnSubscribed()




class OOTSubsciption:
  def __init__(self,subscription_id,plan,total_payment):
    self.id =subscription_id
    self.plan=plan
    self.total_payment=total_payment
  
  def Subscribe(self):
    print(f"Subscribe with {self.id} with Subscribe {self.plan} plan")
    
  def UnSubscribed(self):
    print(f"Subscribe with {self.id} with UnSubscribed {self.plan} plan")
    

class PremiumSubsciption(OOTSubsciption):
  def __init__ (self,subscription_id,plan,total_payment,screens):
     super().__init__(subscription_id,plan,total_payment)
     self.max_screens = screens

  def set_max_screens(self,screens):
    print(f"max screens updated {self.max_screens}")


c = PremiumSubsciption(1200,"monthly",2000,4)
c.Subscribe()
c.UnSubscribed()
c.set_max_screens(4)





# class faculty:
#   def __init__(self):
#     self.id= int(input("enter the faculty id"))
#     self.name= input("enter the faculty name")
#     self.salary= input("enter the faculty salary")
  
#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name:",self.name)
#     print("faculty salary:",self.salary)
  
# c=faculty()
# c.display()



# class faculty:
#   def __init__(self,a,b,c):
#     self.id=a 
#     self.name=b
#     self.salary=c
  
#   def display(self):
#     print("faculty id:",self.id)
#     print("faculty name:",self.name)
#     print("faculty salary:",self.salary)
  
# c=faculty(1,"kajal",40000)
# c.display()



#   class OOTSubsciption:
#     def __init__(self,subscription_id,plan,total_payment):
#       self.id = subscription_id
#       self.plan = plan
#       self.total_payment = total_payment
#     def Subscribe(self):
#      print(f"Subscribe {self.id} Subscribe with {self.plan} plan")
     
#     def UnSubscribed(self):
#      print(f"Subscribe {self.id} UnSubscribed with {self.plan} plan")
     
# a=OOTSubsciption(1,"monthly",40000)
# a.Subscribe()
# a.UnSubscribed()




# class OOTSubsciption:
#       def __init__(self,subscription_id,plan,total_payment):
#         self.id = subscription_id
#         self.plan =plan
#         self.total_payment = total_payment
#       def Subscribe(self):
#        print(f"Subscribe {self.id} Subscribe with {self.plan} plan")
     
#       def UnSubscribed(self):
#        print(f"Subscribe {self.id} UnSubscribed with {self.plan} plan")
     
#       class PremiumSubsciption(OOTSubsciption):
#        def __init__(self,subscription_id,plan,total_payment,screen):
#         super().__init__(subscription_id,plan,total_payment)
#         self.max_screen=screen
    
#       def set_max_screen(self,screen):
#        print(f"updated screen {self.max_screen} with plan ")

# netflix=PremiumSubsciption(120022,"monthly",1200,4)
# netflix.Subscribe()
# netflix.UnSubscribed()
# netflix.set_max_screens(4)



# class faculty:
#     def __init__(self):
#       self.id =int(input("enter the faculty id"))
#       self.name=input("enter the faculty name")
#       self.salary= float(input("enter the faculty salary"))
      

#     def display(self):
#      print("faculty id:",self.id)
#      print("faculty name:",self.name)
#      print("faculty salary:",self.salary)
# a=faculty()
# a.display()




# class faculty:
#     def __init__(self,a,b,c):
#       self.id =a
#       self.name=b
#       self.salary=c
      

#     def display(self):
#      print("faculty id:",self.id)
#      print("faculty name:",self.name)
#      print("faculty salary:",self.salary)
# a=faculty(1,"kajal",80000)
# a.display()



# class OOTSubsciption:
#   def __init__(self,subscription_id,plan,total_payment):
#     self.id= subscription_id
#     self.plan=plan
#     self.total_payment=total_payment
#   def Subscribe(self):
#     print(f"subscribe with {self.id} subscribe with {self.plan} plan")
  
#   def UnSubscribed(self):
#     print(f"subscribe with {self.id} with UnSubscribed {self.plan} plan")
    
# a=OOTSubsciption(1,"monthly",1200)
# a.Subscribe()
# a.UnSubscribed()


class OOTSubsciption:
  def __init__(self,subscription_id,plan,total_payment):
    self.id= subscription_id
    self.plan=plan
    self.total_payment=total_payment
  def Subscribe(self):
    print(f"subscribe with {self.id} subscribe with {self.plan} plan")
  
  def UnSubscribed(self):
     print(f"subscribe with {self.id} with UnSubscribed {self.plan} plan")
    
class PremiumSubsciption(OOTSubsciption):
  def __init__(self,subscription_id,plan,total_payment,screen):
     super().__init__(subscription_id,plan,total_payment)
     self.max_screen=screen
  
  def set_max_screens(self):
    print(f"updated screen feature {self.max_screen} with plan")
netflix=PremiumSubsciption(12012,"monthly",2000,4)
netflix.set_max_screens()