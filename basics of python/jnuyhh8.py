sen=input("enter any sentence")
up=0
low=0
dig=0
sp=0
vow=0
for i in sen :
    if i in 'aeiouAEIOU' :
        vow+=1
    if i.isupper( ):
        up+=1
    if i.islower( ):
        low+=1
    if i.isdigit( ):
        dig+=1
    if i.isspace( ):
        sp+=1
print ("no  of uppercase character is",up)
print("no of lower case is",low)
print("no of digit case is",dig)
print("no of space case is",sp)
print()
