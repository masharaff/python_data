# demo_read_file_with_function.py

def read_text_file(filename):
    """
    Reads and prints the contents of a plain text file.
    """
    try:
        with open(filename, "r") as file:
            contents = file.read()
            print("Contents of", filename, ":\n")
            print(contents)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


# --- Main program ---
if __name__ == "__main__":
    # Specify the file name
    filename = "file.txt"

    # Call the function
    read_text_file(filename)
