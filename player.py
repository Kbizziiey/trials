class Player:
    def __init__(self, name, house, strength, weakness):
        self.name = name
        self.house = house
        self.strength = strength
        self.weakness = weakness

    def selected(self):
        print("\n✨ Player Created ✨")
        print("Name:", self.name)
        print("House:", self.house)
        print("Strength:", self.strength)
        print("Weakness:", self.weakness)


def choose_player():
    name = input("Choose your player: ").strip()

    with open("characters.txt") as file:
        for line in file:
            if name.lower() in line.lower():
                players = line.strip().split(",")
                return Player(players[0], players[1], players[2], players[3])

    print("⚠ Player not found! Please try again.")
    return None
