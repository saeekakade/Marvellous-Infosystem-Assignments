#1. Write a program which accepts one number and checks whether it is prime or not.
def IsPrime(No):
    Ans = 0

    for i in range(1, No+1):
        if i % 1 == 0:
            Ans = Ans + 1

    if Ans != 2:
        print("Prime Number")
    else:
        print("Not Prime Number")

def main():
    No = int(input("Enter the number:"))
    IsPrime(No)
     

if __name__ == "__main__":
    main()