#Write a program which accepts one number and prints sum of first N natural numbers.
def Natural(No):
    Ans = 0

    for i in range(1, No + 1):
        Ans = Ans + i

    print(Ans)

Natural(5)