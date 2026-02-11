#NORMAL/DEFAULT Exception Handling

a="Welcome"
print(a[3])
try:
    print(a[6])
    #print(a[10])
except:
    print("Indexing error occurred")
else:
    print("No error occurred")
finally:
    print("execution succesfully")
print(a[-2])


#SPECIFIC EXCEPTION HANDLING

B="Hello"
print(B[2])
try:
    print(B[7])
except IndexError:
    print("Index error occurred")
else:
    print("No error occurred")
finally:
    print("execution succesfully")

#MULTIPLE EXCEPTION HANDLING
A=5
C="HELLO"
print(C[-2])
try:
    print(a[10])
except (NameError, IndexError):
    print("Name error or Index error occurred")
else:
    print("No error occurred")
finally:
    print("execution succesfully")

    