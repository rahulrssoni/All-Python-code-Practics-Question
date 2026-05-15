# a = {
#     'key' : 'value',
#     'subjects': ["maths","science","english"],
#     'topics': ("dict","list"),
#     "age": 67
# }
# a = {}
# a["age"]= 54
# a["key"]= "valuse"
# a["float"] = ["True","False"]
# print(a)
# print(a["age"])



# dict = {
#     "name":"rahulsoni",
#     "Subjects": {
#         "maths":55,
#         "science": 67,
#         "english":78,
#    },
#     "rollno":58
# }
# dict_2 ={ "hello" : "rohit", "age":' 45'}
# dict.update(dict_2)
# print(dict)
# print(dict.get("name"))
# pari = list(dict.items())
# print(pari[0])
# print(len(list(dict.items())))
# print(len(dict))
# print(len(list(dict.keys())))
# print(tuple(dict))
# print((dict))
# print(dict.values())
# dict["Subjects"]["maths"] = 34
# print(dict)
# print(dict["Subjects"]["science"])



# dict.
# print(dict)

# practics question 

# dict = {}


# mark1 = (int(input("enter your marks of subject => ")))
# mark2 = (int(input("enter your marks of subject => ")))

# dict.update({"phy":mark1})
# dict.update({"english":mark2})
# print(dict)
# dict = { "key":"value", 10:"ten", 20:'twenty'}
# dict2 = {10:20,30:40}

# dict.update(dict2)
# print(dict)

# dict = { "name":"rahul", "age":35,'salary':34000,'city':'rohtak'}

# print(dict.get("play","circtet"))
# # print(dict)

# dict = {
#     "name":"rahul","age":23, "roll no.": 7100233}
# a = ("r1","r2","r3")
# y= 1
# # dict.copy()
# c = dict.fromkeys(a,y)
# print(c)

dict = { "name":"rahul","age":23, "roll no.": 7100233}
a= dict.items()
print(a)
dict.update({"play":"circket"})
print(dict)