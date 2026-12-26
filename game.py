# import random 
# n =  random.randint(1,100)

# attempt  = 0 
# while attempt <=3  :
#     number = int(input("Enter the number "))
#     if n == number :
#         print("your number is correct ")
#         break 
#     elif n < number  :
#         print("Please enter smaller number ")
       
#     elif n > number :
#         print("Please enter greater number")
        

#     attempt +=1 
    



# import random 
# n =  random.randint(1,100)

# attempts  = 0 
# guess = None 
# print("Guess the number between 1 to 100")


# while guess != n :
#     guess = int(input("Enter your guessed number :"))


#     attempts +=1 


#     if guess < n :
#         print("Too low ")
#     elif guess > n :
#         print("Too high ")

# print("Correct ! you gussed ")
# print(f"attempts = { attempts}")

# import random

# score   = 0 
# guess = input("Enter your head or tail (h/t)")


# while guess ==  random.choice(['h','t']):
#     score += 1
#     print("Correct ", score )
#     guess  = input("Head or tails ? (h/t)")

# print("Wrong ! game over", "final score ", score)


# Q1 find the largest digit on given number 

# n =  int(input("Enter the number :"))
# digit = 0 
# while n > 0 :
#     rem =  n % 10 
#     if  rem > digit :
#         digit =  rem 
    
#     n = n // 10 
# print(f"Lagest digit is { digit  }")

#  Q2 Replace Spaces with Hyphen 
text =  input("Enter the string : ")
result = ''

for char  in text:
    if char  == " ":
        result =  result + "-"

    else :
        result = result + char

print(result )