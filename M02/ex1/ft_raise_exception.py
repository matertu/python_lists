def input_temperature(temp: str) -> int | None:
    try:
        temp_int = int(temp)
        if temp_int < 0:
            raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
        if temp_int > 40:
            raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")
        print(f"temperature is now {temp_int}")
        return temp_int
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
        return None


def test_temperature(temp: str) -> None:
    print(f"Input data is '{temp}'")
    input_temperature(temp)
    print()


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    print("All tests completed - program didn't crash!")
