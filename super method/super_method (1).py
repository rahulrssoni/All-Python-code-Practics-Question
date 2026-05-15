
class Car:
    @staticmethod
    def start():
        print("car start!")
    @staticmethod
    def stop():
        print("car stop")

class toyata(Car):
    
    def __init__(self,cartype):
        self.cartype = cartype
        

class Model(toyata):
    def __init__(self, carmodel,cartype):    
        self.carmodel = carmodel
        super().__init__(cartype)
        super().start()# call the method directly
        super().stop()
s1 = Model("BS6","Mustang")

# print(s1.start())
# print(s1.cartype)
# print(s1.carmodel)
# print(s1.stop())

        