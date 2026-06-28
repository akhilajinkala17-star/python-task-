#1.
num=int(input("enter number:"))
if num>0:
    print("given number is positive")
elif num<0:
    print("given number is negative")
else:
    print("given number is zero")

#2.
num=int(input("enter a number:"))
if num%2==0:
    print("given number is even")
else:
    print("given number is odd")

#3.
age=int(input("enter your age:"))
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")

#4.
a=int(input("enter first number:"))
b=float(input("enter second number:"))
if a>b:
    print("a is grater number")
else:
    print("b is grater number")

#5.
num=int(input("enter a number:"))
if num%5==0:
    print("given number is divisiable by 5")
else:
    print("given number is not divisiable by 5")

#6.
num=int(input("enter a number"))
if num%3==0:
    print("it is multiple of 3")
else:
    print("it is not multiple of 3")

#7.
letter= input("enter a letter:")
if letter=="aeiou":
    print("given letter  is vowel")
else:
    print("given letter is consonent")

#8.
num=int(input("enter a number:"))
if num>100:
    print("greater than 100")
else:
    print("less than 100")

#9.
year=int(input("enter year:"))
if year%4==0 or year==400:
    print("given year is leap year")
else:
    print("this is not a leap year")

#10.
temp=float(input("enter temperature value:"))
if temp<30:
    print("temperature is cool")
elif temp>30 and temp<40:
    print("temperature is hot")
else:
    print("temperature is too hot")

#11.
marks=int(input("enter your marks:"))
if marks>=90:
    print("A grade")
elif marks<89 and marks>75:
    print("B grade")
elif marks<74 and marks>50:
    print("C grade")
else:
    print("Fail")

#12.
num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
print("\n choose an option:")
print("1. addition (+)")
print("2. subtraction (-)")
print("3. multiplaction (*)")
print("4. division (/)")
choice=input("Enter your choice(1/2/3/4):")
if choice=='1':
    result=num1+num2
    print("result:", result)
elif choice=='2':
    result=num1-num2
    print("result:", result)
elif choice=='3':
    result=num1*num2
    print("result:", result)
elif choice=='4':
    result=num1/num2
    print("result:", result)
else:
    print("Invalid option")

#13.  
num=int(input("enter first number:"))
if num%3==0 and num%5==0:
    print("fizzbuzz")
elif num%3==0:
    print("fizz")
elif num%5==0:
    print("buzz")
else:
    print(num)

#14.
char=input("enter your character:")
if char.isupper():
    print("given character is uppercase")
elif char.islower():
    print("given character is lowercase")
elif char.digit():
    print("given character is digit")
else:
    print("given character is invalid")

#15.
salary=int(input("enter your salary"))
if salary<250000:
    print("no tax")
elif salary>250000 and salary<500000:
    print("5% tax")
elif salary>500000 and salary<1000000:
    print("20% tax")
elif salary>1000000:
    print("30% tax")
else:
    print("above 30% tax")

#16.
a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
if a>b:
    print("a is larger")
if b>c:
    print("b is larger")
else:
    print("c is larger")

#17.
username="akki"
password=1517
a=input("enter username:")
b=input("enter password")
if a==username and b==password:
    print("login successful")
else:
    print("login failure") 

#18.
num=int(input("enter a number:"))
if num>0:
    if num%2==0:
        print("given number is even")
    else:
        print("given number is odd")
else:
    print("not positive")

#19.
balance=int(input("enter balance amount:"))
withdraw=int(input("enter withdraw amount:"))
if balance>=withdraw:
    if balance<=10000:
        print("allow transaction")
    else:
        print("withdraw limit exceeds")
else:
    print("deny transaction")

#20.
marks=int(input("enter your marks:"))
if marks>=37:
    if marks>=75:
      print("Distinction")
    elif marks>=60:
       print("first class")
    else:
       print("pass") 
else:
   print("pass")

#21.
num=int(input("enter a number:"))
if num>=100 and num<=999:
    print("three digit nmber") 
else:
    print("not a three digit number")  

#22.
a=10
b=10
c=10
d=a+b+c
if d%3==0:
    print("forms a valid triangle")
else:
    print("invalid triangle")

#23.
a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
if (a>b and a<c) or (a<b and a>c):
    print("second largest is a")
elif (b>a and b<c) or (b>c and b<a):
    print("second largest is b")
else:
    print("second largest is c")

#24.
char=input("enter a character:")
if ("char>A and char<Z") or ("char>a and char<z"):
    print("this is alphabet")
else:
    print("this is not an alphabet")

#25.
bill=int(input("enter your current units:"))
if bill<=100:
    print("free")
elif bill>100 and bill<200:
    print("5 rupees per unit")
else:
    print("10 rupees per unit")

#26.
age=int(input("enter your age:"))
if age<12:
    print("child")
elif age>60:
    print("senior")
else:
    print("adult")

#27.
username="akki"
password="1517"
print("login system")
a=input("enter username:")
b=input("enter password:")
if a==username:
    if b==password:
        print("login successful")
    else:
        print("incorrect password")
        b=input("enter password:")
        if b==password:
            print("login successful")
        else:
            print("incorrect password")
            b=input("enter password:")
            if b==password:
                print("login successful")
            else:
                print("maximum limit is completed try after some time")
else:
    print("invalid username")

#28.
a=input("enter a name:")
res=a[::-1]
if res==a:
    print("palindrama")
else:
    print("not palindroma")

#29.
amount=1000
if amount>=5000:
    print("20% discount")
elif amount<2000:
    print("10% discount")
else:
    print("no discount provided")              

#30.       
a=input("enter a signal:")
if a=="red":
    print("stop")
elif a=="yellow":
    print("ready")
else:
    print("go")

   

