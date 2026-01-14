import pygame
from sprites import Platform, Tile
from camera import CameraGroup
import sprites
TILESIZE = 64


class Level:
    def __init__(self, level_map, group):
        self.map = level_map
        self.screen = pygame.display.get_surface()
        self.platform_group = group[0]
        self.camera_group = group[1]
        self.tile_group = group[2]
        self.enemy_group = group[3]
        self.platform_list = []

        row_count = 0
        for row in self.map:
            col_count = 0
            for tile in row:

                if tile == 'g':
                    position = (col_count * TILESIZE, row_count * TILESIZE)
                    tile = Tile('grass', position, 'graphics/tiles/Dirt_and_Grass.png', (TILESIZE, TILESIZE),
                                [self.tile_group, self.camera_group])

                if tile == 'x':
                    position = (col_count * TILESIZE, row_count * TILESIZE)
                    tile = Tile('dirt', position, 'graphics/tiles/Dirt.png', (TILESIZE, TILESIZE),
                                [self.tile_group, self.camera_group])

                if tile == 'p':
                    position = (col_count * TILESIZE, row_count * TILESIZE)
                    self.platform = Platform('platform', position, 'graphics/tiles/Branch.png', (96, 25),
                                             [self.platform_group, self.camera_group])
                    self.platform_list.append(self.platform)

                if tile == 's':
                    position = (col_count * TILESIZE, row_count * TILESIZE)
                    self.platform = Platform('slider', position, 'graphics/tiles/Branch.png', (96, 25),
                                             [self.platform_group, self.camera_group])
                    self.platform_list.append(self.platform)

                if tile == 'v':
                    position = (col_count * TILESIZE, row_count * TILESIZE)
                    self.platform = Platform('vine', position, 'graphics/tiles/Vine.png', (64, 64),
                                             [self.platform_group, self.camera_group])
                    self.platform_list.append(self.platform)

                if tile == 'd':
                    position = (col_count * TILESIZE, row_count * TILESIZE)
                    self.platform = Tile('door', position, 'graphics/White_Door.png', (52, 64),
                                         [self.tile_group, self.camera_group])

                if tile == '1':
                    position = (col_count * TILESIZE, row_count * TILESIZE)
                    self.enemy_monkey = sprites.Enemy('PunkMonkey', position, (105, 105),
                                                      [self.enemy_group, self.camera_group])

                col_count += 1
            row_count += 1

    def draw(self):

        for tile in self.tile_group:
            print(tile.rect.top)
            self.screen.blit(tile.image, tile.rect)
