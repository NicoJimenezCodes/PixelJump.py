import pygame, sys
from settings import *
from level import Level
from player import *
import time
from pygame.locals import *


clock = pygame.time.Clock()
pygame.init()
pygame.display.set_caption('Pixel Jump')
screen = pygame.display.set_mode((screen_width, screen_height), 0, 32)
level = Level(level_map, screen)

#fonts
font = pygame.font.SysFont(None, 76)
font1 = pygame.font.Font("freesansbold.ttf", 32)

#misc variables
high_scores = []
time = 0
status = 1
alive = True


#menu images
arcade_logo = pygame.image.load("menu/arcadelogo.png")
title_logo = pygame.image.load("menu/main_title.png")
start_game = pygame.image.load("menu/startgamefinal.png")
settings_img = pygame.image.load("menu/settings.png")
exit = pygame.image.load("menu/exit.png")

#high score images 
highscore = pygame.image.load("menu/high_scores/high_score.png")
hs_title = pygame.image.load("menu/high_scores/highscore_title.png")
nohs = pygame.image.load("menu/high_scores/no_hs.png")

#settings / controls images
control = pygame.image.load("menu/keybinds/controls.png")
keybindss = pygame.image.load("menu/keybinds/keybindings_movement.png")
back = pygame.image.load("menu/keybinds/back_key.png")

#game over images
game__over = pygame.image.load("graphics/game_over/gameover.png")
playagain = pygame.image.load("graphics/game_over/play_again.png")
exit_gameover = pygame.image.load("graphics/game_over/exitgameover.png")

#game_images
background_image = pygame.image.load("graphics/background/backgroundclouds.png")


def draw_text(text, font, color, surface, x, y):
    textobj = font.render(text, 1, color)
    textrect = textobj.get_rect()
    textrect.topleft = (x,y)
    surface.blit(textobj, textrect)

click = False

def main_menu():
    global time, status, click
    while True:

        screen.fill("white")
        draw_text('.', font, (0,0,0), screen, 20, 20)

        mx, my = pygame.mouse.get_pos()

        button_1 = pygame.Rect(150, 300, 300, 50)
        button_2 = pygame.Rect(150, 400, 300, 50)
        button_3 = pygame.Rect(200, 500, 200, 50)
        button_4 = pygame.Rect(150, 600, 300, 50)
        if button_1.collidepoint((mx,my)):
            if click:
                status = 2
                return
        if button_2.collidepoint((mx,my)):
            if click:
                high_score()
        if button_3.collidepoint((mx,my)):
            if click:
                settings()
        if button_4.collidepoint((mx,my)):
            if click:
                sys.exit()
        pygame.draw.rect(screen, (255,0,0), button_1)
        pygame.draw.rect(screen, (255, 0, 0), button_2)
        pygame.draw.rect(screen, (255, 0, 0), button_3)
        pygame.draw.rect(screen, (255, 0, 0), button_4)
        screen.blit(arcade_logo, (940,25))
        screen.blit(title_logo, (50,20))
        screen.blit(start_game, (150, 300))
        screen.blit(highscore, (150, 400))
        screen.blit(settings_img, (200, 500))
        screen.blit(exit, (150, 600))

        click = False

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            if event.type == MOUSEBUTTONDOWN:
                if event.button == 1:
                    click= True

        pygame.display.update()
        clock.tick(fps)

def game():
    global time, status
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
        screen.fill("black")
        screen.blit(background_image, (0, 0))

        level.run()


        text_1 = font1.render("time left: " + str(int(120 - (time / 60))), True, (0, 0, 0))
        screen.blit(text_1, (0, 50))

        if time == (120*60):
            status = 3
            return
        #elif Player.lives == 0:
            #status = 3
            return


        pygame.display.update()
        clock.tick(fps)
        time = time + 1
def high_score():
    running = True
    while running:
        screen.fill("white")

        draw_text('high_score', font, (255, 255, 255), screen, 20, 20)

        screen.blit(arcade_logo, (940, 450))
        screen.blit(title_logo, (50, 20))
        screen.blit(hs_title, (500, 20))
        screen.blit(back, (30, 600))


        if len(high_scores) <= 0:
            screen.blit(nohs, (50, 300))
        else:
            if len(high_scores) == 1:
                draw_text('1. ' + high_scores[0], font, (0, 0, 0), screen, 50, 300)
            elif len(high_scores) == 2:
                draw_text('1. ' + high_scores[0], font, (0, 0, 0), screen, 50, 300)
                draw_text('2. ' + high_scores[1], font, (0, 0, 0), screen, 50, 300)
            else:
                draw_text('1. ' + high_scores[0], font, (0, 0, 0), screen, 50, 300)
                draw_text('2. ' + high_scores[1], font, (0, 0, 0), screen, 50, 300)
                draw_text('3. ' + high_scores[2], font, (0, 0, 0), screen, 50, 300)



        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False

        pygame.display.update()
        clock.tick(fps)


def settings():
    running = True
    while running:
        screen.fill("white")

        draw_text('options', font, (255, 255, 255), screen, 20, 20)

        screen.blit(arcade_logo, (940, 450))
        screen.blit(title_logo, (50, 20))
        screen.blit(control, (500, 70))
        screen.blit(keybindss, (20, 250))
        screen.blit(back, (30, 570))

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
        pygame.display.update()
        clock.tick(fps)

if alive == False:
    status = 3

while True:
    if status == 1:
        main_menu()
    elif status == 2:
        game()
    elif status == 3:
        #game_over()
        pass
