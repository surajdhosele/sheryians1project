#Q1
# a = int(input("Enter the value of a ->"))
# b = int(input("Enter the value of b ->"))
# c = int(input("Enter the value of c ->")) 

# if a == b and b == c :
#     print("All are the same number ")
# elif a==b or b ==c  or a==c :
#     print("Any two number are equal")
# else: 
#     print("None of them are equal ")

#Q2
# gender =  input("Enter your gender ( M or F) - >")
# if gender == 'M'or gender == 'm':
#     print("Good Morning Sir")
# elif gender == 'F' or gender == 'f' :
#     print("Good Morning Mam")
# else :
#     print("Please enter valid gender  ")

#Q3 
year = int(input("Enter the any year "))
if (year %  100 != 0 and year % 4 ==0 ) or (year % 400 == 0 ) :
    print("Given year is a leap year ")

else :
    print("Given year is a normal year ")