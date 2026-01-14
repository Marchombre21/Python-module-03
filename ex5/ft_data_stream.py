# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_data_stream.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/14 13:45:45 by bfitte            #+#    #+#             #
#    Updated: 2026/01/14 13:45:46 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

import random
import time


def generate_events(n):
    """Generate as many events as requested. Use random lib to generate
    random events
    """
    players = [
        {"name": "alice", "level": 0},
        {"name": "bruno", "level": 0},
        {"name": "bob", "level": 0},
        {"name": "charlie", "level": 0},
        {"name": "hervé", "level": 0},
    ]
    events = [
        "killed monster",
        "found treasure",
        "leveled up",
        "found love",
        "killed children (oops)",
    ]
    for i in range(n):
        player = random.choice(players)
        player_name = player["name"].capitalize()
        level = player["level"]
        event = random.choice(events)
        if event == "leveled up":
            player["level"] += 1
            level = player["level"]
        yield {
            "sentence": f"Event {i + 1}: Player {player_name} "
                        f"(level {level}) {event}",
            "event_number": i + 1,
            "player": player,
            "event": event
        }


def generate_events_array(n):
    """Same as previous function but it store results in an array and return it
    instead of a generator
    """
    players = [
        {"name": "alice", "level": 0},
        {"name": "bruno", "level": 0},
        {"name": "bob", "level": 0},
        {"name": "charlie", "level": 0},
        {"name": "hervé", "level": 0},
    ]
    events = [
        "killed monster",
        "found treasure",
        "leveled up",
        "found love",
        "killed children (oops)",
    ]
    array = []
    for i in range(n):
        player = random.choice(players)
        player_name = player["name"].capitalize()
        level = player["level"]
        event = random.choice(events)
        if event == "leveled up":
            player["level"] += 1
            level = player["level"]
        array.append({
            "sentence": f"Event {i + 1}: Player {player_name} "
                        f"(level {level}) {event}",
            "event_number": i + 1,
            "player": player,
            "event": event
        })
    return array


def fibonacci_sequence():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def get_analyses(g, nb):
    """Iterate in generator and print what is asked"""
    print(f"\nProcessing {nb} game events...")
    max_level = 0
    nb_ope = 0
    nb_treasures = 0
    nb_love = 0
    nb_children = 0
    nb_level = 0
    nb_monsters = 0
    for element in g:
        if nb_ope < 10:
            print(element["sentence"])
        if element["player"]["level"] > max_level:
            max_level = element["player"]["level"]
        match element["event"]:
            case "killed monster":
                nb_monsters += 1
            case "found treasure":
                nb_treasures += 1
            case "leveled up":
                nb_level += 1
            case "found love":
                nb_love += 1
            case "killed children (oops)":
                nb_children += 1
        nb_ope += 1
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {nb_ope}")
    print(f"High-level players: {max_level}")
    print(f"Treasure events: {nb_treasures}")
    print(f"Level-up events: {nb_level}")
    print(f"Love events: {nb_love}")
    print(f"Kill monsters events: {nb_monsters}")
    print(f"Kill children events: {nb_children}")


def get_analyses_array(g, nb):
    """Iterate in array and print what is asked"""
    print(f"\nProcessing {nb} game events...")
    max_level = 0
    nb_ope = 0
    nb_treasures = 0
    nb_love = 0
    nb_children = 0
    nb_level = 0
    nb_monsters = 0
    for element in g:
        if nb_ope < 10:
            print(element["sentence"])
        if element["player"]["level"] > max_level:
            max_level = element["player"]["level"]
        match element["event"]:
            case "killed monster":
                nb_monsters += 1
            case "found treasure":
                nb_treasures += 1
            case "leveled up":
                nb_level += 1
            case "found love":
                nb_love += 1
            case "killed children (oops)":
                nb_children += 1
        nb_ope += 1
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {nb_ope}")
    print(f"High-level players: {max_level}")
    print(f"Treasure events: {nb_treasures}")
    print(f"Level-up events: {nb_level}")
    print(f"Love events: {nb_love}")
    print(f"Kill monsters events: {nb_monsters}")
    print(f"Kill children events: {nb_children}")


def generate_primes():
    number = 2
    while True:
        is_prime = True
        limit = int(number ** 0.5)
        for i in range(2, limit + 1):
            if number % i == 0:
                is_prime = False
                break
        if is_prime:
            yield number
        number += 1


def main():
    nb_event = 10000
    generator_time = time.time()
    g = generate_events(nb_event)
    get_analyses(g, nb_event)
    generator_end_time = time.time()
    elapsed_generator_time = generator_end_time - generator_time
    generator_time = time.time()
    array = generate_events_array(nb_event)
    get_analyses_array(array, nb_event)
    generator_end_time = time.time()
    elapsed_generator_array_time = generator_end_time - generator_time
    print("\nMemory usage: Constant (streaming)")
    print(f"Processing time: {elapsed_generator_time:.10f}")
    print("\nMemory usage: static (array)")
    print(f"Processing time: {elapsed_generator_array_time:.10f}")
    print("\n=== Generator Demonstration ===")
    fibonacci = fibonacci_sequence()
    print("Fibonacci sequence (first 10): ")
    for _ in range(10):
        print(next(fibonacci), end=" ")
    prime_numbers = generate_primes()
    print("\nPrime numbers (first 5): ")
    for _ in range(5):
        print(next(prime_numbers), end=" ")


if __name__ == "__main__":
    main()
