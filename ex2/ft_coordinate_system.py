import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input(
            "Enter new coordinates as floats in format 'x,y,z':"
            )
        coord_list = coordinates.split(',')

        if len(coord_list) != 3:
            print("Invalid syntax")
            continue

        values = []
        for coord in coord_list:
            try:
                values.append(float(coord))
            except ValueError as e:
                print(f"Error on parameter '{coord}': {e}")
                break
        else:
            return (values[0], values[1], values[2])


def distance(point_a: tuple[float, float, float],
             point_b: tuple[float, float, float]) -> float:
    return math.sqrt((point_b[0] - point_a[0])**2 +
                     (point_b[1] - point_a[1])**2 +
                     (point_b[2] - point_a[2])**2)


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===\n")

    print("Get a first set of coordinates")
    first_coord = get_player_pos()
    print(f"Got a first tuple: {first_coord}")
    print("It includes: "
          f"X={first_coord[0]}, Y={first_coord[1]}, Z={first_coord[2]}"
          )
    print("Distance to center: "
          f"{round(distance(first_coord, (0, 0, 0)), 4)}"
          )

    print("\nGet a second set of coordinates")
    second_coord = get_player_pos()
    print("Distance between the 2 sets of coordinate: "
          f"{round(distance(first_coord, second_coord), 4)}"
          )


if __name__ == "__main__":
    ft_coordinate_system()
