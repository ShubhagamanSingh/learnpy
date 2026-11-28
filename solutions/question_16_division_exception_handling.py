"""Question 16: Robust interactive division with specific exceptions.

ValueError handles non-numeric input, ZeroDivisionError handles a zero
denominator, and the final Exception branch reports unexpected failures. The
else block prints the result only after successful conversion and division.
"""


def divide_from_input() -> None:
    try:
        first = float(input("Enter the numerator: "))
        second = float(input("Enter the denominator: "))
        result = first / second
    except ValueError:
        print("Invalid input. Please enter numeric values only.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except Exception as error:  # last-resort handler; specific cases come first
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print(f"Result: {result}")
    finally:
        print("Program finished.")


if __name__ == "__main__":
    divide_from_input()
