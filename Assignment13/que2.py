#Write a program which accepts radius of circle and prints area of circle.
def AreaCircle(R):
    Area = 3.14 * R * R
    print("Area of Circle:", Area)


def main():
    R = float(input("Enter radius: "))
    AreaCircle(R)


if __name__ == "__main__":
    main()