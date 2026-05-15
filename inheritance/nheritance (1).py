# class school:
#     School_dress = "cream"
#     @staticmethod
#     def hello():
#         print("hello kids welcome toour school!")
    
#     @staticmethod
#     def classes():
#         print("which standard do you have!")
        
# class student(school):
    
#     def __init__(self,name1,name2):
#         self.name1 = name1
#         self.name2  =name2
    
#     def tata(self):
#         print(self.name1)
            

# s1 = student("rahul soni","kapil")
# print(s1.hello())        
# print(s1.classes())
# print(s1.tata())
# print(s1.School_dress)


# class Car:
#     @staticmethod
#     def start():
#         print("car start!")
#     @staticmethod
#     def stop():
#         print("car stop")

# class toyata(Car):
    
#     def __init__(self,cartype):
#         self.cartype = cartype

# # class Model(toyata):
# #     def __init__(self, carmodel):    
# #         self.carmodel = carmodel

# class Model(toyata):
    
#     def __init__(self, cartype, carmodel):
#         super().__init__(cartype)   # Call parent constructor
#         self.carmodel = carmodel        
# # car2 = toyata("mustang")
# car1 = Model("BS6","mustang")
# print(car1.start())
# print("Car type",car1.cartype)
# print(car1.carmodel)
# print(car1.stop())



# class Car:
#     @staticmethod
#     def start():
#         print("car start!")
#     @staticmethod
#     def stop():
#         print("car stop")

# class toyata():
    
#     def __init__(self,cartype):
#         self.cartype = cartype

# class Model(Car,toyata):
#     def __init__(self, carmodel):    
#         self.carmodel = carmodel
# car1  = toyata("mustang")
# car1 = Model("BS6")         

# print(car1.start())
# print(car1.carmodel)
# print(car1.cartype)
# print(car1.stop())


# class a:
#     vara = "Hello"
    
# class b:
#     varb  = "guys"
    
# class c:
#     varc = "channel"
    
# class d(a,b,c):
#     vard = "to my welcome"
    
# data = d()
# print(data.vara)
# print(data.varb)
# print(data.varc)
# print(data.vard)


