import pygame, sys
from settings import gravity
from support import import_folder
from settings import *
from end import *
from end import End
import time
from pygame.locals import *




class Player(pygame.sprite.Sprite):

    def __init__(self, pos):
        super().__init__()
        #Graphics
        self.animations = {}
        self.import_character_assets()
        self.frame_index = 0
        self.animation_speed = 0.05
        self.font = pygame.font.Font("freesansbold.ttf", 32)
        # game over / you win images
        self.arcade_logo = pygame.image.load("menu/arcadelogo.png")
        self.game__over = pygame.image.load("graphics/game_over/gameover.png")
        self.playagain = pygame.image.load("graphics/game_over/play_again.png")
        self.exit_gameover = pygame.image.load("graphics/game_over/exitgameover.png")
        self.back = pygame.image.load("menu/keybinds/back_key.png")
        self.winn = pygame.image.load("graphics/game_over/win_game.png")

        self.image = self.animations["idle"][self.frame_index]
        self.rect = self.image.get_rect(topleft=pos)
        self.direction = pygame.math.Vector2(0,0)
        self.speed = 1
        self.jump_speed = -20
        self.status = "idle"
        self.lives = 3

    def game_over(self):
        clock = pygame.time.Clock()
        pygame.init()
        pygame.display.set_caption('Pixel Jump')
        screen = pygame.display.set_mode((screen_width, screen_height), 0, 32)

        running = True
        while running:
            screen = pygame.display.get_surface()
            screen.fill("white")

            screen.blit(self.arcade_logo, (940, 20))
            screen.blit(self.game__over, (100, 100))
            screen.blit(self.back, (100, 550))
            screen.blit(self.exit_gameover, (800, 550))

            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        pygame.quit()
                        sys.exit()
            pygame.display.update()
            clock.tick(fps)

    def you_win(self):
        clock = pygame.time.Clock()
        pygame.init()
        pygame.display.set_caption('Pixel Jump')
        screen = pygame.display.set_mode((screen_width, screen_height), 0, 32)

        running = True
        while running:
            screen = pygame.display.get_surface()
            screen.fill("white")

            screen.blit(self.arcade_logo, (940, 20))
            screen.blit(self.winn, (300, 200))
            screen.blit(self.back, (100, 550))
            screen.blit(self.exit_gameover, (800, 550))


            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        pygame.quit()
                        sys.exit()
            pygame.display.update()
            clock.tick(fps)

    def animate(self):
        animation = self.animations[self.status]

        self.frame_index += self.animation_speed
        if self.frame_index >= len(animation):
            self.frame_index = 0

        self.image = animation[int(self.frame_index)]

    def import_character_assets(self):
        character_path = "graphics/player/"

        self.animations = {"idle":[], "run":[], "jump":[]}

        for animation in self.animations.keys():
            full_path = character_path + animation
            self.animations[animation] = import_folder(full_path)
    def get_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT]:
            self.direction.x = 1
        elif keys[pygame.K_LEFT]:
            self.direction.x = -1
        else:
            self.direction.x=0
        if keys[pygame.K_UP]:
            self.jump()

    def get_status(self):
        if self.direction.y != 0:
            self.status = "jump"
        else:
            if self.direction.x == 0:
                self.status = "idle"
            else:
                self.status = "run"

    def jump(self):
        if self.status != "jump":
            self.direction.y = self.jump_speed

            # sounds
            self.jump_sound = pygame.mixer.Sound("sounds/effects/jump.mp3")

    def horizontal_movement_collision(self, tiles, ending):
        self.rect.x += self.direction.x * self.speed

        for tile in tiles.sprites():
            if tile.rect.colliderect(self.rect):
                if self.direction.x < 0:
                    self.rect.left=tile.rect.right
                elif self.direction.x > 0:
                    self.rect.right=tile.rect.left

        for end in ending.sprites():
            if end.rect.colliderect(self.rect):
                self.you_win()

    def vertical_movement_collision(self, tiles):
        self.apply_gravity()

        for tile in tiles.sprites():
            if tile.rect.colliderect(self.rect):
                if self.direction.y > 0:
                    self.rect.bottom = tile.rect.top
                    self.direction.y = 0
                    self.status = "idle"
                if self.direction.y < 0:
                    self.rect.top = tile.rect.bottom
                    self.direction.y = 0



    def apply_gravity(self):
        self.direction.y += gravity
        self.rect.y += self.direction.y

    """def lives(self, live = 3):
        self.live = live
        #return int(live)
        if self.lose_life():
            self.live = self.live - 1
        return int(live)"""


    def check_bottom(self):
        pos = self.rect.y
        if pos >= screen_height:
            self.rect.x = 350
            self.rect.y= 0
            self.lives -= 1
        else:
            pass
        if self.lives == 0:
            self.game_over()

    def display_time_and_lives(self):
        screen = pygame.display.get_surface()
        lives_text = self.font.render(f'Lives: {self.lives}', True, (0, 0, 0))
        screen.blit(lives_text, (0,0))

    def update(self, tiles, ending):
        self.get_input()
        self.horizontal_movement_collision(tiles, ending)
        self.vertical_movement_collision(tiles)
        self.display_time_and_lives()
        #self.lose_life()
        self.get_status()
        self.animate()
        self.check_bottom()
