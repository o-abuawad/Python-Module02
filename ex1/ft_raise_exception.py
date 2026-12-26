def input_temperature(temp_str: str) -> int:
    val = int(temp_str)
    if val < 0:
        raise ValueError(f"{val}°C is too cold for plants (min 0°C)")
    if val > 40:
        raise ValueError(f"{val}°C is too hot for plants (max 40°C)")
    return val


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    for temp in ("25", "abc", "100", "-50"):
        print(f"Input data is '{temp}'")
        try:
            val = input_temperature(temp)
            print(f"Temperature is now {val}°C\n")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
