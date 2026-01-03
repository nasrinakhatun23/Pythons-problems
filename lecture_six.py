# -1
# def calc_sum(a,b):
#    sum = a+b
#    print(sum)
#    return sum
# calc_sum(15,10)
# calc_sum(2,10)
# calc_sum(12,17)

#normal
# a=5
# b=10
# sum=a+b
# print(sum)

# 2-
#function defination
# def calc_sum(a,b): #parameters 
#    return a+b
# sum = calc_sum(178,2221) #function call; argument
# print(sum)


#print hello  simple way only call
# def print_hello():
#     print("hello")
# print_hello()


#average of 3 numbers
# def calc_avg(a,b,c):
#     sum = a+b+c
#     avg =sum/3
#     print(avg)
#     return avg
# calc_avg(98,97,95)


# built -in function
# print()
# print("nasrina","shradhakhapra") #sep=""
# print("nasrina",end=" ") #sep=""
# print("shradhakhapra") #end = "\n"


# print("nasrina",end="&") #sep=""
# print("shradhakhapra") #end = "\n"


# print("nasrina",end="\n") #sep=""
# print("shradhakhapra") #end = "\n"


# def cal_prod(a=1, b=3):
#     print(a * b)
#     return a * b

# cal_prod()


# def cal_prod(a, b=3):
#     print(a * b)
#     return a * b

# cal_prod(2)


# def cal_prod(a=2,b):  # esme hamesa error ayega kyuki a main jo bhi value assign karte hain uske baad b main kuch assign karenge to error ayega aur b main value denge to error nhi ayega 
#     print(a * b)
#     return a * b

# cal_prod(2)


# Let's Practice
# WAF to print the length of a list.(list is the parameter)
# cities = ["delhi", "gurgaon", "noida", "pune", "mumbai", "chennai"]
# heroes = ["thor","ironman","captain america","shaktiman"]
# def print_len(list):
#     print(len(list))
# print_len(cities)
# print_len(heroes)


#WAP to print the element of a list in a single line.(list is the parameter)
# cities = ["delhi", "gurgaon", "noida", "pune", "mumbai", "chennai"]
# heroes = ["thor","ironman","captain america","shaktiman"]

# print(heroes[0], end=" ")
# print(heroes[1], end=" ")
# def print_len(list):

# print_len(heroes)    print(len(list))
# print_len(cities)



# cities = ["delhi", "gurgaon", "noida", "pune", "mumbai", "chennai"]
# heroes = ["thor","ironman","captain america","shaktiman"]

# def print_len(list):
#     print((list))

# def print_list(list):
#     for item in list:
#           print(item,end="")

# print_len(cities)  
# print()  
# print_list(heroes)      


heroes = ["thor", "ironman", "captain america", "shaktiman","spiderman"]

def print_len(list):
    print(len(list))

def print_list(list):
    for item in list:
        print(item, end=" ")

print_len(heroes)
print()
# print_list(heroes)


#WAF to find the factorial of n. (n is the parameter)
#simple
# n=5 
# fact =1 
# for i in range(1,n+1):
#     fact*=i
#     print(fact)

#Now function way
# def cal_fact(n):
#     fact =1
#     for i in range (1,n+1):
#         fact*=i
#     print(fact)  
# cal_fact(5)      



# WAf to convert USD TO INR
# def converter(usd_val):
#     inr_val= usd_val*83
#     print(usd_val,"USD=",inr_val,"INR")
# converter(73)




