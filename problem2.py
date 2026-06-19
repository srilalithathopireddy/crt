from abc import ABC, abstractmethod

class Polygon(ABC):
    @abstractmethod
    def area(self) -> float:
        """Calculate the area of the polygon."""
        pass

    @abstractmethod
    def perimeter(self) -> float:
        """Calculate the perimeter of the polygon."""
        pass

class Triangle(Polygon):
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        # Use Heron's formula for area calculation
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

    def perimeter(self) -> float:
        return self.a + self.b + self.c

class Quadrilateral(Polygon):
    def __init__(self, a: float, b: float, c: float, d: float):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def area(self) -> float:
        # Simplified case: assume it's a rectangle (length * width)
        return self.a * self.b

    def perimeter(self) -> float:
        return self.a + self.b + self.c + self.d

class Pentagon(Polygon):
    def __init__(self, side: float):
        self.side = side

    def area(self) -> float:
        # Area of a regular pentagon
        return (5 * self.side ** 2) / (4 * (5 + 2 * (5 ** 0.5)) ** 0.5)

    def perimeter(self) -> float:
        return 5 * self.side

def main():
    while True:
        print("Select the polygon type:")
        print("1. Triangle")
        print("2. Quadrilateral")
        print("3. Pentagon")
        print("4. Exit")

        choice = input("Enter your choice: ")
        
        if choice == '1':
            a = float(input("Enter side a: "))
            b = float(input("Enter side b: "))
            c = float(input("Enter side c: "))
            triangle = Triangle(a, b, c)
            print(f"Triangle area: {triangle.area():.2f}")
            print(f"Triangle perimeter: {triangle.perimeter():.2f}")

        elif choice == '2':
            a = float(input("Enter side a: "))
            b = float(input("Enter side b: "))
            c = float(input("Enter side c: "))
            d = float(input("Enter side d: "))
            quadrilateral = Quadrilateral(a, b, c, d)
            print(f"Quadrilateral area: {quadrilateral.area():.2f}")
            print(f"Quadrilateral perimeter: {quadrilateral.perimeter():.2f}")

        elif choice == '3':
            side = float(input("Enter side length: "))
            pentagon = Pentagon(side)
            print(f"Pentagon area: {pentagon.area():.2f}")
            print(f"Pentagon perimeter: {pentagon.perimeter():.2f}")

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
