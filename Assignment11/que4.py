#Write a program which accepts one number and prints reverse of that number.
def Reverse(No):
    Ans = 0

    while No > 0:
        Digit = No % 10
        Ans = Ans * 10 + Digit
        No = No // 10

    print(Ans)


def main():
    No = int(input("Enter the number: "))
    Reverse(No)


if __name__ == "__main__":
    main()