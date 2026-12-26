'''  Four in-built Data Structures '''

#1 List 
#2 Tuple 
#3 Set 
#4 Dictionary 


# LIST

# l = [] 
# print(type(l))

# l = [ 12 , 13,14, 15, 67,88,]
# print(l)


# superpower of list 
#1 Heterogenous nature - store anykind of value 
# a = [10,20,30,40]
#2 Ordered  - always give value in sequence 
# b = [1,2,3,4,5]
# Mutable - elments are changable in the list 
# c = [5,10,15,20,3]
# c[4]= 30

# duplicates - store same value repetively 

# List Traversing 
# method 1
# a =  [10,20,30,40,50]
# for i in a :
#     print(i)


# method 2
# a =  [10,20,30,40,50]
# for i in range(0,len(a)):
#     print(a[i])


# print((dir(list))) # all funtions of list 

'''PRACTICE QUESTION FOR LIST '''
#Q1
# list =  [10,89,126,136]
# rev = []

# for i in range(len(list)-1,-1,-1):
#     rev.append(list[i])
    
# if list == rev :
#     print("Palindromic list")

# else :
#     print("Not a palindrome ")


#Q2
# a  = [ 10,20,30,30,20,10]
# v =  len(a) -1
# for i in range(0,len(a)//2):
#     if a[i] == a[v-i]:
#         continue

#     else :
#         print("Not a palindrome")
#         break 
# else :
#     print("not a palindrome ")



#Q1
# n = [10,20,30,40]
# a = len(n)
# sum = 0 
# for  i in range(0,len(n)):
#     sum = sum + n[i]

# ave = sum /a 
# print(f"mean for all the list number is {ave}")

#Q2
# num =  [ 1,2,2,3,1,4]
# res = []
# for i in num:
#     if i not in res :
#         res.append(i)
# print(res)
