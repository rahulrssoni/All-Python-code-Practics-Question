# class Student:
#     # this is mormal classes 
#     # name = "rahul soni"
#     # roll_no = 505
#     # this is parameter constructor
#     collage_name = "vaish_collage_of_engg."
#     def __init__(self,full_name,roll_no,marks):
#         self.name = full_name 
#         self.roll_no = roll_no
#         self.marks = marks
    
#     # this is parameter constructor using self pass
# s1 = Student("karan",505,79)

# print(s1.name,s1.roll_no,s1.marks)
# print(Student.collage_name)

# s2 = Student("rahul soni",508,88)
# print(s2.name,s2.roll_no,s2.marks)
# print(Student.collage_name)
#     #  this is normal objects
# print(s1.name)
# print(s1.roll_no)

# class Car_Model:
#     car_brand = "AODI"
#     car_model = "X700"
#     car_panit = "aqua"
    
# car1 = Car_Model()
# print(car1.car_brand)
# print(car1.car_model)
# print(car1.car_panit)

# class Student:
#     collage_name = "vaish_collage_of_engg."
#     def __init__(self,full_name,roll_no,marks):
#         self.name = full_name 
#         self.roll_no = roll_no
#         self.marks = marks

#     def welcome(self):
#         print("welcome student form appna college")
    
#     def rollno(self):
#         return self.roll_no
    
#     def get_marks (self):
#         return self.marks
        
# s1 = Student("rahul", 505, 90)

# print(s1.collage_name)
# s1.welcome()
# print(f"name =  {s1.name}")
# print(f"roll no. = {s1.rollno()}")
# print(f"marks = {s1.get_marks()}")




# class student:
    
    # def __init__(self,name,marks):
    #     self.name = name
    #     self.marks = marks
        
#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#             print("Hi" ,self.name ,"your avg score is ",sum/3)
        
# s1 = student("rahul soni",[98,99,89])
# s1.get_avg()

# s1.name = "kapil"
# s1.get_avg()



# class Student:
    
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
    
#     @staticmethod
#     def welcome():
#         print("welcome student")
        
#     def get_avg (self):
#         sum  = 0
#         for val in self.marks:
#             sum+=val
#         print("hi",self.name,"your num avg is ",sum/3) 

# s1 = Student("Rahul soni", [89,78,56])
# s1.welcome()
# s1.get_avg()       
# s1.name = "kapil verma"
# s1.welcome()
# s1.get_avg()




# class Account:
    
#     def __init__(self,bal,acc):
#         self.balance = bal
#         self.account_no = acc
        
#     def debit(self,amount):
#         self.balance -= amount
#         print("Rs.",amount,"was debit" )
#         print("total balance is", self.get_balance() )
        
#     def credit(self,amount):
#         self.balance+=amount
#         print("Rs. ",amount,"was credit")
#         print("total balance is", self.get_balance() )

#     def get_balance(self):
#         return self.balance
        
# acc1 = Account(10000,12345)
# print("Avalable balamce is ",acc1.balance)
# print("Account no. ",acc1.account_no)
# acc1.debit(int(input("Enter your debit amount = ")))
# acc1.credit(int(input("Enter your credit amount = ")))

# class Student:
    
#     def __init__(self,name,acc_password):
#         self.name = name
#         self.__acc_pwd = acc_password
        
#     def __get_password(self):
#         print(self.__acc_pwd)

# s1 = Student("rahul soni",123456)

# print(s1.name)
# # del s1.name
# # print(s1.__acc_pwd)
# print(s1.__get_password())
# # print(s1.name)


# class car:
#     name  = "anomyonus"
    
#     @staticmethod
#     def hello():
#         print("heelo my frind")
# p1 = car()
# print(p1.name)
# print(p1.hello())

# class Student:
#     def  __init__(self,name,marks,rollno):
#         self.namme = name
#         self.marks = marks
#         self.rollno = rollno
        
#     def say_hello(self):
#         print("hello {}!".format(self.namme))

# s1 = Student("rahul",34,505)
# s1.say_hello()


