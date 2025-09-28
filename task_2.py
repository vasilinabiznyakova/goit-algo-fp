import turtle


def draw_tree(t, length, level, angle=45.0, scale=0.72):
    if level == 0 or length < 1:
        return

    t.forward(length)

    t.right(angle)
    draw_tree(t, length * scale, level - 1, angle, scale)

    t.left(2 * angle)
    draw_tree(t, length * scale, level - 1, angle, scale)

    t.right(angle)
    t.backward(length)


def main():
    try:
        level = int(input("Вкажіть рівень рекурсії (0–15, типово 10): ") or 10)
    except ValueError:
        level = 10
    level = max(0, min(level, 15))

    screen = turtle.Screen()
    screen.title(f"Дерево Піфагора — рівень {level}")
    screen.setup(width=900, height=700)
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.goto(0, -300)
    t.setheading(90)
    t.pendown()

    draw_tree(t, 140, level, angle=45.0, scale=0.72)

    turtle.done()


if __name__ == "__main__":
    main()
