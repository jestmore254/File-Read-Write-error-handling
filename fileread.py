# File Handling and Exception Handling Assignment

def write_to_file(filename, content):
    """Write content to a file."""
    try:
        with open(filename, "w") as file:
            file.write(content)
        print(f" Successfully written to {filename}")
    except IOError:
        print(" Error: Could not write to the file.")


def append_to_file(filename, content):
    """Append content to an existing file ."""
    try:
        with open(filename, "a") as file:
            file.write("\n" + content)
        print(f" Successfully appended to {filename}")
    except IOError:
        print(" Error: Could not append to the file.")


def read_file(filename):
    """Read and display the content of a file."""
    try:
        with open(filename, "r") as file:
            data = file.read()
            print("\n File Content:")
            print(data)
    except FileNotFoundError:
        print("Error: File not found.")
    except IOError:
        print(" Error: Could not read the file.")


def main():
    filename = "assignment.txt"

    # Step 1: Write initial content to the file
    write_to_file(filename, "Hello, World! This is the first line.")

    # Step 2: Append additional content
    append_to_file(filename, "This is an appended line.")

    # Step 3: Read and display file content
    read_file(filename)

    # Step 4: Demonstrate exception handling for missing file
    print("\n Trying to read a non-existing file...")
    read_file("missing_file.txt")

# Run the program
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f" An unexpected error occurred: {e}")
    finally:
        print("\n Program finished successfully.")

