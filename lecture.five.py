# infinite tak chalega loop
# while True:
#     print("hello")

# count = 1
# while count <=2:
#     print("hello")
#     count+=1
# print(count)

# i=1
# while i<=5:
#     print("nasrina")
#     i+=1


#print number from 1 to 5
# i=1
# while i<=5:
#     print(i)
#     i+=1

# print("loop ended")   


# i=5
# while i>=1:
#     print(i)
#     i-=1

# print("loop ended")   


# infinite loop
# i=5
# while i<6:
#     print(i)
#     i<=1
# print("loop ended")    

# let's practice
# print numbers from 1 to 100.
# i=1
# while i<=100:
#     print(i)
#     i+=1

# print number from 100 to 1
# i=100
# while i>=1: 
#     print(i)
#     i-=1


# print the multiplication table os a number n.
# i=1
# while i<=10:
#     print(4*i)
#     i+=1

# n=int(input("enter number:"))
# i=1
# while i<=10:
#     print(n*i)
#     i+=1


# print the element of the following list using a loop:
# [1,4,9,16,25,36,49,64,81,100]

# nums= [1,4,9,16,25,36,49,64,81,100]
# idx = 0
# while idx <len(nums):
#     print(idx)
#     idx+=1


# nums= [1,4,9,16,25,36,49,64,81,100]
# heroes = ["iroman","thor","superman","batman"]
# idx = 0
# while idx <len(heroes):
#     print(heroes[idx])
#     idx+=1


# nums= [1,4,9,16,25,36,49,64,81,100]
# heroes = ["iroman","thor","superman","batman"]
# i = 0
# while i <len(heroes):
#     print(heroes[i])
#     i+=1


# search for a number x in this tuple using loop
# nums=(1,4,9,16,25,36,49,64,81,100)
# x=36
# i=0 #initislize
# while i<len(nums):
#     print(nums[i])
#     i+=1



# nums=(1,4,9,16,25,36,49,64,81,100)
# x=36
# i=0 
# while i<len(nums):
#     if(nums[i] == x):
#        print("found at idx",i)
#     else:
#        print("finding..")   
#     i+=1


# Break & continue(both are the keywords)
# Break: used to determinate the loop when encounterd
# continue: terminates execution in the current iteretaion & continues execution of the loop with the nest iteration.
# i=1
# while i<=5:
#     print(i)
#     if(i==1):
#         break
#     i+=1
# print("end of the loop")
 

# nums=(1,4,9,16,25,36,49,64,81,100)
# x=36
# i=0 
# while i<len(nums):
#     if(nums[i] == x):
#        print("found at idx",i)
#        break
#     else:
#        print("finding..")   
#     i+=1
# print("end of loop")    



# continue: terminates execution in the current iteretaion & continues execution of the loop with the nest iteration.
# i=0
# while i <= 5:
#     if(i==3):
#         i+=1
#         continue
#     print(i)
#     i=i+1


# i=0
# while i <= 10:
#     if(i%2==0):
#         i+=1
#         continue
#     print(i)
#     i=i+1

# i=2
# while i <= 10:
#     if(i%2!=0):
#         i+=1
#         continue
#     print(i)
#     i=i+1


# nums = [1,2,3,4,5]
# for val in nums:
#     print(val)\


# veggies = ["pototo", "brinjal", "ladyfinger", "cucumber"]
# for val in veggies:
#     print(val)


# tuple ka use kiya esme
# tup =(1,2,3,4,2,8,9)
# for num in tup:
#     print(num)


# str = "apnaCollage"
# for char in str:
#     print(char)
# else:
#     print("end")    


# str = "apnaCollage"
# for char in str:
#     if(char=='o'):
#      print("o found")
#      break
#     print(char)
# else:
#     print("end") 


# Let's practice
# using for 
# print the element of the following list using a loop
# [1,4,9,16,25,36,49,64,81,100]
# num = [1,4,9,16,25,36,49,64,81,100]
# for el in num:
#     print(el)


# search for a number x in this tuple using loop
# [1,4,9,16,25,36,49,64,81,100]
# num = [1,4,9,16,25,36,49,64,81,100]
# x=49
# idx = 0
# for el in num:
#     if(el==x):
#         print("number found at idx",idx)
#         break
#     idx+=1

# range
# print(range(5))

# seq = range(10)
# for i in seq:
#     print(i)

# for i in range(10): #range(stop)
#    print(i)

# for i in range(2,10):   #range(start,stop)
#     print(i)

# for i in range(2,10,2): #range(start,stop,step)
#     print(i)

# for i in range(1,100,2):
#     print(i)

# Let's practice
# using for & range()
# print number from 1 to 100.
# for i in range(1,101):
#     print(i)

# print number from 100 to 1
# for i in range (100, 0, -1):
#     print(i)


# print the table
# n= int (input("enter number:"))
# for i in range (1,11):
#     print(n*i)

# for i in range(5):
# #empty
#     print("some useful work")


# for i in range(5):
#     pass
# if i>5:
#   pass
# print("some sueful work")


# Let's practice
# WAP to find the sum of first n numbers.(using while)
# n=5
# for i in range(1,n+1):
#     print(i)


# n=7
# sum = 0
# for i in range(1,n+1):
#     sum+=i
#     print("total sum=",sum)

# WAP to find the factorials of first n numbers.(using for)
# n=8
# sum=0
# i=1
# while i<=n:
#     sum+=i
#     i+=1
# print("total sum=",sum)   
 

# n=5
# fact = 1
# i=1
# while i<=n:
#     fact *=i
#     i+=1
#     print("factorials=",fact)


# n=5
# fact = 1
# i=1
# for i in range(1,n+1):
#     fact *=i
#     print("factorials=",fact)


