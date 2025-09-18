from room import Room
from player import choose_player
import json

class Game:
    def __init__(self):
        with open("game_data.json") as file:
            rooms = json.load(file)["rooms"]

        # start in Library
        self.current_room = Room([
            "Library",
            rooms["Library"]["description"],
            rooms["Library"]["exits"],
            rooms["Library"]["items"]
        ])
        self.inventory = []

    def play(self):
        print("\nWelcome to Hogwarts Trials!")
        player = None
        while not player:
            player = choose_player()
        player.selected()

        print("\nType 'help' to see available commands.\n")

        while True:
            self.current_room.rooms()
            command = input("\nWhat do you want to do? ").strip().lower()

            if command == "help":
                self.show_help()

            elif command == "go":
                new_room = self.current_room.get_room()
                if new_room:
                    self.current_room.new_room(new_room)

            elif command == "take":
                if self.current_room.items:
                    item = self.current_room.items.pop(0)
                    print(f"You picked up: {item}")
                    self.inventory.append(item)
                    self.check_trials(item)
                else:
                    print("There’s nothing to take here.")

            elif command == "inventory":
                if self.inventory:
                    print("Your inventory:", ", ".join(self.inventory))
                else:
                    print("Your inventory is empty.")

            elif command == "quit":
                print("Thanks for playing. Goodbye!")
                break

            else:
                print("Invalid command. Type 'help' to see available commands.")

            if self.check_victory():
                break

    def show_help(self):
        print("\nAvailable commands:")
        print("  go        - Move to another room")
        print("  take      - Pick up an item in the room")
        print("  inventory - Show collected items")
        print("  quit      - Exit the game\n")

    def check_trials(self, item):
        if item == "Diadem of Wit":
            answer = input("🧠 Riddle: What has keys but can’t open locks? ").lower()
            if "piano" in answer:
                print("Correct! You’ve proven your wit.")
            else:
                print("Wrong! But you keep the Diadem anyway…")
        elif item == "Medallion of Loyalty":
            choice = input("💛 A friend asks for help even though it delays you. Help them? (yes/no) ").lower()
            if choice == "yes":
                print("Your loyalty shines! You’ve earned the Medallion.")
            else:
                print("You chose not to help, but you still carry the Medallion…")
        elif item == "Heart of Courage":
            action = input("❤️ Flames rise around you! Do you stand firm? (yes/no) ").lower()
            if action == "yes":
                print("Your courage is undeniable!")
            else:
                print("Fear grips you, but you still hold the Heart.")

    def check_victory(self):
        if {"Diadem of Wit", "Medallion of Loyalty", "Heart of Courage"}.issubset(set(self.inventory)) \
           and self.current_room.room == "Room of Secrets":
            print("\n✨ The artifacts glow! The Room of Secrets opens… You win! ✨")
            return True
        return False


if __name__ == "__main__":
    game = Game()
    game.play()
