import sys
import typing


def show_content(content: str) -> None:
    print("---")
    if content.endswith("\n"):
        print(content, end="")
    else:
        print(content)
    print("---")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: ft_stream_management.py <file>")
        return

    file_name: str = sys.argv[1].strip()
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{file_name}'")

    file: typing.IO[str] | None = None
    content: str = ""
    try:
        file = open(file_name, "r")
        content = file.read()
        show_content(content)
    except (OSError, UnicodeError) as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file_name}': {e}\n")
        sys.stderr.flush()
        return
    finally:
        if file is not None:
            file.close()
            print(f"File '{file_name}' closed.")

    print()
    print("Transform data:")
    new_content: str = "".join(f"{line}#\n" for line in content.splitlines())
    show_content(new_content)

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_filename: str = sys.stdin.readline().strip()

    if not new_filename:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    new_file: typing.IO[str] | None = None
    try:
        new_file = open(new_filename, "w")
        new_file.write(new_content)
        print(f"Data saved in file '{new_filename}'.")
    except (OSError, UnicodeError) as e:
        sys.stderr.write(
            f"[STDERR] Error opening file '{new_filename}': {e}\n"
        )
        sys.stderr.flush()
        print("Data not saved.")
    finally:
        if new_file is not None:
            new_file.close()


if __name__ == "__main__":
    main()
