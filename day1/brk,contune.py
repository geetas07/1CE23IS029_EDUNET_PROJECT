##break
fruits = ["apple","banana","mango","grapes","orange"]
for f in fruits:
    if f=="grapes":
        break
    print(f,end=" ")
#O/P: apple
#     banana
#     mango


##continue
fruits = ["apple","banana","mango","grapes"]
for f in fruits:
    if f=="mango":
        continue
    print(f,end=" ")
#O/P: apple
#     banana
#     grapes