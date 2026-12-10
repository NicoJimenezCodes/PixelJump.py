import pygame, random
from settings import *
from tile import Tile
from player import Player
from enemy import Enemy
from end import End
class Level:

    def __init__(self, level_data, surface):

        self.display_surface = surface
        self.tiles = pygame.sprite.Group()
        self.player = pygame.sprite.GroupSingle()
        self.enemies = pygame.sprite.Group()
        self.ending = pygame.sprite.Group()
        self.setup_level(level_data)


        self.world_shift = 0
        #pygame.mixer.music.load("sounds/music/song.mp3")
        #pygame.mixer.music.play(-1)

    def setup_level(self, layout):

        for row_index, row in enumerate(layout):
            for cell_index, cell in enumerate(row):
                x = cell_index * tile_size
                y = row_index * tile_size
                if cell == "x":
                    tile = Tile((x,y),tile_size)
                    self.tiles.add(tile)
                elif cell == "p":
                    player_sprite = Player((x,y))
                    self.player.add(player_sprite)
                elif cell == "e":
                    end = End((x,y), tile_size)
                    self.ending.add(end)

        for i in range (4):
            enemy = Enemy((random.randint(300, screen_width-100), random.randint(0,screen_height)))
            self.enemies.add(enemy)

    def scroll_x(self):
        player = self.player.sprite
        player_x = player.rect.centerx
        direction_x = player.direction.x

        if player_x > (screen_width - (screen_width/4)) and direction_x > 0:
            self.world_shift = -5
            player.speed = 0
        elif player_x < screen_width/4 and direction_x < 0:
            self.world_shift = 5
            player.speed = 0
        else:
            self.world_shift = 0
            player.speed = 8

    def run(self):

        self.tiles.update(self.world_shift)
        self.tiles.draw(self.display_surface)
        self.ending.update(self.world_shift)
        self.ending.draw(self.display_surface)
        self.scroll_x()

        self.player.update(self.tiles, self.ending)
        self.enemies.update()
        self.player.draw(self.display_surface)
        self.enemies.draw(self.display_surface)



        #detect collisions between player and enemy
        collided_with = pygame.sprite.spritecollide(self.player.sprite, self.enemies, True)

        if len(collided_with) > 0:
            self.player.sprite.lives -= 1
            return

