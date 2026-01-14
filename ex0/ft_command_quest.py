# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_command_quest.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/12 11:48:58 by bfitte            #+#    #+#             #
#    Updated: 2026/01/12 11:48:59 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

import sys


def main():
    arguments_number = len(sys.argv)
    if arguments_number < 2:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {arguments_number - 1}")
        for i, arg in enumerate(sys.argv[1:]):
            print(f"Argument {i + 1}: {arg}")
    print(f"Total arguments: {arguments_number}")


if __name__ == "__main__":
    main()
