from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
GRAVITY_CONSTANT=9.81

class Ball:
    image = None

    def __init__(self, x = 400, y = 300, throwing_speed=15,throwing_angle = 45,bounce_times=0):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y = x, y
        self.vx=throwing_speed*math.cos(math.radians(throwing_angle))
        self.vy=throwing_speed*math.sin(math.radians(throwing_angle))
        self.bounce_times = bounce_times

    def draw(self):
        self.image.draw(self.x, self.y)


    def update(self):
        self.vy-=GRAVITY_CONSTANT*game_framework.frame_time

        self.x += self.vx*PIXEL_PER_METER*game_framework.frame_time
        self.y += self.vy*PIXEL_PER_METER*game_framework.frame_time
        if self.y< 60 and self.vy<=0:
            if self.bounce_times > 0:
                self.bounce_times -= 1
                self.vy*=-1
            else:
                game_world.remove_object(self)
        '''
        if (self.x>1600-20 and self.vx>0) or (self.x<0 and self.vx<0):
            if self.bounce_times > 0:
                self.bounce_times -= 1
                self.vx *= -1
            else:
                game_world.remove_object(self)
        '''