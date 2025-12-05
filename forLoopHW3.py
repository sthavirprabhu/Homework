import turtle
t = turtle.Turtle()
t.speed(0)

for i in range(36):
    for _ in range(3):
        t.forward(80)
        t.left(120)
    t.left(10)

turtle.done()
