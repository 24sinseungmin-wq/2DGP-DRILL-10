from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
WINGFLAPRATE=0.4    #flaps every 0.4s

class Bird:
    image = None

    def __init__(self, x = 400, y = 300, face_direction=1):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y, self.face_direction = x, y, face_direction
        self.frame=0

    def draw(self):
        Bird.image.clip_composite_draw(((int(self.frame)%13)%5)* 180, int((int(self.frame)%13)/5)*180, 180, 160, 0, '', self.x - 40, self.y - 40, 90, 80)

    def update(self):
        self.frame=(self.frame+WINGFLAPRATE*13*game_framework.frame_time)%13
        self.x += self.face_direction*PIXEL_PER_METER*game_framework.frame_time
        if (self.x>1600-40 and self.face_direction>0) or (self.x<40 and self.face_direction<=0):
            self.face_direction *= -1