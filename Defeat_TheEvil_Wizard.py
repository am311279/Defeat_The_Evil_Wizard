import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.block_next_attack = False  # For defense logic

    def attack(self, opponent):
        if opponent.block_next_attack:
            print(f"{opponent.name} blocks the attack from {self.name}!")
            opponent.block_next_attack = False
            return
        # opponent.health -= self.attack_power
        damage = random.randrange(5, self.attack_power, 5)
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    def special_attack(self, opponent):
        print(f"{self.name} uses a generic special ability (override this in subclasses)")

    def defense(self, opponent):
        self.block_next_attack = True
        print(f"{self.name} prepares to block the next attack from {opponent.name}")

    def heal(self):
        if self.health < self.max_health:
            heal_amount = random.randint(5, min(20, self.max_health - self.health))
            self.health += heal_amount
            print(f"{self.name} heals for {heal_amount} points! Current health: {self.health}/{self.max_health}")
        else:
            print(f"{self.name} is already at full health!")


# Warrior class inherited from the Character class
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    #method that overrides parent's method
    def special_attack(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} performs Power Strike on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    #method that overrides parent's method
    def defense(self, opponent):
        self.block_next_attack = True
        print(f"{self.name} evades the next attack from {opponent.name}")


# Mage class inherited from the Character class
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
    
    #method that overrides parent's method
    def special_attack(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} casts Fireball at {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    #method that overrides parent's method
    def defense(self, opponent):
        self.block_next_attack = True
        print(f"{self.name} creates a magical barrier to block {opponent.name}'s next attack")


# Archer class inherited from the Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=30)
    
    #method that overrides parent's method
    def special_attack(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} fires a Quick Shot at {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    #method that overrides parent's method
    def defense(self, opponent):
        self.block_next_attack = True
        print(f"{self.name} quickly dodges the next attack from {opponent.name}")


# Paladin class inherited from the Character class
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=20)

    #method that overrides parent's method
    def special_attack(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} performs Holy Strike on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    #method that overrides parent's method
    def defense(self, opponent):
        self.block_next_attack = True
        print(f"{self.name} raises a shield to block {opponent.name}'s next attack")


# EvilWizard class inherited from the Character class
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        regen_amount = 5
        self.health += regen_amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates {regen_amount} health. Current health: {self.health}/{self.max_health}")
        
    #method that overrides parent's method
    def special_attack(self, opponent):
        #If the opponent uses the special ability to defend the attack in the previous turn
        #damage inflicted is the attack power. If not then the damge is 2 times 
        #of the attack power
        if opponent.block_next_attack:
            damage = self.attack_power
        else:
            damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} summons minnions to attack on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")


# Character creation
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)


# Battle logic
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            # Randomly choose between special attack and defense
            if random.choice([True, False]):
                player.special_attack(wizard)
            else:
                player.defense(wizard)
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            continue
        else:
            print("Invalid choice. Try again.")
            continue

        if wizard.health > 0:
            print("\n--- Enemy Turn ---")
            wizard.regenerate()
            if random.choice([True, False]):
                wizard.attack(player)
            else:
                wizard.special_attack(player)

        if player.health <= 0:
            print(f"\n{player.name} has been defeated by the dark wizard!")
            break

    if wizard.health <= 0:
        print(f"\n{wizard.name} has been defeated by {player.name}!")


# Entry point
def main():
    print("=== Welcome to the RPG Battle Game ===")
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)


if __name__ == "__main__":
    main()
