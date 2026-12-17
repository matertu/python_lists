import sys
import typing


def main() -> None:
    argc = len(sys.argv)
    print("=== Cyber Archives Recovery ===")
    if argc < 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        file_name: str = sys.argv[1].strip()
        print(f"Accessing file '{file_name}'")
        file: typing.IO[str] | None = None
        try:
            file = open(file_name, "r")
            print("---\n")
            print(f"{file.read()}")
            print("\n---")
        except (
            FileNotFoundError,
            PermissionError,
            OSError,
            UnicodeError,
        ) as e:
            print(f"Error opening file {file_name}: {e}")
            return
        finally:
            if file is not None:
                file.close()
                print(f"File {file_name} closed.")


if __name__ == "__main__":
    main()
