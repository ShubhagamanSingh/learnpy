"""Question 11: Draw a square, triangle, circle, and star in different colors."""

import turtle


def move_to(pen: turtle.Turtle, x: float, y: float) -> None:
    pen.penup()
    pen.goto(x, y)
    pen.pendown()


def polygon(pen: turtle.Turtle, sides: int, length: float) -> None:
    for _ in range(sides):
        pen.forward(length)
        pen.right(360 / sides)


def star(pen: turtle.Turtle, length: float) -> None:
    for _ in range(5):
        pen.forward(length)
        pen.right(144)


def draw_shapes() -> None:
    screen = turtle.Screen()
    screen.title("Four Turtle Shapes")
    screen.setup(800, 600)

    pen = turtle.Turtle()
    pen.speed(6)
    pen.pensize(3)

    move_to(pen, -300, 160)
    pen.color("blue")
    polygon(pen, 4, 120)

    move_to(pen, 100, 160)
    pen.color("green")
    polygon(pen, 3, 140)

    move_to(pen, -240, -180)
    pen.color("purple")
    pen.circle(70)

    move_to(pen, 100, -80)
    pen.color("red")
    star(pen, 150)

    pen.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    draw_shapes()
