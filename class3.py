" TYPE CASTING OR TYPE CONVERSION "
# 1int()
# 2 str()
# 3 float() 
# 4 bool()
a = "7"
a = int(a)
print(type(a))


a = 12.45
b = 0 
c = 0.0 
d =  "hello"
e =  ""
f =  None 
print(bool(a))
print(bool(b))
print(bool(c))
print(bool(d))
print(bool(e))
print(bool(f)) 

"INPUT AND OUPUT FUNTION"
age   = 24 
name = "Rahul "
# 1st way of using variables inside a statement
print("hello", name,"your age is ",age)
# 2st way of using variables inside a statement
print(f"hello {name} your age is {age}")


age = input("what is your age ? :- ")

print(f"how are you your age is {age}")