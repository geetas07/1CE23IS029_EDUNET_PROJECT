#for loop 
#traverse through a list

list=[10,20,30,"hii",50]
for l in list:
    print(l,end=" ")
 

#traverse through a string

string="hello"
for str in string:
    print(str)

#traverse through a Set
Set={10,20,30,40,50}
for s in Set:
    print(s)

#traverse through a Dictionary
Dict ={"name":"ramesh","age":25,"Nation":"India"}
for d in Dict:
    print(d,Dict[d])
#   O/P:NAME ramesh
#        AGE 25 
#        NATION India


#traverse through a Tuple
Tuple=(10,20,30,50)
for t in Tuple:
    print(t)