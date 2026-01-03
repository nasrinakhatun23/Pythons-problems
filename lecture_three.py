# list and tuples
# marks = [94.4,87.5,95.2,66.4,45.1]
# print(marks)
# print(type(marks))
# print(len(marks))
# print(marks[0])
# print(marks[1])

# mutable
# student = ["karan", 95.4, 17, "Delhi"]
# print(student[0])
# student[0] = "arjun"
# print(student)

# marks =[85,94,76,63,48]
# print(marks[1:])

# marks =[85,94,76,63,48]
# print(marks[-3:-1])

#append method
# list =[2,1,3]
# list.append(4)
# print(list)

#sort method
# list =[2,1,3]
# print(list.sort())
# print(list)


#reverse
# list =[2,1,3]
# print(list.sort(reverse=True))
# print(list)

#sort
# list = ["banana","litchi","apple"]
# print(list.sort())
# print(list)

#sort
# list = ["a","d","e","f","c","b"]
# print(list.sort())
# print(list)


#reverse
# list = ["a","d","e","f","c","b"]
# list.reverse()
# print(list)

#insert
# list = [2,1,3]
# list.insert(1,5)
# print(list)

#pop
# list = [2,1,3,1]
# list.pop(2)
# print(list)

#remove
# list = [2,1,3,1]
# list.remove(2)
# print(list)


#tuples
# tup = (2,1,3,1)
# print(type(tup))


# tup = (2,1,3,1)
# print(tup[0])
# print(tup[1])


# tup = (2,1,3,1)
# print(tup[0])
# print(tup[1])
# tup[0] = 5


# tup =(1,)
# print(tup)
# print(type(tup))

# tup =(1)
# print(tup)
# print(type(tup))

# tup =(1.0)
# print(tup)
# print(type(tup))


# tup = ("hello")
# print(tup)
# print(type(tup))

# tup = (1,2,3,4)
# print(tup)
# print(type(tup))


# tup = ("hello",)
# print(tup)
# print(type(tup))


# Let's Practice
#WAP to ask the user to enter names of their 3 favorite movies & store them in a list
# movie = []
# mov1 = input("enter 1st movie:")
# mov2 = input("enter 2st movie:")
# mov3 = input("enter 3st movie:")
# movie.append(mov1)
# movie.append(mov2)
# movie.append(mov3)
# print(movie)


# movies = []
# mov = input("enter 1st movie:")
# movies.append(mov)
# mov = input("enter 1st movie:")
# movies.append(mov)
# mov = input("enter 1st movie:")
# movies.append(mov)
# print(movies)

# movies = []
# movies.append(input("enter 1st movie:"))
# movies.append(input("enter 1st movie:"))
# movies.append(input("enter 1st movie:"))
# print(movies)


# WAP to check if a list contain a palindrom of elements.(hint use copy() method)
# [1,2,3,2,1]  [1,"abc","abc",1]
# list1 =  [1,2,1]
# # list2 =  [1,2,3]
# copy_list1 = list1.copy()
# copy_list1.reverse()

# if(copy_list1 == list1):
#     print("palindrome")
# else:
#     print("not palindrom")    


# list1 =  [1,2,1,7]
# # list2 =  [1,2,3]
# copy_list1 = list1.copy()
# copy_list1.reverse()

# if(copy_list1 == list1):
#     print("palindrome")
# else:
#     print("not palindrom") 

# Let's practice
# WAP to count the number of students  with the  "A" grade in the following tuple.
# ["c","d","a","a","b","b","a"]

# grade = ("c","d","a","a","b","b","a")
# print(grade.count("d"))


# Store the above value in a list & sort them from "a" to "d"
# grade = ["c", "d", "a", "a", "b", "b", "a"]
# grade.sort()
# print(grade)