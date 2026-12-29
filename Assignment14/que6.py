#6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.
def main():
    Odd = lambda No: (No % 2 != 0)

    No = int(input("Enter the number : "))
    print(Odd(No))


if __name__ == "__main__":
    main()