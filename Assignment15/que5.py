#5. Write a lambda function using reduce () which accepts a list of numbers and returns the maximun element.

from functools import reduce

Maximum = lambda A, B: A if A > B else B

def main():
    Data = [10, 25, 5, 40, 15]

    print("Original Data:", Data)

    RData = reduce(Maximum, Data)

    print("Maximum Element:", RData)


if __name__ == "__main__":
    main()