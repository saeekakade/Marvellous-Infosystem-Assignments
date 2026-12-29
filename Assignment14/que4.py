#Write a lambda function which accepts two numbers and returns minimum number.
def main():
    Min = lambda No1 , No2 : No1 if No1 < No2 else No2
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))
    print(Min(No1,No2))

if __name__ == "__main__":
    main()