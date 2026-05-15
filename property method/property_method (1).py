class student:
    def __init__(self,phy,chem,math,bio):
        self.phy = phy
        self.chem = chem
        self.math = math
        self.bio = bio
         
    
#     def calculated_percentage(self):
#         self.percentage = str((self.phy+self.chem+self.math+self.bio)/4 )+"%"
    @property
    def percentage(self):
        return(str((self.phy+self.chem+self.math+self.bio)/4 )+"%")
s1 = student(22,44,56,77)
print(s1.percentage) 
s1.phy = 78
print(s1.percentage)
s1.chem = 67 
print(s1.percentage) 