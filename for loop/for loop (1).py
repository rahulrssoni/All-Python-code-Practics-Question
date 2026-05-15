# list = [1,2,3,4,5,6,7]
# c = 2
# for a in list:
#     if (a ==c):
#         print(2,"found")
#         break
#     print(a)

# list = [1,4,9,16,25,36,49,64,81,100]
# for num in list:
#     print(num)
    
# tup = (1,4,9,16,25,36,49,64,81,36,100)
# x = 36
# val = 0
# for num in tup:
#     if num == x:
#         print(num,"number is found",val)
#         continue
#     val+=1

# num = int(input("enter your number"))

# for i in  range (1,11):
#     print(f"{num} x {i} = {num*i}")
    

# for i in range():
#     pass

# practices question

# num = int (input("enter your number"))
# p = 0
# if num ==1 or num ==0:
#     p =2
# for i in range(2,num):
#     if num%i==0:
#         p = 1
# if p==1:
#     print("number is not prime")
# else:
#     print("number is prime")
    
# x = 0
# while not 1<=x<=100:
#     x = int(input("enter your number between 1 to 100 "))
# print("valid no.",x)    

# i = 1
# while(i<=5):
#     j=1
#     while j<=i:
#         print("*",end=" ")
#         j+=1
#     print()
#     i+=1

# n =0
# for i in range(1,11):
#     n +=i
# print(n)

# my = [1,2,3,4,5,6,7,8,90]
# for list in my:
    # print(list)

# l = [1,2,3,4,5]
# pro = 1
# for i in l:
#     pro*=i
# print(i)

# for i in range(3,11,2):
#     print(i)

# for i in range(10,,-1):
#     print(i)
    
# fooc  = "hello"
# for i in fooc:
#     print(i)
    
# list = [3,9,1,6]
# largest = list[0]
# for num in list:
#     if num >largest and largest == num:
#         print(None)
# print(largest)
        
# list = [1,4,9,16,25,36,49,64,81,98] 

# for val in list:
#     print(val) 
    
# list = (1,4,9,16,98,25,36,49,64,81,98)         

# x= 98
# idx = 0
# for val in list:
#     if val==x:
#         print(val,"found value in index ",idx)
#     idx+=1


# for i in range(1,100,2):
#     print(i)

# for i in range(100,0,-1):
#     print(i)
    
# val = int(input("enter your number => "))

# for num in range(1,11):
#     print(num*val)
    
# for i in range(10):
    # pass
    
# n = 5

# sum = 0
# for i in range(1,n+1):
#     sum+=i
# print(sum)

n = 5
fact = 1
# i = 1
# while i <=n:
#     fact*=i
#     i+=1

for num in range(1,n+1):
    fact*=num
print(fact)
