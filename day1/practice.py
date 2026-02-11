#Simple calculator using  functions  & exception handling
def add(a,b):
        return a+b
def sub(a,b):
        return a-b
def mul(a,b):
        return a*b
def div(a,b):         
        try:
            return a/b
        except ZeroDivisionError:
            #return "Error: Division by zero is not allowed."
            print("Error: Division by zero is not allowed.")
print(add(10,5))
print(sub(17,8))
print(mul(4,6))
print(div(10,0))
#print(div(10,2))