import math

def degrees_to_radians(degrees):
    """Convert degrees to radians."""
    return degrees * (math.pi / 180)


def radians_to_degrees(radians):
    """Convert radians to degrees."""
    return radians * (180 / math.pi)


def main():
    print("Welcome to the Degree/Radian Converter!")
    print("1: Convert Degrees to Radians")
    print("2: Convert Radians to Degrees")
    choice = input("Enter your choice (1 or 2): ")
    
    if choice == '1':
        degrees = float(input("Enter degrees: "))
        radians = degrees_to_radians(degrees)
        print(f"{degrees} degrees is {radians:.4f} radians.")
    elif choice == '2':
        radians = float(input("Enter radians: "))
        degrees = radians_to_degrees(radians)
        print(f"{radians} radians is {degrees:.4f} degrees.")
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()
