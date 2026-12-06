age=int(input("asaki "))
if age < 18:
    print("You are a minor!")
elif age <= 64:
    print("You are an adult!")
else:
    print("You are a senior!")



num1=int(input("ricxvi "))
num2=int(input("ricxvi "))
if num1 > num2:
    print("num1 metia")
elif num2 > num1:
    print("num2 metia")
else:
    print("Numbers are equal!")


temperature=int(input("temperatura"))
amindi=input("amindi (sunny, rainy, snowy) ")
if temperature>25 and amindi=="sunny":
    print("perfect weather for a walk")
elif amindi=="rainy" or amindi=="snowy":
    print("bad weather for a walk")
else:
    print("normal weather")


username=input("saxeli")
password=input("paroli")
age=int(input("asaki"))
if username=="admin" and password=="adm1n_123" and age>=18:
    print("full access granted")
elif username=="admin" and password=="adm1n_123" and age<18:
    print("limited access")
else:
    print("access denied!")