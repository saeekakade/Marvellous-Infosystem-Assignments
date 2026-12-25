#Write a program which accepts one number and prints binary equivalent.
def Binary(No):
    Ans = ""

    while No > 0:
        Rem = No % 2
        Ans = str(Rem) + Ans
        No = No // 2

    print(Ans)


def main():
    No = int(input("Enter the number: "))
    Binary(No)


if __name__ == "__main__":
    main()