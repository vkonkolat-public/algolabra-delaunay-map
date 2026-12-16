import random

if __package__:
    from .bowyer_watson import bowyer_watson
    from .konkomesh import KonkoMesh
    from .mst_prim import prim_mst
    from .matlib_visualiser import matlib_mst_visualisation_no_freeze
else:  # pragma: no cover
    from bowyer_watson import bowyer_watson
    from konkomesh import KonkoMesh
    from mst_prim import prim_mst
    from matlib_visualiser import matlib_mst_visualisation_no_freeze

DUNGEON_WIDTH = 80
DUNGEON_HEIGHT = 25
ROOM_COUNT = 10
ROOM_RADIUS = 2
ROOM_DISTANCE = 3

# Rooms can't touch each other or be off limits
def check_if_room_can_be_placed(dungeon_map: list[list[str]], center: tuple[int, int]) -> bool:
    for i in range(center[0] - ROOM_DISTANCE, center[0] + ROOM_DISTANCE + 1):
        for j in range(center[1] - ROOM_DISTANCE, center[1] + ROOM_DISTANCE + 1):
            if 0 <= i < DUNGEON_WIDTH and 0 <= j < DUNGEON_HEIGHT:
                if dungeon_map[j][i] == '.':
                    return False
    return True

# Transform all dungeon tiles to "." in room radius
def mark_room_on_dungeon_map(dungeon_map: list[list[str]], center: tuple[int, int]) -> None:
    for i in range(center[0] - ROOM_RADIUS, center[0] + ROOM_RADIUS + 1):
        for j in range(center[1] - ROOM_RADIUS, center[1] + ROOM_RADIUS + 1):
            if 0 <= i < DUNGEON_WIDTH and 0 <= j < DUNGEON_HEIGHT:
                dungeon_map[j][i] = '.'


def main():
    while True:
        my_answer = input("Do you want to generate a dungeon map? (y/n): ")
        if my_answer.lower() != 'y':
            print("Exiting the program.")
            return
        dungeon_map = create_empty_dungeon_map_array()

        room_centers = []
        for _ in range(ROOM_COUNT):
            # check for rooms placements until valid placement is found
            room_center = get_random_coordinate_in_dungeon_map()
            while not check_if_room_can_be_placed(dungeon_map, room_center): # Abunai
                room_center = get_random_coordinate_in_dungeon_map()
            room_centers.append(room_center)
            mark_room_on_dungeon_map(dungeon_map, room_center)
        
        # get the delaunay triangulation of the room centers
        delaunay_triangles = bowyer_watson(room_centers)

        # get the MST of the delaunay triangulation
        mst_prim_konkomesh = prim_mst(delaunay_triangles)
        make_corridors(dungeon_map, mst_prim_konkomesh)

        # print to terminal and show MST
        print_dungeon_map(dungeon_map)
        # matlib needs the y axis flipped to sync with dungeon map
        # fucking flippity blippity luchadores
        for i in range(len(mst_prim_konkomesh.get_vertices())):
            x, y = mst_prim_konkomesh.get_vertices()[i]
            mst_prim_konkomesh.get_vertices()[i] = (x, DUNGEON_HEIGHT - 1 - y)
        input("Press Enter to continue... remember to close the visualitation window first.")
        matlib_mst_visualisation_no_freeze(mst_prim_konkomesh)

        # wait for user input to close the program



def get_random_coordinate_in_dungeon_map() -> tuple[int, int]:
    x = random.randint(2, DUNGEON_WIDTH - 3)
    y = random.randint(2, DUNGEON_HEIGHT - 3)
    return (x, y)

# "#" means empty space or "wall"
def create_empty_dungeon_map_array() -> list[list[str]]:
    return [['#' for _ in range(DUNGEON_WIDTH)] for _ in range(DUNGEON_HEIGHT)]


# TODO: Replace with A* algo later
def make_corridors(dungeon_map: list[list[str]], mst_konkomesh: KonkoMesh) -> None:
    mst_edges = mst_konkomesh.get_edges()
    for start_index, end_index in mst_konkomesh.get_edges():
        start = mst_konkomesh.get_vertices()[start_index]
        end = mst_konkomesh.get_vertices()[end_index]
        x1, y1 = start
        x2, y2 = end

        # horizontal corridors
        for x in range(min(x1, x2), max(x1, x2) + 1):
            if 0 <= x < DUNGEON_WIDTH and 0 <= y1 < DUNGEON_HEIGHT:
                dungeon_map[y1][x] = '.'

        # vertical corridor
        for y in range(min(y1, y2), max(y1, y2) + 1):
            if 0 <= x2 < DUNGEON_WIDTH and 0 <= y < DUNGEON_HEIGHT:
                dungeon_map[y][x2] = '.'


def print_dungeon_map(dungeon_map: list[list[str]]) -> None:
    print()
    print('\n'.join(''.join(row) for row in dungeon_map))
    print()

if __name__ == "__main__":  # pragma: no cover
    main()
