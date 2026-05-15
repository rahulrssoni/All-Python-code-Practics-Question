class person:
    name = "rahul"
    
    @classmethod
    def change_name(cls,name):
        cls.name = name
    
    # def change_name(self,name):
    #     person.name = name
    ########### its has three method ################
    # def change_name(self,name):
    #     self.__class__.name = name
        
p1 = person()
# print(p1.name)
p1.change_name("kapil")
print(p1.name)
print(p1.name)
