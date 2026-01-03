#recursive function 
# def show(n):
#     if(n==0):
#         return 
#     print(n)
#     show(n-1)

# show(5) 


# def show(n):
#     if(n==0):
#         return 
#     print(n)
#     show(n-1)
#     print("end")

# show(5)


#recursion
#return n!
# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n*fact(n-1)
# print(fact(5))


# def fact(n):
#     if(n==1 or n==0):
#         return 1
#     return fact(n-1)*n
# print(fact(4))

# Let's practice 
# write a recursive function to calculate the sum of the first n natural number
# def cal_sum(n):
#     if(n==0):
#         return
#     print(n)
#     cal_sum(n-1)
# cal_sum(5)



# def cal_sum(n):
#     if(n==0):
#         return 0
#     return cal_sum(n-1)+n
# sum=cal_sum(5)
# print(sum)



# write a recursive fucntion to print all element in a list 
# hint: use list & index as parameters]
# def print_list(list,idx=0):
#     if(idx == len(list)):
#         return 
#     print(list[idx])
#     print_list(list,idx+1)

#     fruits = ["mango", "litchi","apple","banana"]
#     print_list(fruits)
