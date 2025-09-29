class Rectangle:
    # Constructor to initialize length and width
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Method to calculate area
    def area(self):
        return self.length * self.width


# --- Taking input from the user ---
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

# Creating object of Rectangle class
rect = Rectangle(length, width)

# Display the area
print("The area of the rectangle is:", rect.area())
