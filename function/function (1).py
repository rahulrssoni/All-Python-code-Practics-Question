# # # def cal_sum(a,b):
# # #     return(a+b)
# # # sum = cal_sum(123,222)
# # # print(sum)

# # def avg (a,b,c):
# #     sum = a+b+c
# #     avg = sum / 3
# #     print(avg)

# # avg(1,2,3)


# list = ["list","fun","square"]
# # def num(list):
# #     print(len(list))

# # num(list)

# def print_list(list):
#     for item in list:
#         print(item,end=" ")

# print_list(list)
# print()



# def fact_num(num):
#     fact =1
#     for i in range(1,num+1):
#         fact*=i
#     print(fact)
# fact_num(4)

# def calc_usd(num):
#     inr_val = num* 91

#     print(num,"usd=",inr_val)
    
# calc_usd(3)

# num = int(input("Enter your number => "))

# def odd_or_even(num1):
#     if num1%2==0:
#         print("even")
#     elif num1%2!=0:
#         print("odd")

# odd_or_even(num)

# def val (name,age):
#     print(name,age)
# val("rahul",34)
# def arg (*fargs):
#     for fuct in args:
#         print(fuct)

# arg(10,20,30)
# def calculation(a,b):
#     add = a+b
#     sub = a-b
#     div = a/b
#     mul = a*b
#     return add,sub,div,mul

# cal = calculation(30,10)
# print(cal)


# def show_employee(name , salary= 9000):
#     print("name: ",name," salary:", salary)

# show_employee("kapil",8500)
# show_employee("rahul")

# def outer_func(a,b):
#     square = a**2
    
#     def inner_func(a,b):
#         return a+b
#     add = inner_func(a,b)
#     return add +5ff

# result = outer_func(5,10)
# print(result)

# def additon (num):
#     if num:
#         return num + additon(num-1) 
#     else:
#         return 0

# res = additon(20)
# print(res)

# def fun (name ,age):
#     print(name ,age)
# fun("rahul",23)    
# funct = fun
# funct("rahul",23)

# def add(a,b):
#     print(a+b)
#     return(a+b)
# add(2,3)

# def print_():
#     print("hello")
    

# print_()
# print_()
# print_()
# print_()
# print_()

# def avg(a,b,c):
#     sum = a+b+c
#     avg = sum/3
#     return(avg)

# cal_avg = avg(1,2,3)
# print(cal_avg)

# def calc_pro(a,b=2):
#     return a*b

# mul = calc_pro(2)
# print(mul)

# para = ["my","name","is","rahul","soni"]
# def list (para):
#     print(len(para))

# list(para)

# item = ["hello","world",1,2,3,4]
# def element( list):
#     for num in list:
#         print(num,end=" ")

# element(item)
# print()


# n = int(input("Enter your factorial number => "))
# def cal_fact (n):
#     fact = 1
#     for i in range(1,n+1):
#         fact*=i
#         print(fact)

# cal_fact(n)        
# money_in_usd = int(input("Enter your usd amount to convert into indian rupee => "))
# def conveter(usd):
#     inr = usd*91
#     print(usd,"USD =",inr,"INR")
    
# conveter(money_in_usd)

# num = int(input("Enter your number => "))

# def func (num):
#     if num%2==0:
#         print("your number is even")
#     elif num%2!=0:
#         print("your number is odd")
    
# func(num)
# function = func(num)
# print(function)