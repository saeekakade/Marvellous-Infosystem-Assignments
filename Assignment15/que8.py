#8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

CheckDivisible = lambda No: (No % 3 == 0 and No % 5 == 0)

def main():
    Data = [10, 15, 20, 30, 45, 50, 60]

    print("Original Data:", Data)

    FData = list(filter(CheckDivisible, Data))

    print("Numbers Divisible by 3 and 5:", FData)


if __name__ == "__main__":
    main()