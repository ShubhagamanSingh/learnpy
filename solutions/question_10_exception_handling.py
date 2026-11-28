"""Question 10: try, except, else, and finally.

The try block contains operations that might fail. An except block handles a
matching exception. The else block runs only when try completes without an
exception, so it is useful for success-only work. The finally block always
runs, whether the operation succeeded, failed, or returned; it is commonly
used to release resources. Catch specific exceptions before broad ones.
"""


def safe_divide(text_numerator: str, text_denominator: str) -> float | None:
    try:
        numerator = float(text_numerator)
        denominator = float(text_denominator)
        result = numerator / denominator
    except ValueError:
        print("Invalid input: both values must be numbers.")
        return None
    except ZeroDivisionError:
        print("Division by zero is not allowed.")
        return None
    else:
        print(f"Division succeeded: {result}")
        return result
    finally:
        print("Division attempt finished (finally always executes).")


if __name__ == "__main__":
    safe_divide("10", "2")
    safe_divide("10", "0")
    safe_divide("ten", "2")
