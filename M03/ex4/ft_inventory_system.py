import sys


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}

    for arg in sys.argv[1:]:
        parts: list[str] = arg.split(":")
        if len(parts) != 2 or parts[0] == "" or parts[1] == "":
            print(f"Error - invalid parameter '{arg}'")
            continue

        item_name: str = parts[0]
        qty_str: str = parts[1]

        if item_name in inventory.keys():
            print(f"Redundant item '{item_name}' - discarding")
            continue

        try:
            quantity: int = int(qty_str)
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
            continue

        inventory.update({item_name: quantity})

    if len(inventory) == 0:
        print(
            "No valid items provided. Usage: "
            "python3 ft_inventory_system.py <item>:<quantity> ..."
        )
        return

    print(f"Got inventory: {inventory}")
    item_list: list[str] = list(inventory.keys())
    print(f"Item list: {item_list}")

    total_qty: int = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_qty}")

    for item in item_list:
        qty: int = inventory[item]
        pct: float = (
            round((qty / total_qty) * 100, 1) if total_qty > 0 else 0.0
        )
        print(f"Item {item} represents {pct}%")

    most_item: str = item_list[0]
    least_item: str = item_list[0]
    for item in item_list:
        if inventory[item] > inventory[most_item]:
            most_item = item
        if inventory[item] < inventory[least_item]:
            least_item = item

    print(
        f"Item most abundant: {most_item} "
        f"with quantity {inventory[most_item]}"
    )
    print(
        f"Item least abundant: {least_item} "
        f"with quantity {inventory[least_item]}"
    )

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
