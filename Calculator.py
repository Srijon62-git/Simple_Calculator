print("-----SIMPLE CALCULATOR-----")
num1=float(input("Enter first Number:"))
num2=float(input("Enter second Number:"))
print("\n----Simple Operation-----")
print("1.Addition(+)")
print("2.Subtraction(-)")
print("3.Multiplication(*)")
print("4.Division(/)")
choice=input("Enter user choice:")
if choice=="1":
    print("Result:",num1+num2)
elif choice=="2":
    print("Result:",num1-num2)
elif choice=="3":
    print("Result:",num1*num2)
elif choice=="4":
    if num2!=0:
        print("Result:",num1/num2)
    else:
        print("Zero Division Error")
else:
    print("Invalid Choice")

print("THANK YOU!")
