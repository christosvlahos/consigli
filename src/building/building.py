from building import Floor, Room

class Building:
    def __init__(self):
        self.floors = {0: Floor(rooms={})}


    def get_floor(self, floor_number=0):
        return self.floors[floor_number]


    # Convenience wrappers
    def find_path(self, room_x:Room, room_y:Room):
        return self.get_floor().find_path(room_x, room_y)


    def add_door(self, room_1, room_2, door_id):
        return self.get_floor().add_door(room_1, room_2, door_id)


    def rename_room(self, old, new):
        return self.get_floor().rename_room(old, new)