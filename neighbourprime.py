n = int(input("Enter the number:"))
before = 0
for i in range(n-1,1,-1):
    fc = 0
    for j in range(1,i+1):
        if i%j == 0:
            fc += 1
    if fc==2:
        before = i
        break
print(f"Before Prime:{before}")
after = 0
for i in range(n+1,n*2):
    fc = 0
    for j in range(1,i+1):
        if i%j==0:
            fc +=1
    if fc==2:
        after = i
        break
print(f"After Prime:{after}")
if n-before < after-n:
    print(f"After Prime:{after}")
elif n-before > after-n:
    print(f"Before Prime:{before}")
else:
    print(f"Before Prime:{before}")
    print(f"After Prime:{after}")


