def fun():
    a = int(input("Enter a value:"))
    b = int(input("Enter b value:"))
    c = input("Enter operator:")
    if(c=="+"):
        print(a+b)
    elif(c=="-"):
        print(a-b)
    elif(c=="*"):
        print(a*b)
    elif(c=="//"):
        print(a//b)
    elif(c=="**"):
        print(a**b)
    else:
        print(a/b)
fun()
