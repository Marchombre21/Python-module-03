# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_analytics_dashboard.py                          :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/15 09:08:41 by bfitte            #+#    #+#             #
#    Updated: 2026/01/15 09:08:42 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

class InventoryError(Exception):
    def __init__(self, details: str = None):
        message = f"Caught a {self.__class__.__name__}: "
        if details:
            message += details
        super().__init__(message)


class CategoryError(InventoryError):
    pass


class QuantityError(InventoryError):
    pass


class NotEnoughPlayersError(InventoryError):
    pass


class UnknowPlayerError(InventoryError):
    pass


class Item:
    def __init__(self, name: str, quantity: int):
        self.__name = name.capitalize()
        self.__quantity = quantity

    def set_quantity(self, quantity: int):
        if self.__quantity + quantity < 0:
            raise QuantityError("Not enough items in bag to remove this"
                                f" quantity ({quantity})")
        else:
            self.__quantity += quantity

    def get_quantity(self):
        return self.__quantity

    def get_name(self):
        return self.__name

    def get_category(self):
        return self.__class__.__name__.lower()


class Consumable(Item):
    def __init__(self, name: str, quantity: int, rarity: str, value: int):
        super().__init__(name, quantity)
        self.__rarity = rarity
        self.__value = value

    def get_rarity(self):
        return self.__rarity

    def get_value(self):
        return self.__value


class Weapon(Consumable):
    pass


class Armor(Consumable):
    pass


class Player:
    def __init__(self, name: str, achievements: set, score: int):
        if name == "":
            raise ValueError("Player's name cannot be empty!")
        else:
            self.__name = name.capitalize()
            self.__inventory = {"weapon": {}, "consumable": {},
                                "armor": {}}
            self.__achievements = achievements
            self.__score = score
            Competition.players.append(self)

    def _check_presence(self, type: str, name: str):
        """Get the asked inventory's category and check if the name is in.
        Return bool.
        """
        return name in self.__inventory.get(type, {})

    def get_achievements(self):
        return self.__achievements

    def get_score(self):
        return self.__score

    def get_name(self):
        return self.__name

    def add_inventory(self, item: Item):
        item_name = item.get_name()
        cat = item.get_category()
        item_quantity = item.get_quantity()
        if cat not in self.__inventory:
            raise InventoryError("No category with this name in inventory")
        if self._check_presence(cat, item_name):
            self.__inventory[cat][item_name].set_quantity(item_quantity)
        else:
            self.__inventory[cat][item_name] = item

    def remove_inventory(self, type: str, name: str, quantity: int):
        item_name = name.capitalize()
        if type not in self.__inventory:
            raise InventoryError("No category with this name in inventory")
        if self._check_presence(type, item_name) is False:
            raise CategoryError("No item with this name in this category.")
        else:
            item_quantity = self.__inventory[type][item_name].get_quantity()
            if item_quantity > quantity:
                self.__inventory[type][item_name].set_quantity(-quantity)
            else:
                del self.__inventory[type][item_name]

    def display_inventory(self):
        print(f"\n=== {self.__name}'s Inventory ===")
        for category, item_cat in self.__inventory.items():
            if not item_cat:
                continue
            for item in item_cat.values():
                name = item.get_name()
                qty = item.get_quantity()
                value = item.get_value()
                rarity = item.get_rarity()
                print(f"{name} ({category}, {rarity}): {qty}x @ {value} gold"
                      f" each = {qty * value} gold")

    def value_inventory(self):
        result = 0
        for item_cat in self.__inventory.values():
            if not item_cat:
                continue
            for item in item_cat.values():
                result += (item.get_quantity() * item.get_value())
        return result

    def get_not_alone_objects(self, type: str) -> dict:
        """Here I extract dictionnaries of the categories's dictionnaries"""
        objects = {obj.get_name(): obj.get_quantity() for obj in
                   self.__inventory[type].values() if obj.get_quantity() > 1}
        return objects

    def get_achievements_by_char(self, char: str):
        achievements = {achievement for achievement in
                        self.get_achievements() if char in achievement}
        return achievements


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
        return {achievement for p in cls.players
                for achievement in p.get_achievements()}

    @classmethod
    def get_best_inventories(cls):
        winners = [player.get_name() for player in cls.players
                   if player.value_inventory() > 350]
        return winners

    @classmethod
    def get_number_achievements(cls):
        return {p.get_name(): len(p.get_achievements()) for p in cls.players}

    @classmethod
    def get_best_scorers(cls):
        winners = [player.get_name() for player in cls.players
                   if player.get_score() > 2000]
        return winners

    @classmethod
    def get_double_scores(cls):
        for player in cls.players:
            yield player.get_score() * 2

    @classmethod
    def get_average_score(cls):
        result = 0
        for player in cls.players:
            result += player.get_score()
        return result / len(cls.players)

    @classmethod
    def get_top(cls):
        podium = [player for player in cls.players if
                  player.get_score() > 2000]
        if not podium:
            return sorted(cls.players, key=lambda p: len(p.get_achievements()),
                          reverse=True)[0]
        return sorted(podium, key=lambda p: len(p.get_achievements()),
                      reverse=True)[0]


