from pygame import *
from random import *
mixer.init()
background = transform.scale(image.load("galaxy.jpg"),(2040,1020))
mixer.music.load("space.ogg")
mixer.music.play()
mixer.music.set_volume(1)
WIN_W = 700
WIN_H = 500
FPS = 60
step = 7
size = 100
x5 = 500
x6 = 600
x1 = 350
y1 = 380
x2 = 70
y2 = 70
x3 = 70
y3 = 70
UFOS = 5
WHITE = (255,255,255)
RED = (255, 0,0)
GREEN = (0,255,0)
class GameSprite(sprite.Sprite):
    def __init__(self, img, x, y, w, h):
        super().__init__()
        self.image = transform.scale(
            image.load(img),
            (w, h)
        )
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def draw(self, window):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Bullet(GameSprite):
    def __init__(self, ing, x,y,w,h,speed=2):
        super().__init__(ing, x,y,w,h)
        self.speed = speed
    def update(self):
        if self.rect.y <= 0:
            self.kill()
        self.rect.y -= self.speed

            
class Player(GameSprite):
    def __init__(self, ing, x, y, w, h, speed=step):
        super().__init__(ing, x,y,w,h)
        self.speed = speed
        self.shot = 0
        self.missed = 0
        self.bullets = sprite.Group()

    def update(self, left, right):
        keys_pressed = key.get_pressed()
        if keys_pressed[left] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[right] and self.rect.x < WIN_W - size:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet('bullet.png', self.rect.x + self.rect.width/2,self.rect.y, 20, 40)
        self.bullets.add(bullet)

class Enemy(GameSprite):
    def __init__(self, ing, x,y, w, h, speed):
        super().__init__(ing, x,y,w,h)
        self.speed = randint(1,3)
        self.rect.x = randint(0,WIN_W-self.rect.width)
        self.rect.y = randint(0,40)
        
    def update(self, rocket):
        if self.rect.y >= WIN_H:
            rocket.missed += 1
            self.rect.x = randint(0,WIN_W-self.rect.width)
            self.rect.y = randint(0,40)
        self.rect.y += self.speed

window = display.set_mode((WIN_W, WIN_H))
clock = time.Clock()
display.set_caption("Шутер")

mixer.init()
mixer.music.load('space.ogg')
#mixer.music.play()

fire_sound = mixer.Sound('fire.ogg')

background = GameSprite("galaxy.jpg",0,0,WIN_W, WIN_H)

font.init()
title_font = font.SysFont('arial', 70)
win = title_font.render('Победа!', True,GREEN)
lose = title_font.render('ПРОИГРЫШ', True,RED)

font.init()
label_font = font.SysFont('arial', 20)
count_txt = label_font.render('Счетчик', True,WHITE)
miss_txt = label_font.render('Пропущено', True,WHITE)


#sprite2 = Player('asteroid.png', x2, y2, 70, 70)
ufos = sprite.Group()
for i in range(UFOS):
    enemy = Enemy('ufo.png', 0,0, 100, 60, 0)
    ufos.add(enemy)
rocket = Player('rocket.png', x1, y1, 80, 105)

finish = False
game = True
while game:
    if not finish:
        
        background.draw(window)
        rocket.draw(window)
        #sprite2.draw(window)
        enemy.draw(window)
        ufos.draw(window)
        ufos.update(rocket)
        #sprite2.update(x5, x6)
        rocket.update(K_a,K_d)

        if sprite.spritecollide(
            rocket, ufos, False
        ):
            finish = False

        count = label_font.render(str(rocket.shot), True, WHITE)
        missed = label_font.render(str(rocket.missed), True, WHITE)

        window.blit(count_txt, (10,10))
        window.blit(count, (120,10))
        window.blit(miss_txt, (10,30))
        window.blit(missed, (120,30))

        rocket.bullets.draw(window)
        rocket.bullets.update()

        shots = sprite.groupcollide(
            ufos,rocket.bullets,True,True
        )

        for shot in shots:
            rocket.shot += 1
            enemy = Enemy('ufo.png', 0,0, 100, 60, 0)
            ufos.add(enemy)

        if rocket.missed == 3:
            window.blit(lose,(200,200))
            display.update()
            finish = True

        if rocket.shot == 11:
            window.blit(win,(200,200))
            display.update()
            finish = True
            
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                rocket.fire() 

    display.update()
    clock.tick(FPS)