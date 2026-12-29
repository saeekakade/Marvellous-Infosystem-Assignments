#Write a lambda function which accepts one number and returns cube of that number.
def main():
    Cube = lambda No : (No * No * No)
    No = int(input("Enter the number : "))
    print(Cube(No))

if __name__ == "__main__":
    main()