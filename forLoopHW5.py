import turtle
t = turtle.Turtle()
t.speed(0)

def koch(size, depth):
    if depth == 0:
        t.forward(size)
    else:
        for a in [60,-120,60,0]:
            koch(size/3, depth-1)
            t.left(a)

t.penup()
t.goto(-150,50)
t.pendown()

for _ in range(3):
    koch(300,3)
    t.right(120)

turtle.done()