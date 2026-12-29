#5. Write a lambda function which accepts one number and returns True if number is even otherwise False.
def main():
    Even = lambda No: (No % 2 == 0)

    No = int(input("Enter the number : "))
    print(Even(No))


if __name__ == "__main__":
    main()