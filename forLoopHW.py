import turtle
t = turtle.Turtle()
t.speed(0)

for i in range(60):
    for _ in range(4):
        t.forward(100)
        t.right(90)
    t.right(7)

turtle.done()
