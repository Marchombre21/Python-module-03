# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_coordinate_system.py                            :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/13 07:29:59 by bfitte            #+#    #+#             #
#    Updated: 2026/01/13 07:30:00 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

import math
import sys


def calculate_distance(tup1: tuple, tup2: tuple):
    x1, y1, z1 = tup1
    x2, y2, z2 = tup2
    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
    print(f"Distance between {tup1} and {tup2}: {distance:.2f}")


def parsing_inputs(values: str) -> tuple:
    numbers = values.split(',')
    for i, number in enumerate(numbers):
        try:
            numbers[i] = int(number)
        except ValueError:
            raise ValueError(f"I typed {number} instead of "
                             "'<number>,<number>,<number>'")
    tup = (tuple(numbers))
    print(f"Parsed position: {tup}")
    return tup


def main():
    print("=== Game Coordinate System ===\n")
    coordinates = (10, 20, 5)
    print(f"Position created: {coordinates}")
    calculate_distance((0, 0, 0), coordinates)
    if len(sys.argv) < 2:
        print("No arguments were passed, position remains unchanged")
    elif len(sys.argv) > 2:
        print("Too many arguments were passed. Impossible to "
              "triangulate position.")
    else:
        print("\nParsing coordinates: \"3,4,0\"")
        try:
            coordinates = parsing_inputs("3,4,0")
            calculate_distance((0, 0, 0), coordinates)
        except Exception as e:
            print(f"Error parsing coordinates: {e}")
            print(f"Error details - Type: {type(e)}, Args: (\"{e}\")")
        print(f"\nParsing invalid coordinates: \"{sys.argv[1]}\"")
        try:
            coordinates = parsing_inputs(sys.argv[1])
            calculate_distance((0, 0, 0), coordinates)
        except Exception as e:
            print(f"Error parsing coordinates: {e}")
            print(f"Error details - Type: {type(e)}, Args: (\"{e}\")")
        print("\nUnpacking demonstration:")
        x, y, z = coordinates
        print(f"Player at x={x}, y={y}, z={z}")
        print(f"Coordinates: X={x}, Y={y}, Z={z}")


if __name__ == "__main__":
    main()
