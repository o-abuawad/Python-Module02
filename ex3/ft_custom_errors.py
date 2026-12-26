class GardenError(Exception):
    def __init__(self, message: str = "Unknown Garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown Plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown Water error") -> None:
        super().__init__(message)


def check_plant(water: int) -> None:
    if (water < 30):
        try:
            raise PlantError("The plant is wilting!")
        except (PlantError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")


def check_water(val: int) -> None:
    if (val < 30):
        try:
            raise WaterError("Not enough water in the tank!")
        except (WaterError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")


def check_garden(a: int, b: int) -> None:
    if (a < 30):
        try:
            raise PlantError("The plant is wilting!")
        except (GardenError) as e:
            print(f"Caught GardenError: {e}")
    if (b < 30):
        try:
            raise WaterError("Not enough water in the tank!")
        except (GardenError) as e:
            print(f"Caught GardenError: {e}")


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing WaterError...")
    check_water(10)
    print("\n")
    print("Testing PlantError...")
    check_plant(10)
    print("\n")
    print("Testing catching all garden errors...")
    check_garden(10, 10)
    print("\nAll custom error types work correctly!")


if __name__ == '__main__':
    main()
