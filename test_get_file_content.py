from functions.get_file_content import get_file_content

if __name__ == "__main__":
    # Test lorem.txt truncation
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")
    print()

    # Smaller file tests
    print("main.py content:")
    print(get_file_content("calculator", "main.py"))
    print()

    print("pkg/calculator.py content:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    # Error cases
    print('"/bin/cat" error:')
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print('"pkg/does_not_exist.py" error:')
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
