#5. Write a program which accepts one number and checks whether it is palindrome or not.
def ChkPalindrome(No):
     Temp = No
     Ans = 0
     
     while No > 0:
        Digit = No % 10
        Ans = Ans * 10 + Digit
        No = No // 10
        
        if Temp == Ans:
             print("Palindrome")
        else:
            print("Not Palindrome")


def main():
    No = int(input("Enter the number: "))
    ChkPalindrome(No)


if __name__ == "__main__":
    main()