''' OPERATORS '''
a = 10
b = 2
# arithematic operator 
#(+ , -,*,/,//,%,**)
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)






# take input of 3 numbers - principle , rate , time 
# calculate there simple intrest 
 

p =  int(input("Enter the value of principle  :"))
r = float(input("Enter the value of rate  :"))
t = int(input("Enter the value of time  :"))

si =  (p*r*t)/100
ci =  (p*(1+(r/100))**t) - p


print(f"your simple intrest is {si}")

print(f"your simple intrest is {ci}")