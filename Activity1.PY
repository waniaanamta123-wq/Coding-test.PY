def add(a,b):
    return(a+b)
def subtract(a,b):
    return(a-b)
def divide(a,b):
    return(a/b)
def multiply(a,b):
    return(a*b)
try:
    a=float(input("Enter a number: "))
    b=float(input("Enter another number: "))
    ask=input("Which command would you like to use? (*,/,+,-): ")
    if ask=="*":
        print(multiply(a,b))
    elif ask=="/":
        print(divide(a,b))
    elif ask=="-":
        print(subtract(a,b))
    elif ask=="+":
        print(add(a,b))
except ValueError as e:
    print("Error:",e)
except ZeroDivisionError as f:
    print("Error:",f)
    