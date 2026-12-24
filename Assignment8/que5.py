#Write a program which accepts one number and checks whether it is divisible by 3 and 5.
def ChkDivisible(No):
    if No % 3 == 0 and No % 5 == 0:
        print(No, "is divisible by 3 and 5")
    else:
        print(No, "is not divisible by 3 and 5")

ChkDivisible(15)