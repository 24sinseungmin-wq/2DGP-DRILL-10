from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
WINGFLAPRATE=1

class Bird:
    image = None

    def __init__(self, x = 400, y = 300, face_direction=1):
        if Bird.image == None:
            Bird.image = load_image('bird_animationtmp.png')
        self.x, self.y, self.face_direction = x, y, face_direction
        self.frame=0
        self.framedetection=0

    def draw(self):
        framex=int(self.frame%5)
        framey=int((self.frame/5)%3)
        Bird.image.clip_composite_draw(framex* 183, 338-framey*168, 180, 160, 0, '', self.x - 40, self.y - 40, 90, 80)

    def update(self):
        self.frame=(self.frame+WINGFLAPRATE*14*game_framework.frame_time)%14
        if int(self.framedetection) != int(self.frame):
            print(f'{int(self.frame % 5)},{int(self.frame / 5)}')
            self.framedetection = self.frame

        self.x += self.face_direction*PIXEL_PER_METER*game_framework.frame_time
        if (self.x>1600-40 and self.face_direction>0) or (self.x<40 and self.face_direction<=0):
            self.face_direction *= -1