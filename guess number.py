import random
def fun():
    secretnumber = random.randint(1,100)
    while True:
        a = int(input("Enter a number btw (1-100):"))
        if a == secretnumber:
            print("correct guessing")
        elif a < secretnumber:
            print("low number")
        else:
            print("high number")
fun()