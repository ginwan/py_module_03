import sys


def ft_inventory_system() -> None:
    inventory = dict()
    list_item = []

    print("=== Inventory System Analysis ===")
    if len(sys.argv) > 1:
        for i in range(1, len(sys.argv)):
            parts = sys.argv[i].split(':')
            if (len(parts) != 2):
                print(f"Error - invalid parameter {sys.argv[i]}")
            else:
                try:
                    if parts[0] in inventory:
                        print(f"Redundant item '{parts[0]}' - discarding")
                    else:
                        quantity = int(parts[1])
                        inventory.update({parts[0]: quantity})
                        list_item.append(parts[0])
                except ValueError as e:
                    print(f"Quantity error for '{parts[0]}': {e}")

        total = sum(inventory.values())
        print(f"Inventory: {inventory}")
        print(f"List Item: {list_item}")
        print(f"Total quantity of the {len(inventory)} items: "
              f"{total}"
              )

        for i in range(0, len(inventory)):
            item = list(inventory.keys())[i]
            percentage = (list(inventory.values())[i] / total)*100
            print(
                f"Item {item} represents {round(percentage, 1)}%"
                )

        first_item = list(inventory.keys())[0]
        most = inventory[first_item]
        least = inventory[first_item]
        most_item = first_item
        least_item = first_item
        for item in inventory:
            quantity = inventory[item]
            if (quantity > most):
                most = quantity
                most_item = item
            elif (quantity < least):
                least = quantity
                least_item = item
        print(f"Item most abundant: {most_item} with quantity {most}")
        print(f"Item least abundant: {least_item} with quantity {least}")

        inventory.update({'magic_item': 1})
        print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