def transfer_inventory(player1: Player, player2: Player, item: Item):
    name = item.get_name()
    quantity = item.get_quantity()
    cat = item.get_category()
    player1.remove_inventory(cat, name, quantity)
    player2.add_inventory(item)


def main():
    sets = [
        ["first_kill", "level_10", "treasure_hunter", "speed_demon"],
        ["first_kill", "level_10", "boss_slayer", "collector"],
        ["treasure_hunter", "level_10", "boss_slayer",
         "speed_demon", "perfectionist"]
    ]
    try:
        print("=== Game Analytics Dashboard ===")
        alice = Player("alice", set(sets[0]), 2300)
        bob = Player("bob", set(sets[1]), 1500)
        charlie = Player("charlie", set(sets[2]), 3600)
        alice.add_inventory(Consumable("potion", 5, "common", 15))
        alice.add_inventory(Armor("shield", 1, "uncommon", 250))
        alice.add_inventory(Weapon("long sword", 1, "rare", 150))
        alice.add_inventory(Weapon("bow", 1, "very rare", 300))
        bob.add_inventory(Consumable("potion", 5, "common", 15))
        bob.add_inventory(Armor("shield", 1, "uncommon", 250))
        bob.add_inventory(Weapon("long sword", 1, "rare", 150))
        charlie.add_inventory(Weapon("bow", 1, "very rare", 300))
        print("\n=== Dict Comprehension Examples ===")
        print("Not alone objects in Alice's inventory:"
              f"{alice.get_not_alone_objects('consumable')}")
        alice.add_inventory(Consumable("bread", 2, "common", 3))
        print("Not alone objects in Alice's inventory:"
              f"{alice.get_not_alone_objects('consumable')}")
        print(f"Achievement counts: {Competition.get_number_achievements()}")
        print("\n=== Yield example ===")
        double_scores_generator = Competition.get_double_scores()
        print("Scores doubled: ")
        for _ in range(len(Competition.players)):
            print(next(double_scores_generator))
        print("\n=== List Comprehension Examples ===")
        print(f"High scorers (>2000): {Competition.get_best_scorers()}")
        print(f"Best inventories (350+): {Competition.get_best_inventories()}")
        transfer_inventory(alice, charlie, Weapon("bow", 1, "very rare", 300))
        transfer_inventory(alice, charlie, Armor("shield", 1, "uncommon", 250))
        print(f"Best inventories (350+): {Competition.get_best_inventories()}")
        print("\n=== Set Comprehension Examples ===")
        print("Alice's achievements with chosen character:"
              f" {alice.get_achievements_by_char('0')}")
        print("\n=== Combined Analysis ===")
        print(f"Total players: {len(Competition.players)}")
        print(f"Total unique achievements: {len(Competition.get_uniques())}")
        print(f"Average score: {Competition.get_average_score():.1f}")
        top_player = Competition.get_top()
        print(f"Top performer: {top_player.get_name()} ("
              f"{top_player.get_score()} points, "
              f"{len(top_player.get_achievements())} achievements)")
    except InventoryError as e:
        print(e)


if __name__ == "__main__":
    main()
