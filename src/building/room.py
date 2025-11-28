from __future__ import annotations

class Room:
    '''
    Object for representation of a single room instance. Each room has:

        - A name
        - A tuple of rooms (immutable)
        - A dictionary of doors i.e. {door_id: adj_room.name}
        - Number of windows in the room
        - Number of lights in the room
    '''

    def __init__(self, name:str, adj_rooms:tuple, n_windows:int, n_lights:int):
        '''
        Create a new room instance. Initially no doors are present.

        Parameters
        ----------
        name : str
            The name of the room.
        adj_rooms : list[str]
            List of names of rooms that are adjacent. This property can't be changed.
        windows : int, optional
            Initial number of windows.
        lights : int, optional
            Initial number of lights.

        '''
        self.name = name
        self.adj_rooms = adj_rooms
        self.doors = {} # initiate room without doors. They can be added later when more rooms are available
        self.n_windows = n_windows
        self.n_lights = n_lights


    def get_adj_roooms(self):
        """
        Return the tuple of adjacent rooms
        """
        return self.adj_rooms


    def get_doors(self):
        """
        Return the dictionary of doors that connect the rom to others
        """
        return self.doors
    

    def add_door(self, door_id:int, adj_room:Room):
        """
        Create a door between this room and an adjacent one.

        Parameters
        ----------
        door_id : int
            Unique ID for the door within this room.
        adj_room : Room
            Name of adjacent room this door connects to.

        Raises
        ------
        ValueError
            If adj_room is not adjacent to this room or the door ID already exists in any of the two rooms.
        """

        # Check the two rooms are adjacent
        if adj_room.name not in self.adj_rooms:
            raise ValueError(f"Room {adj_room.name} is not adjacent to {self.name}.")
        
        # Check door ID doesn't already exist in any of the two rooms
        if door_id in self.doors:
            raise ValueError(f"Door {door_id} already exists in {self.name}.")
        if door_id in adj_room.doors:
            raise ValueError(f"Door {door_id} already exists in {adj_room.name}.")
        
        # Update the door info for BOTH rooms
        self.doors[door_id] = adj_room.name
        adj_room.doors[door_id] = self.name

    
    def amend_lights(self, n:int):
        """
        Increase or decrease the number of lights.

        Parameters
        ----------
        n : int
            Number of lights to add (n > 0) or subtract (n < 0).

        Raises
        ------
        ValueError
            If the number of lights we sunbtract is larger than the present.

        """
        if (n < 0) & (abs(n) > self.n_lights):
            raise ValueError("Can't remove more lights than present.")
        
        self.n_lights += n


    def amend_windows(self, n:int):
        """
        Increase or decrease the number of windows.

        Parameters
        ----------
        n : int
            Number of windows to add (n > 0) or subtract (n < 0).

        Raises
        ------
        ValueError
            If the number of windows we sunbtract is larger than the present.

        """

        if (n < 0) & (abs(n) > self.n_windows):
            raise ValueError("Can't remove more windows than present.")
        
        self.n_windows += n

    def set_lights(self, n:int):
        """
        Set the number of lights to n.

        Parameters
        ----------
        n : int
            Number of lights to add (n > 0) or subtract (n < 0).

        Raises
        ------
        ValueError
            If the number of lights we set is negative.

        """
        if n < 0:
            raise ValueError("Can't set the number of lights to a negative number")
        
        self.n_lights = n


    def set_windows(self, n:int):
        """
        Increase or decrease the number of windows.

        Parameters
        ----------
        n : int
            Number of windows to add (n > 0) or subtract (n < 0).

        Raises
        ------
        ValueError
            If the number of windows we set is negative.

        """
        if n < 0:
            raise ValueError("Can't set the number of windows to a negative number")
        
        self.n_windows = n



    def rename_room(self, new_name:str):
        """
        Rename the room.
        
        Parameters
        ----------
        new_name : str
            Updated name to replace the previous one.

        """
        self.name = new_name


    def __repr__(self):
        return f"Room({self.name}, adj={self.adj_rooms}, doors={self.doors})"
    
