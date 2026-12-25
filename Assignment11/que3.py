#.Write a program which accepts one number and prints count of digits in that number.
def SumDigit(No):
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    print(Sum)


def main():
    No = int(input("Enter the number: "))
    SumDigit(No)


if __name__ == "__main__":
    main()