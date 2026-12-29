#7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

CheckLength = lambda Name: len(Name) > 5

def main():
    Data = ["Python", "Java", "Programming", "C", "Machine"]

    print("Original Data:", Data)

    FData = list(filter(CheckLength, Data))

    print("Strings with Length Greater than 5:", FData)


if __name__ == "__main__":
    main()