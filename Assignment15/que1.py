#1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

Square = lambda No: No * No

def main():
    Data = [1, 2, 3, 4, 5]

    print("Original Data:", Data)

    MData = list(map(Square, Data))

    print("Square of Numbers:", MData)


if __name__ == "__main__":
    main()