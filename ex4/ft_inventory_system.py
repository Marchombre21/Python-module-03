# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_inventory_system.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/13 16:24:04 by bfitte            #+#    #+#             #
#    Updated: 2026/01/13 16:24:05 by bfitte           ###   ########lyon.fr   #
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


class Player:
    def __init__(self, name: str):
        if name == "":
            raise ValueError("Player's name cannot be empty!")
        else:
            self.__name = name.capitalize()
            self.__inventory = {"weapon": {}, "consumable": {},
                                "armor": {}}

    def _check_presence(self, type: str, name: str):
        """Get the asked inventory's category and check if the name is in.
        Return bool.
        """
        return name in self.__inventory.get(type, {})

    def get_name(self):
        return self.__name

    def add_inventory(self, type: str, name: str, quantity: int, value: int,
                      rarity: str):
        item_name = name.capitalize()
        if type not in self.__inventory:
            raise InventoryError("No category with this name"
                                 f"({type}) in inventory")
        if self._check_presence(type, item_name):
            self.__inventory[type][item_name]["quantity"] += quantity
        else:
            self.__inventory[type][item_name] = {
                "name": item_name,
                "quantity": quantity,
                "value": value,
                "rarity": rarity
            }

    def remove_inventory(self, type: str, name: str, quantity: int):
        print(f"\n=== Try to remove {quantity} {name}(s) from {self.__name}"
              "'s inventory===")
        item_name = name.capitalize()
        if type not in self.__inventory:
            raise InventoryError("No category with this name in inventory")
        if self._check_presence(type, item_name) is False:
            raise CategoryError("No item with this name in this category.")
        else:
            item_value = self.__inventory[type][item_name]["value"]
            item_rarity = self.__inventory[type][item_name]["rarity"]
            if self.__inventory[type][item_name]["quantity"] > quantity:
                self.__inventory[type][item_name]["quantity"] -= quantity
            else:
                del self.__inventory[type][item_name]
            print("=== Remove successfully!!===")
            return (item_value, item_rarity)

    def get_total_value(self):
        result = 0
        total_items = 0
        rarest = set()
        for item_cat in self.__inventory.values():
            if not item_cat:
                continue
            for item in item_cat.values():
                total_items += 1
                result += (item["value"] * item["quantity"])
                if item["rarity"] in ["rare", "very rare"]:
                    rarest.add(item["name"])
        return (total_items, result, rarest)

    def inventory_report(self):
        """This function displays total value of inventory and detail how much
        items there are in each category.
        """
        print(f"\n=== {self.__name}'s Inventory report ===")
        result = 0
        count_weapon = 0
        count_armor = 0
        count_consumable = 0
        for category, item_cat in self.__inventory.items():
            if not item_cat:
                continue
            for item in item_cat.values():
                match category:
                    case "weapon":
                        count_weapon += 1
                    case "armor":
                        count_armor += 1
                    case "consumable":
                        count_consumable += 1
                result += (item["value"] * item["quantity"])
        print(f"Inventory value: {result}")
        print(f"Item count: {count_armor + count_consumable + count_weapon}")
        print(f"Categories: weapon ({count_weapon}),"
              f"consumable ({count_consumable}), armor ({count_armor})")

    def display_inventory(self):
        print(f"\n=== {self.__name}'s Inventory ===")
        for category, item_cat in self.__inventory.items():
            if not item_cat:
                continue
            for item in item_cat.values():
                name = item["name"]
                qty = item["quantity"]
                value = item["value"]
                rarity = item["rarity"]
                print(f"{name} ({category}, {rarity}): {qty}x @ {value} gold"
                      f" each = {qty * value} gold")

    def get_item_number(self, type: str, name: str):
        item_name = name.capitalize()
        if type not in self.__inventory:
            raise InventoryError("No category with this name in inventory")
        if self._check_presence(type, item_name) is False:
            return 0
        else:
            return self.__inventory[type][item_name]["quantity"]


def transfer_inventory(player1: Player, player2: Player, type: str, name: str,
                       quantity: int):
    print(f"\n=== Transaction: {player1.get_name()} gives"
          f" {player2.get_name()} {quantity} {name}(s) ===")
    value, rarity = player1.remove_inventory(type, name, quantity)
    player2.add_inventory(type, name, quantity, value, rarity)
    print("Transaction successful!")
    print("\n=== Updated Inventories ===")
    item1_number = player1.get_item_number(type, name)
    item2_number = player2.get_item_number(type, name)
    print(f"{player1.get_name()} {name}s: {item1_number}")
    print(f"{player2.get_name()} {name}s: {item2_number}")


def compare_inventories(player1: Player, player2: Player):
    """get_total_value return a tuple that contain two int and
    an other tuple. So I can extract these values like this and
    'union' both tuples to have all rare items in both inventories.
    """
    player1_name = player1.get_name()
    player2_name = player2.get_name()
    print(f"\n=== Inventory compare between {player1_name} and"
          f" {player2_name}===")
    total1_items, total1_value, rarest1 = player1.get_total_value()
    total2_items, total2_value, rarest2 = player2.get_total_value()
    if total1_value < total2_value:
        print(f"Most valuable player: {player2_name} ({total2_value} gold)")
    else:
        print(f"Most valuable player: {player1_name} ({total1_value} gold)")
    if total1_items < total2_items:
        print(f"Most items: {player2_name} ({total2_items} items)")
    else:
        print(f"Most items: {player1_name} ({total1_items} items)")
    print(f"Rarest items (rare and more): {rarest2.union(rarest1)}")


def main():
    items = [
        {"type": "weapon", "name": "Long sword", "quantity": 1, "value": 150,
         "rarity": "rare"},
        {"type": "consumable", "name": "Potion", "quantity": 5, "value": 15,
         "rarity": "common"},
        {"type": "weapon", "name": "Bow", "quantity": 1, "value": 250,
         "rarity": "very rare"},
        {"type": "armor", "name": "Shield", "quantity": 1, "value": 150,
         "rarity": "uncommon"}
    ]
    try:
        alice = Player("alice")
        bob = Player("bob")
        for item in items:
            alice.add_inventory(item["type"], item["name"], item["quantity"],
                                item["value"], item["rarity"])
            bob.add_inventory(item["type"], item["name"], item["quantity"],
                              item["value"], item["rarity"])
        alice.display_inventory()
        alice.remove_inventory("consumable", "potion", 3)
        alice.display_inventory()
        alice.remove_inventory("consumable", "potion", 3)
        alice.display_inventory()
        alice.add_inventory("consumable", "potion", 2, 15, "common")
        alice.display_inventory()
        bob.display_inventory()
        transfer_inventory(alice, bob, "consumable", "potion", 1)
        alice.display_inventory()
        bob.add_inventory("weapon", "hallebarde", 2, 1500, "rare")
        bob.display_inventory()
        alice.inventory_report()
        compare_inventories(alice, bob)
    except InventoryError as e:
        print(e)


if __name__ == "__main__":
    main()
