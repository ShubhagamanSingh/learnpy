"""Question 1: Turtle module basics.

The turtle module provides a drawing cursor (the turtle) that moves over a
window (the screen).  A drawing normally follows these steps:
1. Import turtle and create a Screen.
2. Create a Turtle object.
3. Configure speed, pen color, fill color, and pen width.
4. Move and turn the turtle with forward(), backward(), left(), and right().
5. Keep the window open with screen.mainloop().

This example draws a filled square and can be run directly.
"""

import turtle


def draw_square(side_length: int = 120) -> None:
    """Draw a filled blue square with the requested side length."""
    screen = turtle.Screen()
    screen.title("Turtle Basics - Square")
    screen.bgcolor("white")

    pen = turtle.Turtle()
    pen.shape("turtle")
    pen.speed(4)
    pen.pensize(3)
    pen.color("navy", "skyblue")

    pen.begin_fill()
    for _ in range(4):
        pen.forward(side_length)
        pen.right(90)
    pen.end_fill()

    pen.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    draw_square()
