#19/09
"""#Printing Even Numbers
x=int(input("enter number"))
for i in range (1,x):
    if x%2==0:
        if i==x-2:
            print(i,end=",")
        elif i%2==0:
            print(i,end=",")
    else:
        if i==x-1:
            print(i,end=".")
        elif i%2==0:
            print(i,end=",")
"""
"""
###
a=2
b=0
x=int(input("enter number"))
if x%2==0:
    b=x-2
else:
    b=x-1
for i in range (a,b,2):
    print(i,end=",")
print(b,end=" ")"""

for i in range(1,11):
    if i==10:
        print(i,end=".")
    elif i%2==0:
        print(i,end=",")

#22/09
# reversing
x=int(input())
flag =0
for i in range(1,x+1):
    if i%10==1:
        print(1)
    if i%5==0:
        print("fitbit")
        if flag:
            flag=0
        else:
            flag=1
    elif i%2==flag:
        print("fit")
    else:
        print("bit")
#
#print 1,2,4,7,11,16,22,29
x=int(input("Enter the limit"))
num=1
diff=1
while num<=x:
    print(num,end=" ")
    num+=diff
    diff+=1

#printing the values divisible by 6 ,9 and both 6 and 9
count_6=0
count_9=0
bothcount=0
for i in range (10,101):
    if i % 6 == 0 and i % 9 == 0:
        bothcount += 1
    if i % 6 == 0:
        count_6+=1
    if i % 9 == 0:
        count_9+=1

print("divisible  by 6  & 9",count_6)
print("divisible by 9  & 9",count_9)
print("divisible by 6  & 9",bothcount)

#23/09
x=int(input())
count=0
#a=int(input("enter a:"))
for i in range(1,x+1):
    if x%i==0:
        count+=1
if count==2:
    print("prime")
else:
    print("not prime")

### print the series till 'z'
x= int (input("enter number"))
for i in range(0,x+1,2):
    print(chr(97+i),end=" ")

### print the series till 'z'
ch=97
i=2
while ord('z')>=ch:
    print(chr(ch),end=" ")
    ch=ch+i
    i+=1

#24/09
##printing 1 to 20 prime numbers
"""
for x in range(3,19):
    c=0
    for y in range(1,x+1):
        if x%y==0:
            c+=1
    if c==2:
        print(x,end=" ")"""
"""
a=int(input("enter number"))
b=int(input("enter number"))
count=0
for i in range (a,b):
    for j in range(2,i):
        if(i%j==0):
            break
    else:
        print(i)"""

# printing alternative prime numbers

c=0
a=int(input("enter number"))
b=int(input("enter number"))
for i in range (a,b+1):
        for j in range(2,i):
            if i%j==0:
                break
        else:
            c+=1
                print(i,end=" ")
            c%2==0

"""
## printing  0 1 1 2 3 5 8 13  'n' numbers (fibonacci series)
x=int(input("enter number"))
a=0
b=1
print(a,end=" ")
print(b,end=" ")
for i in range (1,x):
    c= a+b
    a=b
    b=c
    print(c,end=" ")"""

#method-2
a=0
b=1
x=int(input("enter number"))
for i in range(1,x):
    if a>x:
        break
    print(a)
    c=a+b
    a=b
    b=c

#25/09
#printing alternate prime numbers using functions
a=int(input())
b=int(input())
def isprime(x):
    for i in range(2,x):#
        if x%i==0:
            return False
    else:
        return True
c=0
for i in range(a,b+1):
    if isprime (i)==True:
        c+=1
        if c%2==1:
            print(i)

##printing prime numbers of characters
def isprime(x):
    for i in range (2,x):
        if x%i==0:
            return False
    else:
        return True
for i in range(2,27):#i=2,3,4,5,6,8....27
    if isprime(i):
        print(i,end=" ")

##























