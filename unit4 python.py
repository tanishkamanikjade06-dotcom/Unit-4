from abc import ABC, abstractmethod

# ABSTRACT BASE CLASS
class Animal(ABC):

    def __init__(self, name, health):
        self.name = name
        self.__health_level = health

    @property
    def health(self):
        return self.__health_level

    @health.setter
    def health(self, value):
        if 0 <= value <= 100:
            self.__health_level = value
        else:
            print("Invalid health! Health must be between 0 and 100.")

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def eat(self):
        pass


# INHERITANCE - LION
class Lion(Animal):

    def __init__(self, name, health, mane_size):
        super().__init__(name, health)
        self.mane_size = mane_size

    def make_sound(self):
        print(f"{self.name} roars: ROAR!")

    def eat(self):
        print(f"{self.name} is eating meat.")


# INHERITANCE - ELEPHANT
class Elephant(Animal):

    def __init__(self, name, health, tusk_length):
        super().__init__(name, health)
        self.tusk_length = tusk_length

    def make_sound(self):
        print(f"{self.name} trumpets: TRUMPET!")

    def eat(self):
        print(f"{self.name} is eating vegetation.")


# INHERITANCE - GIRAFFE
class Giraffe(Animal):

    def __init__(self, name, health, neck_length):
        super().__init__(name, health)
        self.neck_length = neck_length

    def make_sound(self):
        print(f"{self.name} makes a soft humming sound.")

    def eat(self):
        print(f"{self.name} is eating leaves from trees.")


# POLYMORPHISM
def daily_routine(animals_list):

    print("\n========== DAILY ANIMAL ROUTINE ==========")

    for animal in animals_list:
        print(f"\nAnimal: {animal.name}")
        animal.make_sound()
        animal.eat()


# MAIN PROGRAM
if __name__ == "__main__":

    print("WELCOME TO THE WILDLIFE RESERVE")
    print("--------------------------------")

    lion = Lion("Simba", 85, "Large")
    elephant = Elephant("Dumbo", 90, 2.5)
    giraffe = Giraffe("Gerry", 75, 6)

    # Demonstrating encapsulation
    print("\n--- HEALTH MONITORING ---")

    print(f"{lion.name}'s health: {lion.health}")

    lion.health = 95
    print(f"Updated health: {lion.health}")

    # Validation
    lion.health = 150

    # Demonstrating private variable
    print("\n--- ENCAPSULATION TEST ---")

    try:
        print(lion.__health_level)
    except AttributeError:
        print("Private health cannot be accessed directly!")

    # Polymorphism
    animals = [lion, elephant, giraffe]

    daily_routine(animals)

    print("\nWildlife Reserve routine completed!")