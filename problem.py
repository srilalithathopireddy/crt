class Flower:
    def __init__(self, name: str, petals: int, price: float):
        # Constructor method to initialize instance variables
        self.name = name
        self.petals = petals
        self.price = price

    # Setter methods
    def set_name(self, name: str):
        self.name = name

    def set_petals(self, petals: int):
        self.petals = petals

    def set_price(self, price: float):
        self.price = price

    # Getter methods
    def get_name(self):
         return self.name

    def get_petals(self) -> int:
        return self.petals

    def get_price(self) -> float:
        return self.price

# Example usage:
if __name__ == "__main__":
    # Create a Flower instance
    my_flower = Flower(name="Rose", petals=32, price=10.99)

    # Retrieve and print values
    print(f"Flower Name: {my_flower.get_name()}")
    print(f"Number of Petals: {my_flower.get_petals()}")
    print(f"Price: ${my_flower.get_price():.2f}")

    # Update values
    my_flower.set_name("Tulip")
    my_flower.set_petals(24)
    my_flower.set_price(8.49)

    # Retrieve and print updated values
    print(f"Updated Flower Name: {my_flower.get_name()}")
    print(f"Updated Number of Petals: {my_flower.get_petals()}")
    print(f"Updated Price: ${my_flower.get_price():.2f}")
