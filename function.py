'''FUNCTION '''
# the problem is we cannot use this code for multiple variables 
# it can be used for (a)

# def hello():
#     print("hello how are you doing? ")


# hello()


# def palindrome(n):
#     temp =  n 
#     rev_sum = 0 
#     while n > 0:
#         rev_sum  =  rev_sum  * 10 + n%10 
#         n //= 10

#     print(rev_sum)
#     if rev_sum == temp:
#         print("Number is palindrome ")  
#     else :
#         print("Number is not palindrome ")
   

# palindrome(121)
# palindrome(235)
# palindrome(781)
# palindrome(565)

# parameter  and arguments 
# def addition(a,b,c):
#     print(f"3 numbers sun is {a+b+c}")
    

# addition(12,12,12)

# types of arguments/parameters 

# 1) positional arguments 
# 2) default/ keyword arguments  

# def info(name,age,number,email):
#     print(f"your name is {name}")
#     print(f"your age is { age}")
#     print(f"your number is {number}")
#     print(f"your email  is {email }")


# info("suraj",21,14578963,"abcd@1234")

# after default parameters you cannot write normal parameters 


# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")

# hello1()

'''  Recursion '''

# def hello():
#     print("What is your name ")
#     print("how are you ")

# hello()



# # print numbers from 1 - 100  
# def num(n):
#     if n == 501 :
#         return None 
#     print(n)
#     # if n == 1000:
#     #     return 0 
#     num(n+1)

# num(1)

# # Backtracking 
# def num(n):
#     if n == 501 :
#         return None 
   
#     # if n == 1000:
#     #     return 0 
#     num(n+1)
#     print(n)

# num(1)


