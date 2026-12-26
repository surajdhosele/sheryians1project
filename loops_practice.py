#Q1
# n =  int(input("Enter the number of days : "))
# present = 0
# absent = 0 
# for  i in range(1,n+1):
#     ad = input("Enter the attendence (P for present and A for absent) :")
#     if ad =="P" or ad == "p":
#         present += 1
#     elif ad == "A" or ad =="a":
#         absent += 1 
#     else :
#         print("Please enter attendence in valid form P and A")
# print(f"You are present {present} days and absent {absent} out of {n}")

#Q2
# n =  int(input("Enter the nunber of products you want to inspect :"))
# passes =  0 
# fails = 0 
# for i in range(1,n+1):
#     result = input("Enter the product result (1 for pass and 0 for fail) :")
#     if result =="1":
#         passes +=1
#     elif result == "0":
#         fails +=1
#     else :
#         print("Please enter result in valid form 1 ans 0 ")
# print(f"Products are  passes {passes} and fails {fails} out of {n}")

#Q3
# n =  int(input("Enter the days of savings you want of calculate :"))
# savings = 0
# count_days = 0 
# for i in range(1,n+1):
#     amount = int(input(f"Enter the {i} day  saving amount : "))
#     savings += amount
#     if amount > 500 :
#         count_days  +=1 

# print(f"Total savings of {n} days is {savings}  and you are saves {count_days} days more than 500rs")

#Q4
# n = int(input("Enter the number of  days  finding consumptions of electriciy :"))
# consumption = 0 
# count_days = 0 
# for i in range(1,n+1):
#     day_units = int(input(f"Enter the {i} day comsume electricity  units : "))
#     consumption += day_units 
#     if day_units > 10:
#         count_days += 1 

# print(f"Total consumption units of {n} days is {consumption} and you are consume {count_days} days more than 10 units . ")

#Q5 
# n =  int(input("Enter the number of days : "))
# present = 0
# absent = 0 
# for  i in range(1,n+1):
#     ad = input("Enter the attendence (P for present and A for absent) :")
#     if ad =="P" or ad == "p":
#         present += 1
#     elif ad == "A" or ad =="a":
#         absent += 1 
#     else :
#         print("Please enter attendence in valid form P and A")

# attendence_percentage = (present*100)//n        
# print(f"You are present {present} days and absent {absent} out of {n} ")
# print(f"Your attendence percentage is {attendence_percentage}%")


#Q1
# str = input("Enter the any string : ")
# count = 0
# for i in str :
#     if i in "aeiouAEIOU" :
#         count += 1 

# print(count)

#Q2
# text =  input("Enter the any string : ")
# target =  input("Enter the target character : ")
# count = 0 
# for i in text :
#     if i == target :
#         count += 1 

# print(count)


#Q3
# n =  int(input("Enter the numbe : "))
# sum = 0
# for i in range(1,n+1):
#     sum += 7*i
# print(f"The sum of the multiples of 7 is {sum}")

#Q4
# text =  input("Enter the  string : ")
# lower_count = 0 
# upper_count = 0 
# for i in text :
#     if 'a'<=i and i <= 'z' :
#         lower_count += 1
#     elif 'A'<= i and i <= 'Z':
#         upper_count +=1
# print(lower_count)
# print(upper_count)


#Q5 
# text = input("Enter the string : ")
# count = 0
# for i in text :
#     if i not in "aeiouAEIOU":
#         count +=1

# print(f"Number of consonent is the given string is {count}")



#Q6
# text =  input("Enter the string : ")
# count = 0
# for i in text :
#     if  "0" <= i and i <= "9":
#         count += 1 
# print(count)


#Q7
# n =  int(input("Enter the number "))
# sum =  0 
# for i in range(1,n+1):
#     if i % 2 == 0 and i % 4 != 0:
#         sum +=i
        
# print(sum)
