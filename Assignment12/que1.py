#1. Write a program which accepts one character and checks whether it is vowel or consonant.
def ChkVowel(Char):
    if Char in "AEIOUaeiou":
        print(Char,"Is vowel.")
    else:
        print(Char,"Is not vowel.")

def  main():
    Char = input("Enter the word:")
    ChkVowel(Char)

if __name__ == "__main__":
    main()