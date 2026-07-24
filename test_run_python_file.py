from functions.run_python_file import run_python_file


def test() -> None:
    result = run_python_file("calculator", "main.py")
    print("Running main in calculator")
    print(result)
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print('Running main in calculator with args "3 + 5"')
    print(result)
    print("")

    result = run_python_file("calculator", "tests.py")
    print("Running test.py in calculator")
    print(result)
    print("")

    result = run_python_file("calculator", "../main.py")
    print("Running ../main.py in calculator")
    print(result)
    print("")

    result = run_python_file("calculator", "nonexistent.py")
    print("Running nonexistent.py in calculator")
    print(result)
    print("")

    result = run_python_file("calculator", "lorem.txt")
    print("Running lorem.txt in calculator")
    print(result)
    print("")


if __name__ == "__main__":
    test()