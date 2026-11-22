import math


def calc_distance(
    p1: tuple[float, float, float],
    p2: tuple[float, float, float],
) -> float:
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        try:
            x, y, z = coordinates.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        val = ""
        try:
            coordinates: list[float] = []
            for part in (x, y, z):
                value = part.strip()
                coordinates += [float(value)]
            return (coordinates)
        except ValueError as e:
            print(f"Error on parameter '{val}': {e}")


def main() -> None:
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    x1, y1, z1 = pos1
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    dist_center: float = calc_distance((0, 0, 0), pos1)
    print(f"Distance to center: {round(dist_center, 4)}")
    print()
    print("Get a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()
    dist_between: float = calc_distance(pos1, pos2)
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(dist_between, 4)}"
    )


if __name__ == "__main__":
    main()
