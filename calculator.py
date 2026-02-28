def add(p,q):
    return(p + q)
def subtract(p,q):
    return(p - q)
def multiplication(p,q):
    return(p * q)
def division(p,q):
    return(p / q)
print("Select the operation:")
print("A.Addition")
print("B.Subtraction")
print("C.Multiplication")
print("D.Division")
choice = input("Please Enter your choice:")
num1 = int(input("Enter your first number:"))
num2 = int(input("Enter your second number:"))
if choice == 'A' or choice == 'a':
    print (num1, " + ", num2, " = ", add(num1, num2))
elif choice == 'B' or choice == 'b':
    print(num1, "-", num2, "=", subtract(num1, num2))
elif choice == 'C' or choice == 'c':
    print(num1, "*", num2, "=", multiplication(num1, num2))
elif choice == 'D' or choice == 'd':
    print(num1, "/", num2, "=", division(num1, num2))
else:
    print("Sorry wrong input")