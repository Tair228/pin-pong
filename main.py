import pygame 
screen_rect = pygame.Rect(0, 0, 700, 500)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, file_name, x, y, width, height):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(file_name), (width, height))
        self.rect = self.image.get_rect(topleft=(x, y))
class Ball(Sprite):
    def __init__(self):
        super().__init__("istockphoto-484188678-612x612-no-bg-HD (carve.photos) (1).png", 350, 250, 70, 70)
        self.speed_x = 10
        self.speed_y = 10
    def update(self, board_L, board_R):
        super().update()

        if screen_rect.top >= self.rect.top or screen_rect.bottom <= self.rect.bottom:
            self.speed_y *= -1
        if board_L.rect.colliderect(self.rect) or board_R.rect.colliderect(self.rect):
            self.speed_x *= -1
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

class Board_L(Sprite):
    def __init__(self,speed=12):
        super().__init__("platform.png", 20, 100, 30, 80)
        self.speed = speed
class Board_R(Sprite):
    def __init__(self,speed=12):
        super().__init__("platform.png", 650, 300, 30, 80)
        self.speed = speed


def main ():
    pygame.init()
    FPS = 60
    screen = pygame.display.set_mode(screen_rect.size)
    ball = Ball()
    board_L = Board_L()
    board_R = Board_R()
    pygame.mixer.init()
    #pygame.mixer.music.load('space.ogg')
    #pygame.mixer.music.set_volume(0.5)
    #pygame.mixer.music.play(-1)
    pygame.font.init()
    main_font = pygame.font.SysFont('candara', 60)
    bonus_font = pygame.font.SysFont('candara', 30)
    #you_win = main_font.render('YOU WON', True,(255, 255, 255))
    clock = pygame.time.Clock()  # счетчик кадров в секунду
    #fon = pygame.transform.scale(pygame.image.load('galaxy.jpg'), (SCREENRECT.width, SCREENRECT.height))
    all_sprites = pygame.sprite.Group(ball, board_L, board_R)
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
        pygame.display.flip()  # pygame.display.update()
        clock.tick(FPS)  # обновляемся не чаще чем FPS
if __name__ == '__main__':
    main()
    pygame.quit()