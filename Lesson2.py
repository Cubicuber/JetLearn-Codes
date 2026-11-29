import turtle
Sc = turtle.Screen()
Sc.setup(500, 500)
#bg = input("What background colour? ")
Sc.bgcolor("blue")
t = turtle.Turtle()
t.speed(100)

t.penup()
t.goto(-80, 50)
t.color("white")
t.pendown()
t.write("HAPPY BIRTHDAY", font=("Arial", 20, "bold"))

t.pensize(5)
t.penup()
t.goto(-120, -300)
t.color("black")
t.pendown()
t.goto(-120, -150)

x = 0
t.color("red")
t.begin_fill()
while x < 36:
    t.forward(10)
    t.left(10)
    x += 1
t.end_fill()

t.pensize(5)
t.penup()
t.goto(190, -300)
t.color("black")
t.pendown()
t.goto(190, -150)

x = 0
t.color("red")
t.begin_fill()
while x < 36:
    t.forward(10)
    t.left(10)
    x += 1
t.end_fill()

turtle.done()