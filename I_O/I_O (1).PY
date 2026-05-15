import os
# data = open("demo.txt","r")
# # data_2 = data.write("hello,my name is kapil soni,nice to meet you")
# data_2 = data.readline()
# # data_2 = data.read()
# print(data_2)
# data.close()

# f = open("demo.txt","a")

# data = f.write("\nhello\n i am learn java  in appnacollege ")
# print(data)
# f.close

# f = open("sample.txt","r+")

# f.write("my name is rahul soni")
# print(f.read())
# f.write("abc")
# f.close()

# f = open("demo1.txt","x")

# f.writelines("hello,my name is rahul soni")

# f.close()

# with open("demo.txt","r") as f:
#     data = f.read()
#     print(data)
    
# with open("demo.txt","w") as txt:
#     dta2 = txt.write("my name is rahul soni")
# #     print(dta2)
# os.remove("practics.txt")
# with open("practics.txt","x") as f:
#     data = f.writelines("Hi everyone\nwe are learing fil I/O\nusing python.\nI like programing in python.")
#     print(data)
    
# with open ("p.txt","w") as data:
#     f = data.write("para graph")
#     print(f)

# with open ("sam.txt","r") as f:
#     data  = f.read()
    
# new_data = data.replace("Hi","hello")
# print(new_data)

# with open ("sam.txt","w") as f:
#     f.write(new_data)
# word = "learning"
# with open("sam.txt","r")as f:
#     data=f.read()
#     if(data.find(word) != -1):
#         print("found")
#     else:
#         print("not found")

# f = open ("demo.txt","r")
# data = f.read(5)
# print(data)
# f.close

# data = open("demo.txt","w")
# data.writelines("hello\nmy name is rahul soni")
# data.close

# f = open("sample.txt","r+")
# # f.write("abc")
# # f.close()
# f.write("abc")
# f.close()


# f = open("demo.txt","r")

# # data = f.read(5)
# data = f.readline()
# print(data)

# data_2 = f.readline()
# print(data_2)
# data3 = f.readline()
# print(data3)
# f.close()

# f = open("demo.txt","a")
# f.write("\ni am learing python")
# f.close()

# f = open("demo.txt","a+")
# # f.write("abcd")
# print(f.read())
# f.writelines("hello my gang")
# f.close()

# with open("demo.txt","r") as f:
#     data = f.read()
#     print(data)

# with open("demo.txt","w") as ds:
#     ds.write("police man is comming")

# os.remove("practics.txt")

# with open("practics.txt","w+") as f:
#     f.write("HI everyone\n")
#     f.write("we are learning FileI/O\n")
#     f.write("using java\n")
#     f.write("i like programming in java\n")
#     data = f.read()
#     print(data)


# with open("practics.txt","r") as f:
#     data = f.read()

# new = data.replace("java","pyttthon ")
# print(new)

# with open("practics.txt","w") as f:
#     f.write(new)


# def find_word():
#     word = "learning"
#     with open("practics.txt","r") as f:
#         data= f.read()
#         if (word in data):
#             print("data found")
#         else:
#             print("data not found")   
    
# find_word()

# def check_for_line():
#     word = "learning"
#     data = True
#     line_no = 1
#     with open("practics.txt","r") as f:
#         while data:
#             data = f.readline()
#             if (word in data):
#                 print(line_no)
#                 return
#             line_no+=1
#     # return-1

# check_for_line()

count = 0
with open ("practics.txt","r") as f:
    data = f.read()
    nums = data.split(",")
    for val in nums:
        if (int(val)%2==0):
            count+=1

print(count)