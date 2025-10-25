from turtle import *
class Sprite(Turtle):
    def __init__ (self, x, y, step=10, shape='circle', color='orange'):
        super().__init__()
        self.penup()
        self.speed(0)
        self.goto(x, y)
        self.color(color)
        self.shape(shape)
        self.step = step
    def is_collide(self, sprite):
        dist = self.distance(sprite.xcor(), sprite.ycor())
        if dist < 30:
            return True 
        else:
            return False
    def set_move(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.goto(x_start, y_start)
        self.setheading(self.towards(x_end, y_end))
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step:
            self.set_move(self.x_end, self.y_end, self.x_start, self.y_start)

    



    def move_up(self):
        self.goto(self.xcor(), self.ycor()+self.step)
    def move_down(self):
        self.goto(self.xcor(), self.ycor()-self.step)
    def move_left(self):
        self.goto(self.xcor()-self.step, self.ycor())
    def move_right(self):
        self.goto(self.xcor()+self.step, self.ycor())
    
player = Sprite(0, -100)
enemy1 = Sprite(-200, 0, 30, 'square', 'red')
enemy1.set_move(-200, 0, 200, 0)
enemy2 = Sprite(200, 70, 45, 'square', 'red')
enemy2.set_move(200, 70, -200, 70)
goal = Sprite(0, 120, 500, 'triangle', 'green')






scr = player.getscreen()
scr.listen()
scr.onkey(player.move_up, 'W')
scr.onkey(player.move_down,'S')
scr.onkey(player.move_left, 'A')
scr.onkey(player.move_right, 'D')




total_score = 0
while total_score < 3:
    enemy1.make_step()
    enemy2.make_step()

    if player.is_collide(goal):
        total_score += 1
        player.goto(0, -100)
    
    if player.is_collide(enemy1) or player.is_collide(enemy2):
        goal.hideturtle()
        enemy1.hideturtle()
        enemy2.hideturtle()
        player.hideturtle()
        break
if total_score == 3:
    goal.hideturtle()
    enemy1.hideturtle()
    enemy2.hideturtle()
    player.hideturtle()











