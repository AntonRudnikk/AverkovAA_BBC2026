
def sl(x,y):
    return x+y
def vych(x,y):
    return x-y
def umn(x,y):
    return x*y
def delen(x,y):
    return x/y
a=int(input())
d=str(input())
b=int(input())
if d=='+':
    print(sl(a,b))
if d=='-':
    print(vych(a,b))
if d=='*':
    print(umn(a,b))
if d=='/':
    print(delen(a,b))
