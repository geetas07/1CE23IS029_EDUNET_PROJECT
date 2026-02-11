#functions
def Birthday():
    print("Happy Birthday!")
Birthday()
#op: Happy Birthday!


#using parameters and arguments
def Birthday(name,phone):
    print("Happy Birthday to You!")
Birthday("Alice", "123-456-7890")
#op: Happy Birthday to You!         


#calculator function
def cal(num1,num2,num3):
    add=num1+num2+num3
    sub=num1-num2-num3
    mul=num1*num2*num3
    results={"Addition":add,"Subtraction":sub,"Multiplication":mul}
    return results
results=cal(10,5,2)
print("Result:",results)
            

 #CALCULATOR FUNCTION
 
def add(a,b):
        return a+b
def sub(a,b):
        return a-b
def mul(a,b):
        return a*b
def div(a,b):         
        return a/b
print(add(10,5))
print(sub(17,8))
print(mul(4,6))
print(div(10,0))
         