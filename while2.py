i=int(input('Enter odd number'))
x =((i+1)//2) - 1
v=1

while x>=1:
    print(x*" ", v*"*")
    x-=1
    v+=2


