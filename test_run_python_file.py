from functions.run_python_file import run_python_file

if __name__ == "__main__":
    # 1. Running main.py with no args (usage instructions)
    print(run_python_file("calculator", "main.py"))
    print()

    # 2. Running main.py with an expression
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print()

    # 3. Running tests.py
    print(run_python_file("calculator", "tests.py"))
    print()

    # 4. Invalid path (outside working directory)
    print(run_python_file("calculator", "../main.py"))
    print()

    # 5. Nonexistent file
    print(run_python_file("calculator", "nonexistent.py"))
    print()

    # 6. Not a Python file
    print(run_python_file("calculator", "lorem.txt"))
