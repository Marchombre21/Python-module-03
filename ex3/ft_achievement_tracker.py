# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_coordinate_system.py                            :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/13 11:42:13 by bfitte            #+#    #+#             #
#    Updated: 2026/01/13 11:42:14 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

class CompetitionError(Exception):
    def __init__(self, details: str = None):
        message = f"Caught a {self.__class__.__name__} error: "
        if details:
            message += details
        super().__init__(message)


class NotEnoughPlayersError(CompetitionError):
    pass


class UnknowPlayerError(CompetitionError):
    pass


class Player:
    def __init__(self, name: str, achievements_set: set):
        if name == "":
            raise ValueError("Player's name cannot be empty!")
        else:
            self.__name = name.capitalize()
            self.__achievements = achievements_set
            Competition.players.append(self)

    def get_name(self):
        return self.__name

    def add_achievement(self, name: str):
        if name == "":
            raise ValueError("Achievement's name cannot be empty!")
        else:
            self.__achievements.add(name)

    def get_common(self, ennemy: set):
        return self.__achievements.intersection(ennemy)

    def get_achievements(self):
        return self.__achievements

    def rare(self, ennemy_achievements: set):
        return self.__achievements.difference(ennemy_achievements)


class Competition:
    players: list[Player] = []

    @classmethod
    def _check_players(cls):
        if len(cls.players) < 2:
            raise NotEnoughPlayersError("Not enough players in competition"
                                        " to compare achievements.")

    @classmethod
    def _find_player(cls, name: str):
        for player in cls.players:
            if player.get_name() == name.capitalize():
                return player
        raise UnknowPlayerError(f"No player with this name ({name})")

    @classmethod
    def get_uniques(cls):
        cls._check_players()
        result = cls.players[0].get_achievements()
        for player in cls.players[1:]:
            result = result.union(player.get_achievements())
        return result

    @classmethod
    def get_commons(cls):
        cls._check_players()
        result = cls.players[0].get_achievements()
        for player in cls.players[1:]:
            result = result.intersection(player.get_achievements())
        return result

    @classmethod
    def get_rare(cls):
        """In first loop I iterate on all players. In next loop I do the same
        and, if I'm not on the current player, I record all achievements of
        the other player. At the end of second loop I have all the achievements
        of others players in ennemies_achievements so I can compare both and
        record result in 'result'
        """
        cls._check_players()
        result = set()
        for i, current_player in enumerate(cls.players):
            ennemies_achievements = set()
            for j, ennemy in enumerate(cls.players):
                if i != j:
                    for enn_achiev in ennemy.get_achievements():
                        ennemies_achievements.add(enn_achiev)
            current_player_rare = current_player.rare(ennemies_achievements)
            for achievements in current_player_rare:
                result.add(achievements)
        return result

    @classmethod
    def compare(cls, name1: str, name2: str):
        """First I find players. Next I compare their results with associated
        functions
        """
        cls._check_players()
        player1 = cls._find_player(name1)
        player2 = cls._find_player(name2)
        print(f"{player1.get_name()} vs {player2.get_name()} common:"
              f" {player1.get_common(player2.get_achievements())}")
        print(f"{player1.get_name()} unique:"
              f" {player1.rare(player2.get_achievements())}")
        print(f"{player2.get_name()} unique:"
              f" {player2.rare(player1.get_achievements())}")

    @classmethod
    def get_all_players_achievements(cls):
        for player in cls.players:
            print(f"Player {player.get_name()} achievements"
                  f": {player.get_achievements()}")


def main():
    print("=== Achievement Tracker System ===\n")
    sets = [
        ["first_kill", "level_10", "treasure_hunter", "speed_demon"],
        ["first_kill", "level_10", "boss_slayer", "collector"],
        ["treasure_hunter", "level_10", "boss_slayer",
         "speed_demon", "perfectionist"]
    ]
    try:
        Player("alice", set(sets[0]))
        Player("bob", set(sets[1]))
        Player("charlie", set(sets[2]))
        Competition.get_all_players_achievements()
        print("\n=== Achievement Analytics ===")
        shared_achievements = Competition.get_uniques()
        print(f"All unique achievements: {shared_achievements}")
        print(f"Total unique achievements: {len(shared_achievements)}")
        common = Competition.get_commons()
        print(f"Common to all players: {common}")
        rare_achievements = Competition.get_rare()
        print(f"Rare achievements: {rare_achievements}")
        print("\nFIGHTING!!")
        Competition.compare("alice", "bob")
        print("\nFIGHTING!!")
        Competition.compare("bob", "charlie")
    except CompetitionError as e:
        print(e)


if __name__ == "__main__":
    main()
