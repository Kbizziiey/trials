import json
class Room:
    def __init__(self, rooms):
        self.room = rooms[0]
        self.description = rooms[1]
        self.exits = rooms[2]
        self.items = rooms[3]
    
    def rooms(self):
        print("You are in", self.room)
        print(self.description)
        for k, v in self.exits.items():
            print('Your exits are', k, 'to', v)
        for i in self.items:
            print("You can pick up the following items:", i)
    def direction(self):
        where = input('where do you want to go:')
        if where in self.exits.keys():
            return self.exits[where]
        else:
            print("Invalid direction!")
            return None
        
    def get_room(self):
        directions = self.direction()
        room_model = []
        with open("game_data.json") as file:
            rooms = json.load(file)
        room_index = rooms['rooms']
        for key, value in room_index.items():
            if directions == key:
                room_model.append(key)
                room_model.append(rooms["rooms"][key]["description"])
                room_model.append(rooms["rooms"][key]["exits"])
                room_model.append(rooms["rooms"][key]["items"])
        return room_model
    
    def new_room(self, new):
        self.room = new[0]
        self.description = new[1]
        self.exits = new[2]
        self.items = new[3]
