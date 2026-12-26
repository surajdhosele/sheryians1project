# sum of first digit and last digit of number 
#Q1
# n = int(input("Enter the number : "))
# first_digit = n 
# last_digit = n% 10 
# while first_digit > 10 :
#     first_digit = first_digit //10 

# sum =  first_digit  + last_digit
# print(sum)

#Q2
# sum of number with its reverse number 

# n =  int(input("Enter the number : "))
# rev = 0 
# copy = n 
# while copy > 0 :
#     digit =  copy % 10 
#     rev =  rev * 10 + digit 
#     copy //= 10 

# print(n+rev)


# Armstrong number 
#Q3
# n =  int(input("Enter the number : "))
# s = len(str(n))
# rev = 0 
# copy = n
# while copy  > 0 :
#     digit = copy % 10 
#     rev =  rev  + digit**s
   
#     copy //= 10 
# if n == rev :
#     print("Armstrong number ")
# else : 
#     print("Not Armstrong number ")


#Q4
# n =  int(input("Enter the number : "))
# ans = "Yes"
# while n >= 10 :
#     l = n % 10 
#     b  =(n//10)%10

#     if b >= l :
#         ans  = "No" 
#     n = n //10

# print(ans)


# n =  1 
# sum = 0 
# while n > 0 :
#     n = int(input("Enter the number :"))
#     sum =  sum + n 
# print(f"The sum of all given numbers is {sum} " )
      
   
    
 