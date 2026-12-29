#9. Write a lambda function using reduce () which accepts a list of numbers and returns the product of all elements.

from functools import reduce

Multiplication = lambda A, B: A * B

def main():
    Data = [1, 2, 3, 4, 5]

    print("Original Data:", Data)

    RData = reduce(Multiplication, Data)

    print("Product of Elements:", RData)


if __name__ == "__main__":
    main()