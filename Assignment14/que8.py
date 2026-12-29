#Write a lambda function which accepts two numbers and returns addition.
def main():
    Addition = lambda No1, No2 : (No1 + No2)
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))
    print(Addition(No1,No2))

if __name__ == "__main__":
    main()