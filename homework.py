import pgzrun
from random import randint

TITLE="Flappy Ball Game 2.0"
WIDTH=500
HEIGHT=500

R=(0,255)
G=(0,255)
B=(0,255)

color=(R,G,B)

GRAVITY= 2000.0

class Ball:
    def __init__(self,initial_x,initial_y,radius,bounce,color):
        self.x=initial_x
        self.y=initial_y
        self.vx=200
        self.vy=0
        self.radius=radius
        self.bounce=bounce
        self.color=color
        
    
    def draw_circle(self):
        pos=(self.x,self.y)
        screen.draw.filled_circle(pos,self.radius,self.bounce,self.color)

ball=Ball(50,50,40,0.7,color=(255,192,203))

ball1=Ball(200,200,70,0.3,color=(83,195,189))

ball2=Ball(300,300,20,0.5,color=(144,238,144))

balls = [ball, ball1, ball2]


def draw():
    screen.clear()
    screen.fill("white")
    ball.draw_circle()
    ball1.draw_circle()
    ball2.draw_circle()
    


def update(dt):
    for b in balls:
        uy=b.vy
        #v= u + (a*t)
        b.vy=b.vy+ (GRAVITY*dt)
        #s=(u+v)/2*t
        b.y+=(uy+b.vy)*0.5*dt

        if b.y>HEIGHT:
            b.y=HEIGHT-b.radius
            b.vy=-b.vy*b.bounce
        
        b.x+=b.vx*dt

        if b.x>WIDTH-b.radius or b.x<b.radius:
            b.vx=-b.vx

def on_key_down(key):
    if key == keys.UP:
        for b in balls:
            b.vy=-350
        


pgzrun.go()
