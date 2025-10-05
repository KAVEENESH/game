import random
a=random.randint(10,20)
while True:
 b=int(input("any number"))
 if a==b:
    print("yes it was ", a)
 elif b>20:
    print("it is not permitable try numer from range 10-20")
 elif b<10:
    print("it is not permitable try numer from range 10-20")
 else :
    print("no it was wrong try again")