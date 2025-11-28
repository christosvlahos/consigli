from collections import deque, defaultdict

from building import Room

class Floor:
    """
    Represents a single floor of a building. A floor can contain a set of rooms and allows for:

        - Room creation
        - Door creation between two rooms in the floor
        - Finding path between two given rooms using the Breadth First Search (BFS) algorithm.

    """


    def __init__(self, rooms:dict):
        '''
        Create a new floor instance.

        Parameters
        ----------
        rooms : dict
            Dictionary of the form {Room.name: Room} for all the rooms in the floor.
        
        '''

        self.rooms = rooms 


    def add_room(self, new_room:Room):
        """
        Add a new room to the floor.

        Parameters
        ----------
        new_room : Room
            Room object to be added to this floor

        Raises
        ------
        ValueError
            If a room with the same name already exists.
        """
         
        if new_room.name in self.rooms.keys():
            raise ValueError(f'Room {new_room.name} already exists')
        
        self.rooms[new_room.name] = new_room

    
    def get_rooms(self):
        """
        Retrieve the full list of rooms for this floor.

        """
        return self.rooms


    def add_door_between_rooms(self, room1:Room, room2:Room, door_id:int):
        """
        Wrapper function for adding door between two rooms in the same floor.

        Parameters
        ----------
        room1 : Room
        room2 : Room
        door_id : int
            Door ID connecting the two rooms.

        """        
        self.rooms[room1.name].add_door(door_id, room2)


    def find_path(self, start:str, end:str):
        """
        Find the shortest path between two rooms using BFS.

        Parameters
        ----------
        start : Room
        end : Room

        Returns
        -------
        list[str] or None
            Ordered list of room names forming the path, or None if unreachable.

        Raises
        ------
        ValueError
            If either room does not exist.
        """

        if (start not in self.rooms) | (end not in self.rooms):
            raise ValueError("Start or end room does not exist in the floor.")

        queue = deque([start])
        visited = {start}
        log = {start: None}

        # BFS traversal
        while queue:
            current = queue.popleft()

            # Stop early if target reached
            if current == end:
                break

            for door_target in self.rooms[current].doors.values():
                if door_target not in visited:
                    visited.add(door_target)
                    log[door_target] = current
                    queue.append(door_target)

        if end not in log:
            return None  # No path found

        # Reconstruct path
        path = []
        node = end
        while node:
            path.append(node)
            node = log[node]
        return list(reversed(path))
    

    def find_all_shortest_paths(self, start, end):
        if start not in self.rooms or end not in self.rooms:
            raise ValueError("Start or end room does not exist.")

        # BFS initialization
        queue = deque([start])
        visited = {start: 0}  # distance from start
        parents = defaultdict(list)

        found_distance = None  # shortest distance once end is reached

        # --- BFS LOOP ---
        while queue:
            current = queue.popleft()

            if found_distance is not None and visited[current] > found_distance:
                break

            for nxt in self.rooms[current].doors.values():

                if nxt not in visited:
                    visited[nxt] = visited[current] + 1
                    parents[nxt].append(current)
                    queue.append(nxt)

                    if nxt == end:
                        found_distance = visited[nxt]

                elif visited[nxt] == visited[current] + 1:
                    parents[nxt].append(current)

        if end not in visited:
            return []

        # --- BACKTRACK ---
        all_paths = []

        def backtrack(room, path):
            if room == start:
                all_paths.append(list(reversed(path + [room])))
                return
            for p in parents[room]:
                backtrack(p, path + [room])

        backtrack(end, [])

        return sorted(all_paths)

    