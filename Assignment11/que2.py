#.Write a program which accepts one number and prints count of digits in that number.
def CountDigit(No):
    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1

    print(Count)


def main():
    No = int(input("Enter the number: "))
    CountDigit(No)


if __name__ == "__main__":
    main()