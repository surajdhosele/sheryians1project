# year = int(input("Enter any year "))
# if year % 4 ==0:
#     print("Leap year")
# elif year %100 == 0:
#     print("Not a leap year ")
# elif year % 400 ==0 :
#     print("leap year")

# if (year % 4 == 0 and year % 100 != 0 ) or (year % 400 == 0 ):
#     print("Leap year ")
# else :
#     print("Not a leap year ")



# hour =  int(input("Enter any hour (0 - 23) : 5"))
# if hour  < 0 or hour > 23 :
#     print("Invalid Hours  ")
# elif hour >=5 and hour <=11 :
#     print("Good morning")
# elif hour >=12 and  hour <=16 :
#     print("Good Afternoon ")
# elif hour >=17 and  hour <=20 :
#     print("Good Evening")
# else :
#     print("Good Night")




# print("Login System -> ")
# username = input("Enter your username : ")
# password =  input ("Enter yout password :")
# if username == 'admin':
#     if password == '1234' :
#         print("Login successfully ")
#     else :
#         print("Wrong password ")
# else :
#     ("Invalid username ")









unit =  int(input("Enter the value of your meter unit :"))

if unit > 0 and unit <= 100:
    total_price =  unit * 5
    print("Total rate     :",total_price,"Rs")
elif unit >= 101 and  unit <= 200 :
    total_price =  unit * 7 
    print("Total rate     :",total_price,"Rs")

elif unit >  200 and unit < 2000:
    total_price =  unit * 10  
    print("Total rate     :",total_price,"Rs")


else : 
    total_price =  unit * 10
    if total_price > 2000 : 
        discount_value  =  total_price // 10
        final_value =   total_price - discount_value
        print("Total rate     :",total_price,"Rs") 
        print("discouted rate :",final_value,"Rs")
    else :
            print("Total rate     :",total_price,"Rs")