def is_equal(x,y):
    if ((x ^ y)!=0):
        print("Numbers are not equal")

    else:
        print("Numbers are equal")

x=int(input("Enter the first number: "))
y=int(input("Enter the second number: "))

is_equal(x,y)