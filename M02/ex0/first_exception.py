def input_temperature(temp: str) -> int | None:
    try:
        temp_int = int(temp)
        print(f"temperature is now {temp_int}")
        return temp_int
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
        return None


def test_temperature(temp: str) -> None:
    print(f"Input data is '{temp}'")
    input_temperature(temp)


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature("25")
    print()
    test_temperature("abc")
    print()
    print("All tests completed - program didn't crash!")
