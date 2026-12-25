#Write a program which accepts length and width of rectangle and prints area.
def AreaRectangle(L, W):
    Area = L * W
    print("Area of Rectangle:", Area)


def main():
    L = float(input("Enter length: "))
    W = float(input("Enter width: "))
    AreaRectangle(L, W)


if __name__ == "__main__":
    main()