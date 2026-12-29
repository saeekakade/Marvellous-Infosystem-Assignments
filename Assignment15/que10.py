#Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

CheckEven = lambda No: (No % 2 == 0)

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8]

    print("Original Data:", Data)

    FData = list(filter(CheckEven, Data))

    print("Even Numbers:", FData)

    print("Total Even Numbers:", len(FData))


if __name__ == "__main__":
    main()