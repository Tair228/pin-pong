import pygame 
from random import choice
import os
import sys
screen_rect = pygame.Rect(0, 0, 700, 500)
SCORE_L = 0   
SCORE_R = 0

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)
class Sprite(pygame.sprite.Sprite):
    def __init__(self, file_name, x, y, width, height):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(resource_path(file_name)), (width, height))
        self.rect = self.image.get_rect(topleft=(x, y))
class Ball(Sprite):
    def __init__(self):
        super().__init__("ball.png", 350, 250, 70, 70)
        self.speed_x = 10
        self.speed_y = 10
    def update(self, board_L, board_R):
        if self.rect.left >= screen_rect.right:
            global SCORE_L
            SCORE_L += 1
            return self.respawn()
            
            
        elif self.rect.right <= screen_rect.left:
            global SCORE_R
            SCORE_R += 1
            return self.respawn()
            
        if screen_rect.top >= self.rect.top or screen_rect.bottom <= self.rect.bottom:
            self.speed_y *= -1
        for board in (board_L, board_R):
            if board.rect.colliderect(self.rect):
                if isinstance(board, Board_L):
                    if self.rect.centerx > board.rect.centerx:
                        self.speed_x = abs(self.speed_x)
                        break
                elif isinstance(board, Board_R):
                    if self.rect.centerx < board.rect.centerx:
                        self.speed_x = -1 * abs(self.speed_x)
                        break
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
    def respawn(self):
        self.rect.center = screen_rect.center
        self.speed_x = choice([-1, 1]) * abs(self.speed_x)
        self.speed_y = choice([-1, 1]) * abs(self.speed_y)
class Board_L(Sprite):
    def __init__(self,speed=12):
        super().__init__("platform.png", 20, 100, 30, 80)
        self.speed = speed
    def update(self, *args):
        super().update()

        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_s] and screen_rect.bottom > self.rect.bottom:
            self.rect.y += self.speed
        if key_pressed[pygame.K_w] and screen_rect.top < self.rect.top:
            self.rect.y -= self.speed

class Board_R(Sprite):
    def __init__(self,speed=12):
        super().__init__("platform.png", 650, 300, 30, 80)
        self.speed = speed
    def update(self, *args):
        super().update()

        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_DOWN] and screen_rect.bottom > self.rect.bottom:
            self.rect.y += self.speed
        if key_pressed[pygame.K_UP] and screen_rect.top < self.rect.top:
            self.rect.y -= self.speed
BACKGROUND_COLOR = (0, 220, 220)
BLACK = (0, 0 , 0)
class Label(pygame.sprite.Sprite):
    def __init__(self, x, y, text, font, text_color=BLACK):
        super().__init__()
        self.image = font.render(text, True, text_color)
        self.rect = self.image.get_rect(center=(x, y))
        self.font = font
        self.text_color = text_color
    def set_text(self, new_text):
        self.image = self.font.render(new_text, True, self.text_color)
        self.rect = self.image.get_rect(center=(self.rect.centerx, self.rect.centery))

class Label_L(Label):
    last_score = -1
    def update(self, *args):
        if SCORE_L != self.last_score:
            self.set_text(str(SCORE_L))
            self.last_score = SCORE_L

class Label_R(Label):
    last_score = -1
    def update(self, *args):
        if SCORE_R != self.last_score:
            self.set_text(str(SCORE_R))
            self.last_score = SCORE_R
def main ():
    pygame.init()
    FPS = 60
    screen = pygame.display.set_mode(screen_rect.size)
    ball = Ball()
    board_L = Board_L()
    board_R = Board_R()
    pygame.mixer.init()
    pygame.mixer.music.load(resource_path('magic-ball.mp3'))
    pygame.mixer.music.set_volume(0.2)
    pygame.mixer.music.play(-1)
    pygame.font.init()
    main_font = pygame.font.SysFont('candara', 60)
    bonus_font = pygame.font.SysFont('candara', 30)
    label_R = Label_R(670,20, str(SCORE_R), main_font)
    label_L = Label_L(20,20, str(SCORE_L), main_font)
    you_win_R = main_font.render('YOU WON_R', True,(255, 255, 255))
    you_win_L = main_font.render('YOU WON_L', True,(255, 255, 255))
    clock = pygame.time.Clock()  # счетчик кадров в секунду
    
    all_sprites = pygame.sprite.Group(ball, board_L, board_R, label_L, label_R)
    game = True
    finish = False
    while game:
        for event in pygame.event.get():  # а что произошло?
            if event.type == pygame.QUIT:
                game = False
        if not finish:
            all_sprites.update(board_L, board_R)
 
            screen.fill((20, 163, 224))

            all_sprites.draw(screen)
            if SCORE_L >= 10:
                screen.blit(you_win_L, (200, 200))
                finish = True
            if SCORE_R >= 10:
                screen.blit(you_win_R, (200, 200))
                finish = True
        pygame.display.flip()  # pygame.display.update()
        clock.tick(FPS)  # обновляемся не чаще чем FPS
if __name__ == '__main__':
    main()
    pygame.quit()