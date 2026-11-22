def calc(x,y,p):
    if p=='+':
        return x+y
    if p=='-':
        return x-y
    if p=='*':
        return x*y
    if p=='/':
        return x/y


while True:
    a=int(input())
    d=str(input())
    b=int(input())
    print(calc(a,b,d))
    
