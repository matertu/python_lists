class GardenError(Exception):
    def __init__(self, message: str = "Unknown Garden Error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown Plant Error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown Water Error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system(garden: list[str]) -> None:
    print("Opening watering system")
    try:
        for plant in garden:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. Ending tests and returning to main")
    finally:
        print("Closing watering system")


def main() -> None:
    print("=== Garden Watering System ===")
    print()

    try:
        print("Testing valid plants...")
        valid_plants: list[str] = ["Tomato", "Lettuce", "Carrots"]
        test_watering_system(valid_plants)
        print()

        print("Testing invalid plants...")
        invalid_plants: list[str] = ["Tomato", "lettuce"]
        test_watering_system(invalid_plants)
        print()
    except GardenError as e:
        print(f"Caught unhandled GardenError in main: {e}")
    finally:
        print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
