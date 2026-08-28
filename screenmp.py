import turtle as t

class audiointerface:
    def __init__(self):
        self.v = t.Screen()
        self.w = t.Turtle()

    def screensetup(self):
        self.v.setup(1.0,1.0)
        self.v.bgcolor("#FFF0F5")
        self.v.title("SPATIAL MATRICES 0.1")

    def goto(self,x,y):
        self.w.penup()
        self.w.goto(x,y)
        self.w.pendown()

    def write(self,lst = []):
        self.w.hideturtle()
        self.goto(0,50)
        self.w.write(f"SONG NAME : {lst}",align = "center",font =(("Book Antiqua"),18,"bold"))

ui = audiointerface()