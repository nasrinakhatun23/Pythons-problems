# info = {
#     "key" : "value",
#     "name" : "apnacollage",
#     "learning" : "coding",
#     "age" : 35,
#     "is_adult" : True,
#     "marks" : 94.4
# }
# print(info)

# "dictnory main list and tuple bhi store kar skate hain"
# info = {
#     "key" : "value",
#     "subject" : ["python", "c", "java"],
#     "topic" : ("dict", "set"),
#     "age" : 35,
#     "is_adult" : True,
#     12.99 : 94.4
# }
# print(info)


# info = {
#     "name": "apnacollage",
#     "subjects": ["python","c","java"],
#     "topic": ("dict","set"),
#     "age" : 35,
#     "is_adult": True,
#     12.99: 94.4
# }
# info["name"]="shradhakhapra"
# info["surname"]="khapra"
# print(info)


# create a empty dictonary
# info = {
#     "name": "apnacollage",
#     "subjects": ["python","c","java"],
#     "topic": ("dict","set"),
#     "age" : 35,
#     "is_adult": True,
#     12.99: 94.4
# }

# null_dict= {}
# null_dict["name"] = "apnacollage"
# print(null_dict)


# students = {
#     "name": "nasrina",
#     "subject": {
#         "phy":97,
#         "che":98,
#         "maths":96
#     }

# }
# print(students)


#reyturns all keys
# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# print(len(list(students.keys())))


#return all values
# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# print(list(students.values()))


# returns all the keys and values
# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# print((students.items()))


# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# print(list(students.items()))


# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# pairs = (list(students.items()))
# print(pairs[0])


# returns the key according to value
# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# print(students["name"])
# print(students.get("name"))


# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# # print(students["name2"])  #error
# print(students.get("name2")) #no error-> none


#inserts the specified items to the dictionary
# students = {
#     "name": "rahul kumar",
#     "class": 12,
#     "subject":{
#         "phy":98,
#         "che":99,
#         "math":96
#     }
# }
# # students.update({"city": "delhi"})
# # print(students)
# new_dict = {"city": "delhi"}
# students.update(new_dict)
# print(students)



# set
# collection = {1,2,3,4,}
# print(collection)
# print(type(collection))


# collection = {1,2,2,2, "hello","world","hello"}
# print(collection)
# print(type(collection))


# collection = {1,2,2,2, "hello","world",4}
# print(collection)
# print(type(collection))


# collection = {1,2,2,2, "hello","world",4}
# print(collection)
# print(len(collection))


# emty set create 
# collection = set() #empty dictionary; syntax
# print(type(collection))


# collection main value add
# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add(2)
# print(collection)

#values removes
# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add(2)
# collection.remove(1)
# print(collection)


# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add(2)
# collection.remove(7)
# print(collection)  esme error ayega kyuki 7 liya hi nhi hain maine
 

#pass the tuple
# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add("apnacollage")
# collection.add((1,2,3))
# print(collection)


# lenth nikala
# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add("apnacollage")
# collection.add((1,2,3))
# print(len(collection))

#clear ho jayega jab use karungi clear total length main se
# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add("apnacollage")
# collection.add((1,2,3))
# collection.clear()
# print(len(collection))


#pop method
#remove a random value
# collection = {"hello", "apnacollage","world", "coding","python"}
# print(collection.pop())
# print(collection.pop())


#union(combins the both set value  & return new)
# set1 = {1,2,3}
# set2 = {2,3,4}
# print(set1.union(set2))  #{1,2,3,4}

#intersection
# set1 = {1,2,3}
# set2 = {2,3,4}
# print(set1.intersection(set2)) #{2,3}

# let's practice
# store following word meaning in a python dictionary:
# table:"a piece of furniture", "list of facts & figures"
# cat: "a small animal"

# dictionary ={
#     "cat": "a small animal",
#     "table": ["a piece of furniture", "list of facts & figures"]
# }
# print(dictionary)


# you are given a list of subjets for students. assume one classromm is required for 1 subject. how many classrooms are needed by all students
# "python","java","c++","python","javascript","java","python","java","c++","c"
# subject = {
#     "python","java","c++","python","javascript","jav",
#     "python","java","c++","c"
# }
# print(subject)


# let's practice
# WAP to enter marks of 3 subjects from the user and store them in a dictionary .start with an empty dictionary & add one by one . use subject name as key & marks as value
# marks = {}
# x = int(input("enter phy:"))
# marks.update({"phy": x})

# x = int(input("enter math:"))
# marks.update({"math": x})

# x = int(input("enter che:"))
# marks.update({"che": x})
# print(marks)

# figure out a way to store 9 & 9.0 as seprate values in the set.
# (you can take help of built-in data types)
# values = {9,9.25,8,8.0}
# print(values)

# values = {9,"9.0"}
# print(values)

#in the form of tuples
# values ={
#     ("float",9.0),
#     ("int",9)
# }
# print(values)
