def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 10 / 0
    elif operation_number == 2:
        open("/non/existent/file", "r")
    elif operation_number == 3:
        _ = "Hello!" + 25
    elif operation_number == 4:
        print("Operation completed successfully")
    else:
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for op in range(5):
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
        except (
                ValueError,
                ZeroDivisionError,
                FileNotFoundError,
                TypeError) as e:
            err_name = type(e).__name__
            print(f"Caught {err_name}: {e}")
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
