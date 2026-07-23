import math
# Task 5

# Point class
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __eq__(self, other):
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y
    
    def __str__(self):
        return f"Point({self.x}, {self.y})"
    
    def distance_to(self, other):
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

# Vector class
class Vector(Point):
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __add__(self, other):
        if not isinstance(other, Vector):
            raise TypeError("Can only add Vector to Vector")
        return Vector(self.x + other.x, self.y + other.y)

# Demonstrate the classes
if __name__ == "__main__":
    print("=" * 40)
    print("Testing Point class")
    print("=" * 40)
    
    p1 = Point(0, 0)
    p2 = Point(3, 4)
    p3 = Point(3, 4)
    
    print(f"p1: {p1}")
    print(f"p2: {p2}")
    print(f"p1 == p2: {p1 == p2}")
    print(f"p2 == p3: {p2 == p3}")
    print(f"Distance from p1 to p2: {p1.distance_to(p2)}")
    
    print("\n" + "=" * 40)
    print("Testing Vector class")
    print("=" * 40)
    
    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    v3 = v1 + v2
    
    print(f"v1: {v1}")
    print(f"v2: {v2}")
    print(f"v1 + v2 = {v3}")
    print(f"v1 is a Vector: {isinstance(v1, Vector)}")
    print(f"v1 is a Point: {isinstance(v1, Point)}")