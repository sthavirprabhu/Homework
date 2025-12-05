import turtle
t = turtle.Turtle()
t.speed(0)

length = 5
for i in range(200):
    t.forward(length)
    t.right(144)
    length += 2

turtle.done()
