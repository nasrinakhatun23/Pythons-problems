# f=open("demo.txt","r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()


# f=open("demo.txt","rt")
# data = f.read()
# print(data)
# print(type(data))
# f.close()


#data = f.read()
# f=open("demo.txt","r")
# data = f.read(6)
# print(data)

# f.close()


# data = f.readline()
# f=open("demo.txt","r")
# line1 = f.readline()
# print(line1)

# line2 = f.readline()
# print(line2)

# line3 = f.readline()
# print(line3)

# f.close()


# f=open("demo.txt","a")
# f.write("Then I'will move to ReactJS")
# f.close()


# f=open("demo.txt","a")
# f.write("\nAfter that nodeJS")
# f.close()


# f=open("sample.txt","w")
# f.close

# abcs is a sample file
# f = open("demo.txt","r+")
# f.write("abc")
# print((f.read))
# f.close()


# with open("demo.txt","r") as f:
#     data= f.read()
#     print(data)

#     with open ("demo.txt","w")as f:
#         f.write("new data")


# deleting a file
# import os
# os.remove("sample.txt")



# Create a new file "practice.txt" using python.Add the following data in it.

# Hi everyone 
# we are leaning file i/o
# using java
# i like programming in java

# WAF that replace all occurrences of "java" with "python" in above file.
# search if the word "leaning " exists in the file or not

# with open ("practice.txt","r")as f:
#     data = f.read()

# new_data = data.replace("java","python")
# print(new_data)

# with open("practice.txt","w") as f:
#     f.write(new_data)


# def check_for_word():
#     word = "xlearning"
#     with open("practice.txt","r") as f:
#         data = f.read()
#         if(data.find(word)!=-1):
#             print("found")
#         else:
#             print("not found")
# check_for_word()    
 

# Let's practice
# WAF to find in which line of the file does the word "learning" occur first print -1 if word not found

def check_for_line():
    word = "learning"
    data = True
    line_no = 1
    with open("practice.txt","r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
                return
            line_no +=1
    return -1   
check_for_line()

# from a file containing numbers seprated by comma,print the count of even number
with open("practice.txt","r")as f:
    data =f.read()
    print(data)
    
    num=""
    for i in range (len(data)):
        if(data[i]==","):
            print(num)
            num=""
        else:
            num+=data[i]

