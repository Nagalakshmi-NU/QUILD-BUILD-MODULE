import random
import time

class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 50
        self.happiness = 50
        self.alive = True

    def feed(self):
        if self.alive:
            old_hunger, old_happiness = self.hunger, self.happiness
            self.hunger = max(0, self.hunger - 15)
            self.happiness = min(100, self.happiness + 3)
            print(f"You fed {self.name} (Hunger {old_hunger}->{self.hunger}, Happiness {old_happiness}->{self.happiness})")

    def play(self):
        if self.alive:
            old_happiness, old_hunger = self.happiness, self.hunger
            self.happiness = min(100, self.happiness + 12)
            self.hunger = min(100, self.hunger + 6)
            print(f"You played with {self.name} (Happiness {old_happiness}->{self.happiness}, Hunger {old_hunger}->{self.hunger})")
            self.pass_time()

    def give_toy(self):
        if self.alive:
            old_happiness = self.happiness
            self.happiness = min(100, self.happiness + 8)
            print(f"You gave {self.name} a toy (Happiness {old_happiness}->{self.happiness})")

    def give_medicine(self):
        if self.alive:
            old_hunger, old_happiness = self.hunger, self.happiness
            self.hunger = max(0, self.hunger - 5)
            self.happiness = max(0, self.happiness - 5)
            print(f" You gave {self.name} medicine (Hunger {old_hunger}->{self.hunger}, Happiness {old_happiness}->{self.happiness})")
            self.pass_time()

    def pass_time(self):
        if self.alive:
            old_hunger, old_happiness = self.hunger, self.happiness
            self.hunger = min(100, self.hunger + 4)
            self.happiness = max(0, self.happiness - 3)
            print(f"\nTime passes for {self.name}... Hunger {old_hunger}->{self.hunger}, Happiness {old_happiness}->{self.happiness}")

            # Random event
            if random.random() < 0.3:
                event = random.choice(["snack", "toy", "bad_day"])
                if event == "snack":
                    print(f"\nRandom Event: {self.name} finds a snack!")
                    self.hunger = max(0, self.hunger - 10)
                    self.happiness = min(100, self.happiness + 2)
                elif event == "toy":
                    print(f"\nRandom Event: {self.name} finds a toy!")
                    self.happiness = min(100, self.happiness + 5)
                elif event == "bad_day":
                    print(f"\nRandom Event: {self.name} feels unwell today...")
                    self.happiness = max(0, self.happiness - 8)

            if self.hunger >= 100:
                self.alive = False
                print(f"{self.name} has starved...")
            elif self.happiness <= 0:
                self.alive = False
                print(f"{self.name} has become too sad...")

    def status(self):
        if self.alive:
            mood = "Happy" if self.happiness > 70 else "Okay" if self.happiness > 40 else "Sad"
            print(f"\nPet Status\n   Name: {self.name}\n   Hunger: {self.hunger}  (0=Full, 100=Starving)\n   Happiness: {self.happiness}  (0=Sad, 100=Overjoyed)\n   Mood: {mood}")
        else:
            print(f"{self.name} is no longer alive")


def main():
    print("Welcome to the Virtual Pet Simulator!")
    num_pets = int(input("How many pets do you want? (1-3): "))
    pets = []

    for i in range(num_pets):
        name = input(f"Enter name for Pet #{i+1}: ")
        pets.append(Pet(name))

    current_pet = pets[0]
    print(f"\nSay hello to your pets!  Currently playing with {current_pet.name}.\n")

    while True:
        print("\n================ MENU ================")
        print("1) Feed the pet")
        print("2) Play with the pet")
        print("3) Give a toy")
        print("4) Give medicine")
        print("5) Check pet status")
        print("6) Switch pet")
        print("7) Quit")
        choice = input("Choose an option (1-7): ")

        if choice == "1":
            current_pet.feed()
        elif choice == "2":
            current_pet.play()
        elif choice == "3":
            current_pet.give_toy()
        elif choice == "4":
            current_pet.give_medicine()
        elif choice == "5":
            current_pet.status()
        elif choice == "6":
            print("\n🐾 Your Pets:")
            for idx, pet in enumerate(pets, start=1):
                state = "Alive" if pet.alive else "Dead"
                print(f"{idx}) {pet.name} ({state})")
            try:
                sel = int(input("Select pet number: "))
                if 1 <= sel <= len(pets) and pets[sel-1].alive:
                    current_pet = pets[sel-1]
                else:
                    print(" Invalid choice or pet is dead.")
            except ValueError:
                print("Invalid input.")
        elif choice == "7":
            print("\nGoodbye! Thanks for playing \n")
            break
        else:
            print("Invalid choice. Try again.")

        time.sleep(1)  # small delay for better simulation


if __name__ == "__main__":
    main()