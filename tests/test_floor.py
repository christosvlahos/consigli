import pytest
from building import Building, Floor, Room


# Set a test floor object here
@pytest.fixture
def sample_floor():
    roomA = Room("A", ("B", "C", "E"), 2, 3)
    roomB = Room("B", ("A", "D", "E"), 1, 2)
    roomC = Room("C", ("A", "D", "E"), 2, 5)
    roomD = Room("D", ("B", "C"), 1, 1)
    roomE = Room("E", ("A", "B", "C"), 3, 5)
    room_dict = {'A': roomA, 'B': roomB, 'C': roomC, 'D': roomD, 'E': roomE}

    floor = Floor(room_dict)
    return floor


def test_add_room(sample_floor):
    roomF = Room("F", (), 2, 1)
    sample_floor.add_room(roomF)
    assert roomF.name in sample_floor.rooms.keys()

    with pytest.raises(ValueError) as exc_info:
        roomB = Room("B", ("A", "D"), 1, 2)
        sample_floor.add_room(roomB)
    assert str(exc_info.value) == f'Room {roomB.name} already exists'


def test_add_door_between_adjacent_rooms(sample_floor):
    roomA = sample_floor.rooms["A"]
    roomB = sample_floor.rooms["B"]
    roomC = sample_floor.rooms["C"]
    sample_floor.add_door_between_rooms(roomA, roomB, 1)
    assert sample_floor.rooms["A"].doors[1] == "B"
    assert sample_floor.rooms["B"].doors[1] == "A"

    # Check that won't create second door with the same ID
    with pytest.raises(ValueError) as exc_info:
        sample_floor.add_door_between_rooms(roomA, roomC, 1)
    assert str(exc_info.value) == f"Door {1} already exists in {roomA.name}."


def test_add_door_between_non_adjacent_rooms(sample_floor):
    with pytest.raises(ValueError) as exc_info:
        roomA = sample_floor.rooms["A"]
        roomD = sample_floor.rooms["D"]
        sample_floor.add_door_between_rooms(roomA, roomD, 5)
    assert str(exc_info.value) == f"Room {roomD.name} is not adjacent to {roomA.name}."


def test_path_finding(sample_floor):
    # One path only
    roomA = sample_floor.rooms["A"]
    roomB = sample_floor.rooms["B"]
    roomD = sample_floor.rooms["D"]
    sample_floor.add_door_between_rooms(roomA, roomB, 1)
    sample_floor.add_door_between_rooms(roomB, roomD, 2)
    start_room = sample_floor.rooms["A"]
    end_room = sample_floor.rooms["D"]
    path = sample_floor.find_all_shortest_paths(start_room.name, end_room.name)
    assert path == [["A", "B", "D"]]


def test_path_finding_many_paths(sample_floor):
    # Multiple paths of same length
    roomA = sample_floor.rooms["A"]
    roomB = sample_floor.rooms["B"]
    roomC = sample_floor.rooms["C"]
    roomD = sample_floor.rooms["D"]
    sample_floor.add_door_between_rooms(roomA, roomB, 1)
    sample_floor.add_door_between_rooms(roomB, roomD, 2)
    sample_floor.add_door_between_rooms(roomA, roomC, 3)
    sample_floor.add_door_between_rooms(roomC, roomD, 4)
    start_room = sample_floor.rooms["A"]
    end_room = sample_floor.rooms["D"]
    path = sample_floor.find_all_shortest_paths(start_room.name, end_room.name)
    assert path == sorted([["A", "B", "D"], ["A", "C", "D"]])


def test_path_finding_many_lengths(sample_floor):
    # Multiple paths of same length
    roomA = sample_floor.rooms["A"]
    roomB = sample_floor.rooms["B"]
    roomC = sample_floor.rooms["C"]
    roomD = sample_floor.rooms["D"]
    roomE = sample_floor.rooms["E"]
    sample_floor.add_door_between_rooms(roomA, roomB, 1)
    sample_floor.add_door_between_rooms(roomB, roomD, 2)
    sample_floor.add_door_between_rooms(roomA, roomC, 3)
    sample_floor.add_door_between_rooms(roomC, roomD, 4)
    sample_floor.add_door_between_rooms(roomA, roomE, 5)
    sample_floor.add_door_between_rooms(roomC, roomE, 6)
    start_room = sample_floor.rooms["A"]
    end_room = sample_floor.rooms["D"]
    path = sample_floor.find_all_shortest_paths(start_room.name, end_room.name)
    assert path == sorted([["A", "B", "D"], ["A", "C", "D"]])
