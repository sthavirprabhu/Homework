import turtle
t = turtle.Turtle()
t.speed(0)

sizes = [120,120,120,120]
sides = [3,4,5,6]

for n in sides:
    angle = 360/n
    for _ in range(n):
        t.forward(120)
        t.left(angle)

    t.penup()
    t.goto(0,0)
    t.setheading(0)
    t.pendown()

turtle.done()