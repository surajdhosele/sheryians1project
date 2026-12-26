''' CLASS 10
LOOPS STATEMENTS  '''
# for loop


# for i in range(1,10):
#     print("Name")


# for i in range(20,71):
#     print(i)

# for i in range(-20,21):
#     print(i)

# for i in range(80,-51,-1):
#     print(i)

# a = int(input("Enter the number  :"))
# for i in range(a,a*10+1,a):
#     print(i)

'''PRACTICE QUETIONS '''
#Q1

# n = int(input("Enter the any number :"))
# for i in range(1,n+1,1):
#     print(i)
#Q2

# n = int(input("Enter the any number :"))
# for i in range(n,0,-1):
#     print(i)

# Q3 
# n = int(input("Enter the any number :"))
# for i in range(1 , n+1 , 1 ):
#     if i %  2 == 0 :
#             print(i)


#Q4 
# n = int(input("Enter the any number :"))
# for i in range(1 , n+1 , 1 ):
#     if i %  2 == 1 :
#             print(i)
    

#Q5
# n = int(input("Enter the any number :"))
# for i in range(1 , 11, 1 ):
#     print(n*i )


'''CLASS 11th '''
#Q1
# n = int(input("Enter the number :- "))
# for i in range(n):
#     print("Hello")


# Q2
# n = int(input("Enter the number :- "))
# for i in range(1 , n+1 ):
#     print(i)

# Q3
# n = int(input("Enter the number :- "))
# for i in range(n,0,-1 ):
#     print(i)

#Q4
# n = int(input("Enter the number :- "))
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")

#Q5
# n = int(input("Enter the number :- "))

# sum =  0 
# for i in range(1,n+1):
#     sum += i 
# print(f"sum of 1 to {n} is {sum}")


#Q6
# n = int(input("Enter the number :- "))
# fact  =  1 
# for i in range(1,n+1):
#     fact  *= i 
#     print(f"factorial  of {n} to 1 is {fact}")

''''PRACTICE H.W. QUESTIONS '''
#Q1
# n = int(input("Enter the value of n :"))
# count =  0 
# for i in range(1,n+1):
#     if i % 3 == 0 :
#         count +=1
# print(count )


#Q2
# n = int(input("Enter the value of n :"))
# for i in range(1,n+1):
#     print(i*i)

#Q3
# n = int(input("Enter the value of n :"))
# ans = 0
# for i in range(1,n+1):
#     if i % 2 == 0 :
#         ans =  ans + i
# print(ans)


#Q4
# n = int(input("Enter the value of n :"))
# cube_sum = 0  
# for i in range(1,n+1 ):
#     cube_sum +=i**3
# print(cube_sum)


#Q5
# n = int(input("Enter the value of n :"))
# fact = 1 
# for i in range(1,n+1):
#     fact *= i 
# print(fact)





'''CLASS WORK '''


#Q1
# n = int(input("Enter the value of n :"))
# even  = 0
# odd = 0
# for i in range(1,n+1):
#     if i % 2 == 0 :
#         even  =  even  + i
#     elif i % 2 ==1 :
#         odd  = odd  + i
# print("sum of even is ",even)
# print("sum of odd is :",odd)

#Q2
# n = int(input("Enter any number :"))
# for i in range(1,n+1):
#     if (i % 3 == 0) or (i % 5 ==0 ):
#         print(i)

#Q3
# n =  int(input("Enter the number :"))
# for i in range(1 , n+1):
#     if n % i == 0:
#         print(i)

'''H.W. QUESTIONS '''
#Q1
# n = int(input("Enter the value of n :"))
# count =  0 
# for i in range(1,n+1):
#     if i % 3 ==  0:
#         count +=1
# print(count)

#Q2
# n =  int(input("Enter how many number you want to  give :"))
# largest = float('-inf')
# for i  in range(n):
#     num =  int(input("Enter the number :"))

