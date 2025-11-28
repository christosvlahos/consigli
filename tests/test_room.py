import pytest
from building import Room


def test_room_creation():
    room = Room("Room1", adj_rooms=("Room2", "Room3"), n_windows=0, n_lights=2)
    assert room.name == "Room1"
    assert room.n_windows == 0
    assert room.n_lights == 2
    assert room.adj_rooms == ("Room2", "Room3")
    assert room.doors == {}


def test_amend_window_and_light():
    room = Room("Room1", adj_rooms=(), n_lights=0, n_windows=0)
    room.amend_windows(1)
    room.amend_lights(1)
    assert room.n_windows == 1
    assert room.n_lights == 1

    with pytest.raises(ValueError) as exc_info:
        room.set_windows(-1)
    assert str(exc_info.value) == "Can't set the number of windows to a negative number"


def test_amend_window_and_light_exceptions():
    room = Room("Room1", adj_rooms=(), n_lights=3, n_windows=2)

    with pytest.raises(ValueError) as exc_info:
        room.amend_windows(-3)
    assert str(exc_info.value) == "Can't remove more windows than present."

    with pytest.raises(ValueError) as exc_info:
        room.amend_lights(-5)
    assert str(exc_info.value) == "Can't remove more lights than present."


def test_set_windows_lights():
    room = Room("Room1", adj_rooms=(), n_lights=2, n_windows=6)
    room.set_windows(5)
    room.set_lights(3)
    assert room.n_windows == 5
    assert room.n_lights == 3


def test_set_windows_lights_exceptions():
    room = Room("Room1", adj_rooms=(), n_lights=2, n_windows=6)
    with pytest.raises(ValueError) as exc_info:
        room.set_windows(-1)
    assert str(exc_info.value) == "Can't set the number of windows to a negative number"

    with pytest.raises(ValueError) as exc_info:
        room.set_lights(-3)
    assert str(exc_info.value) == "Can't set the number of lights to a negative number"


def test_add_door():
    room = Room("Room1", ("Room2", "Room3"), n_windows=2, n_lights=3)
    room2 = Room('Room2', ("Room1"), n_windows=3, n_lights=2)
    room.add_door(1, room2)
    assert 1 in room.doors
    assert 1 in room2.doors
    assert room.doors[1] == "Room2"
    assert room2.doors[1] == "Room1"

    # Checking if ValueError works for non-adjacent rooms
    with pytest.raises(ValueError) as exc_info:
        room3 = Room("Room3", ('Room1'), n_lights=3, n_windows=1)
        room2.add_door(2, room3)
    assert str(exc_info.value) == f"Room {room3.name} is not adjacent to {room2.name}."

    # Checking if ValueError works for non-adjacent rooms
    with pytest.raises(ValueError) as exc_info:
        room.add_door(1, room2)
    assert str(exc_info.value) == f"Door {1} already exists in {room.name}."


def test_rename_room():
    room = Room("Room1", adj_rooms=(), n_windows=0, n_lights=0)
    room.rename_room("Room2")
    assert room.name == "Room2"