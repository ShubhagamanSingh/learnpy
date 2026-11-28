"""Question 18: Two concurrent threads print numbers and their squares.

start() schedules each thread independently. The operating system and Python
runtime decide when each thread runs, so output lines may interleave. join()
blocks the main thread until both workers finish. A small delay makes the
interleaving visible; real threading is most useful for I/O-bound waiting.
"""

import threading
import time


def print_numbers() -> None:
    for number in range(1, 11):
        print(f"Number thread: {number}")
        time.sleep(0.05)


def print_squares() -> None:
    for number in range(1, 11):
        print(f"Square thread: {number}^2 = {number**2}")
        time.sleep(0.05)


if __name__ == "__main__":
    number_thread = threading.Thread(target=print_numbers, name="Numbers")
    square_thread = threading.Thread(target=print_squares, name="Squares")

    number_thread.start()
    square_thread.start()
    number_thread.join()
    square_thread.join()
    print("Both threads completed.")
