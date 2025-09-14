def setornot(number,n):
    if number & (1 << (n-1)):
        print("\nSET")
    else:
        print("\nNOT SET")

number = int(input("Enter Number : "))
n = int(input("Enter Bit Number : "))
setornot(number,n)


