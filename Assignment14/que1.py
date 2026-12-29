#Write a lambda function which accepts one number and returns square of that number.
def main():
    Square = lambda No : (No * No)
    No = int(input("Enter the number : "))
    print(Square(No))

if __name__ == "__main__":
    main()