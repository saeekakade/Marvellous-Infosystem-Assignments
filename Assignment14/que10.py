#Write a lambda function which accepts three numbers and returns largest number.
def main():
    Largest = lambda A, B, C : A if A > B and A > C else (B if B > C else C)

    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))
    C = int(input("Enter third number : "))

    print(Largest(A, B, C))


if __name__ == "__main__":
    main()