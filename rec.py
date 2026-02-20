# Define the Rectangle class
class Rectangle:
    
    # Initialize the rectangle with width and height
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    # Calculate and return the area
    def getArea(self):
        return self.width * self.height
    
    # Calculate and return the perimeter
    def getPerimeter(self):
        return 2 * (self.width + self.height)
    
    # Update the width of the rectangle
    def setWidth(self, width):
        self.width = width


# Task 2: Create three Rectangle objects and print their areas ---
r1 = Rectangle(4, 5)
r2 = Rectangle(7, 3)
r3 = Rectangle(10, 2)

print("Area of r1:", r1.getArea())   
print("Area of r2:", r2.getArea())   
print("Area of r3:", r3.getArea())   


# Task 3: Test setWidth method 
r1.setWidth(10)                       
print("New area of r1:", r1.getArea()) 

# Task 4: What happens if you forget self. before a data field?
class BadRectangle:
    def __init__(self, width, height):
        width = width    
        height = height  

b = BadRectangle(4, 5)
print("Forgetting self. means the value is NOT stored in the object!")