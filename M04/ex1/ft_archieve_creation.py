import sys
import typing

def show_content(content: str) -> None:
    print("---\n")
    print(f"{content}")
    print("\n---")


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
            content: str = file.read()
            show_content(content)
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

        print()
        print("Transform data:")
        new_content: str = ""
        for line in content.splitlines():
            new_content += line + "#\n"
        show_content(new_content)
        new_filename: str = input("Enter new file name (or empty): ")
        if not new_filename:
            print("Not saving data.")
        else:
            try:
                print(f"Saving data to {new_filename}")
                new_file = open(new_filename, "w")
                new_file.wirite(new_content)
                print(f"Data saved in file {new_filename}.")
            except (
                        OSError,
                        UnicodeError,
                    ) as e:
                print(f"Error creating file {new_file}: {e}")
                return
            finally:
                new_file.close()

if __name__ == "__main__":
    main()
