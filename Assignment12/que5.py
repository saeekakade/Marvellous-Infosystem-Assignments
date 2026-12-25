#5. Write a program which accepts one number and prints that many numbers in reverse order.
def DisplayReverse(No):
    for i in range(No, 0, -1):
        print(i, end=" ")


def main():
    No = int(input("Enter the number: "))
    DisplayReverse(No)


if __name__ == "__main__":
    main()