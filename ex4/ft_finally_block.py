class PlantError(Exception):
    def __init__(self, message: str = "Unknown Plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: list[str]) -> None:
    print("Opening watering system")
    try:
        for p in plant_name:
            if p == p.capitalize():
                print(f"Watering {p}: [OK]")
            else:
                raise PlantError(f"Invalid plant name to water: '{p}'")
    except PlantError as e:
        print(f"Caught {e.__class__.__name__} {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system\n")
        print("Cleanup always happens, even with errors!")


if __name__ == '__main__':
    s = ["Tomato", "Lettuce", "Carrots", "tomato"]
    print("=== Garden Watering System ===\n")
    water_plant(s)
