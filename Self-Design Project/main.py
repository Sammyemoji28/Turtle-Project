
import turtle

pen = turtle.Turtle()
screen = turtle.Screen()
turtle.colormode(255)
screen.bgcolor(78,159,229)
screen.setup(1500,800)

pen.penup()
pen.goto(-750,-250)
pen.pendown()

def drawRect(color, w, h):
    pen.pencolor(color)
    pen.fillcolor(color)
    pen.begin_fill()
    for i in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)
    pen.end_fill()

drawRect((53,94,59),1500,200)

screen.mainloop()