from functions.write_file import write_file

if __name__ == "__main__":
    # Overwrite lorem.txt
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print()

    # Write into pkg/
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print()

    # Invalid absolute path
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
