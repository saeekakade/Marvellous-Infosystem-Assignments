#Write a lambda function which accepts one number and returns True if divisible by 5.
def main():
    Divisible = lambda No: (No % 5 == 0)

    No = int(input("Enter the number : "))
    print(Divisible(No))


if __name__ == "__main__":
    main()