#     if num > largest :
#         largest =  num
# print(largest)

#Q3

# n = int(input("Enter how many number you want to give :"))
# total = 0 
# for i in range(n):
#     num =  int(input("Enter the number :"))

#     total += num 
# average =  total  / n 
# print(average)

#Q4
# n = int(input("Enter the number : "))
# sum =  0
# for i in range(1,n//2+1):
#     if n % i ==  0:
#         sum += i 
# if sum == n :
#     print("This is the perfect number ")
# else :
#     print("This is not a perfect number : ")

#Q5
# n =  int(input("Enter how many number you want to  give :"))
# smallest =  float('inf')
# for i in range(n):
#     num =  int(input("Enter the number :"))

#     if num < smallest :
#         smallest = num 
# print(smallest)
        




''' CLASS WORK '''
#Q1
# n = int(input("Enter the number : "))
# sum =  0
# for i in range(1,n//2+1):
#     if n % i ==  0:
#         sum += i 
# print(sum)

#Q2
# n = int(input("Enter the number : "))
# sum =  0
# for i in range(1,n//2+1):
#     if n % i ==  0:
#         sum += i 
# if sum == n :
#     print("This is the perfect number ")
# else :
#     print("This is not a perfect number : ")


# break ,  continue , else 
count = 0 

# approach 1 
# n = int(input("Enter the number :"))
# for i  in range(1,n+1):
#     if n % i == 0:
#         count += 1
        
# if count == 2 :
#     print("Prime number ")
# else:
#     print("Composite number  ")


'''H.W. WORK '''







'''class work '''
#Q1
# n = int(input("Enter the number : "))
# for i in range(2,n//2+1):
#     print("your number is composite  ")
#     break

# else :
#     print("your number is prime ")


#Q2
''' HCF of two numbers '''
# a =  int(input("Enter the first number :-"))
# b =  int(input("Enter the second  number :-"))

# if a > b :
#     for i in range(b,0,-1):
#         if a % i == 0 and b % i == 0 :
#             print(f"HCF is {i}")
#             break 
# else :
#     for i in range(a,0,-1):
#         if a % i == 0 and b % i == 0 :
#             print(f"HCF is {i}")
#             break 


'''LCM of two numbers '''

# a =  int(input("Enter the first number :-"))
# b =  int(input("Enter the second  number :-"))

# if a > b :
#     for i in range(1 ,a+1):
#         if a * i % b == 0  :
#             print(f"LCM is {a*i}")
#             break 
# else :
#     for i in range(1,b+1):
#         if b * i % a == 0 :
#             print(f"LCM is {b*i}")
#             break 


'''CLASS  WORK '''
# a = int(input("Enter the  first number :"))
# b =  int(input("Enter the second number "))

# hcf = 1 
# for i in range(1, a+1):
#     if a % i == 0 and  b% i  == 0 :
#         hcf = i 

# print(hcf) 

#Q1
# n =  int(input("Enter the number :"))
# for i in range(1,n+1):
#     if i * i == n:
#         print(f"{n} is a perfect square of {i*i} ")
#         break 
# else: 
#     print(f" { n } not a perfect square number ")


#Q2
# n =  input("Enter the number ")
# sum = 0 
# for i in str(n):
#     sum = sum + int(i)
# print(sum )



#Q3
# n =  int(input("Enter the number "))

# power = len(str(n))
# sum = 0 
# for i in str(n):
#     sum = sum + int(i) ** power


# if  sum == n :
#     print("it is an armstrong number ")
# else :
#     print("it is not an armstrong number")

#Q4
# num =  int(input("Enter the number "))
# rev =  str(num)[::-1]

# if int(rev) == num:
#     print("Palindrome")
# else :
#     print("Not  palindrome ")

#Q5
# n = int(input("Enter the number :"))
# sum = 0 
# for i in range(1,n):
#     if i % 2 == 0 and i % 4 != 0:
#         sum += i

# print(sum)





