# class Geek: 
# 	def __init__(self, age = 2222): 
# 		self._age = age 
	
# 	# getter method 
# 	def get_age(self): 
# 		return self._age 
	
# 	# setter method 
# 	def set_age(self, x): 
# 		self._age = x 

# raj = Geek() 

# # setting the age using setter 
# raj.set_age(21)  

# # retrieving age using getter 
# print(raj.get_age()) 

# print(raj._age)




class student:
    def __init__(self,real, img):
        self.real = real
        self.img  = img
        
    def give_num(self):
        print (self.real,"i +", self.img, "j")
    
    def __add__( self,num2):
        newreal = self.real + num2.real
        newimg =  self.img + num2.img
        return student(newreal,newimg)
    
num1 = student(1,2)
num1.give_num()

num2 = student(4,6)
num2.give_num()
num3 = num1+ num2
print("__________")
num3.give_num()
