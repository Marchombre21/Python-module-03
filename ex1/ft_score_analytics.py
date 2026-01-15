# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_score_analytics.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/12 13:06:16 by bfitte            #+#    #+#             #
#    Updated: 2026/01/12 13:06:17 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

import sys


def check_input(value: str) -> int:
    for char in value:
        if char not in "0123456789":
            raise ValueError(f"oops, I typed {value} instead of a number so "
                             "it's not recorded")
    number = int(value)
    if number > 9999:
        raise ValueError(f"Score cannot exceed 9999 ({number}) so "
                         "he isn't recorded")
    return number


class ScoreManager:
    def __init__(self, score_list: list[str]):
        self.__scores = []
        for score in score_list:
            try:
                number = check_input(score)
                self.__scores.append(number)
            except ValueError as e:
                print(e)

    def get_max(self):
        return max(self.__scores)

    def get_total_players(self):
        return len(self.__scores)

    def get_scores(self):
        return self.__scores

    def get_average(self):
        return (self.get_total() / self.get_total_players())

    def get_total(self):
        return sum(self.__scores)

    def get_min(self):
        return min(self.__scores)

    def get_range(self):
        return (self.get_max() - self.get_min())


def main():
    print("=== Player Score Analytics ===\n")
    arguments_number = len(sys.argv)
    if arguments_number < 2:
        print("No scores provided. Usage: python3"
              " ft_score_analytics.py <score1> <score2> ...")
    else:
        manager = ScoreManager(sys.argv[1:])
        print(f"Scores processed: {manager.get_scores()}")
        print(f"Total players: {manager.get_total_players()}")
        print(f"Total score: {manager.get_total()}")
        print(f"Average score: {manager.get_average()}")
        print(f"High score: {manager.get_max()}")
        print(f"Low score: {manager.get_min()}")
        print(f"Score range: {manager.get_range()}")


if __name__ == "__main__":
    main()
