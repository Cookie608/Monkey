import pygame
from sys import exit
from player import Player, Cursor
import sprites
from level import Level
import maps
import icons
import data
import camera

SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720
FPS = 60


class Game:
    def __init__(self):

        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('Monkey')
        self.clock = pygame.time.Clock()
        self.level_progression = 0
        self.cursor = Cursor()

        # Groups
        self.player_group = pygame.sprite.Group()
        self.npc_group = pygame.sprite.Group()
        self.enemy_group = pygame.sprite.Group()
        self.tile_group = pygame.sprite.Group()
        self.platform_group = pygame.sprite.Group()
        self.item_group = pygame.sprite.Group()
        self.icon_group = pygame.sprite.Group()
        self.camera_group = camera.CameraGroup()

        # Start Screen
        self.title = icons.Text('Monkey', 150, (320, 50), (0, 0, 0))
        self.play = icons.Text('Play', 90, (320, 250), (0, 0, 0))
        self.tutorial = icons.Text('Turtorial', 90, (320, 400), (0, 0, 0))

        # Select Level
        self.level_select = icons.Text('Select Level', 100, (SCREEN_WIDTH / 4, 50), (0, 0, 0))
        self.back_arrow = self.one_button = icons.Icon('graphics/icons/buttons/back_button.png', ['button', 'back'],
                                                       (90, 60), (0, 0),
                                                       self.icon_group)
        self.highlight = icons.Icon('graphics/icons/buttons/highlight.png', 'button_highlight', (150, 150), (150, 250),
                                    self.icon_group)

        self.one_button = icons.Icon('graphics/icons/buttons/One.png', ['button', 'one'], (150, 150), (150, 250),
                                     self.icon_group)
        self.two_button = icons.Icon('graphics/icons/buttons/Two.png', ['button', 'two'], (150, 150), (350, 250),
                                     self.icon_group)
        self.three_button = icons.Icon('graphics/icons/buttons/Three.png', ['button', 'three'], (150, 150), (550, 250),
                                       self.icon_group)
        self.four_button = icons.Icon('graphics/icons/buttons/Four.png', ['button', 'four'], (150, 150), (750, 250),
                                      self.icon_group)
        self.five_button = icons.Icon('graphics/icons/buttons/Five.png', ['button', 'five'], (150, 150), (950, 250),
                                      self.icon_group)
        self.six_button = icons.Icon('graphics/icons/buttons/Six.png', ['button', 'three'], (150, 150), (150, 500),
                                     self.icon_group)
        self.seven_button = icons.Icon('graphics/icons/buttons/Seven.png', ['button', 'three'], (150, 150), (350, 500),
                                       self.icon_group)
        self.eight_button = icons.Icon('graphics/icons/buttons/Eight.png', ['button', 'three'], (150, 150), (550, 500),
                                       self.icon_group)
        self.nine_button = icons.Icon('graphics/icons/buttons/Nine.png', ['button', 'three'], (150, 150), (750, 500),
                                      self.icon_group)
        self.ten_button = icons.Icon('graphics/icons/buttons/Ten.png', ['button', 'three'], (150, 150), (950, 500),
                                     self.icon_group)

        # Level and Sky
        self.level = None
        self.level_active = False
        self.select_screen = True
        self.start_screen = False
        self.banana_data = data.BananaCount()

        # Icons
        self.heart_icon = icons.Icon('graphics/icons/Heart.png', "Heart Icon", (20, 20), (80, 5),
                                     self.icon_group)
        self.heart_icon = icons.Icon('graphics/icons/Heart.png', "Heart Icon", (20, 20), (105, 5),
                                     self.icon_group)
        self.heart_icon = icons.Icon('graphics/icons/Heart.png', "Heart Icon", (20, 20), (130, 5),
                                     self.icon_group)

        self.banana_icon = icons.Icon('graphics/icons/Banana_Icon.png', "Banana Icon", (40, 40), (5, 30),
                                      [self.icon_group])
        self.bag_icon = icons.Icon('graphics/icons/Bag_Stick_Icon.png', "Bag Icon", (60, 60), (2, 80),
                                   [self.icon_group])

        # Text
        self.health_text = icons.Text('Health:', 20, (5, 5), (255, 0, 0))

        # Player

        self.player = Player((500, 1050), (100, 100), [self.player_group, self.camera_group])
        self.inventory = data.Inventory()

        # NPCS
        # self.michael = sprites.NPC('Michael', (650, 520), (100, 100), [self.npc_group, self.camera_group])
        # self.jack = sprites.NPC('Jack', (900, 520), (100, 100), [self.npc_group])

        # Enemies

        self.enemy_collision = False

        # Items
        self.banana = sprites.Collectibles('Banana', (45, 45), (380, 150),
                                           [self.item_group, self.camera_group])

        self.banana = sprites.Collectibles('Banana', (45, 45), (900, 720),
                                           [self.item_group, self.camera_group])

        self.banana = sprites.Collectibles('Banana', (45, 45), (1800, 850),
                                           [self.item_group, self.camera_group])

        self.key_pressed = ''

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        self.key_pressed = 'enter'
                        self.cursor.input('enter')
                    if event.key == pygame.K_RIGHT:
                        self.cursor.input('right_arrow')
                    if event.key == pygame.K_LEFT:
                        self.cursor.input('left_arrow')
                    if event.key == pygame.K_UP:
                        self.cursor.input('up_arrow')
                    if event.key == pygame.K_DOWN:
                        self.cursor.input('down_arrow')
                    if event.key == pygame.K_e:
                        pass
                else:
                    self.key_pressed = ''

            if self.level_active:
                self.camera_group.custom_draw(self.player)
                self.camera_group.update()

                # Icons
                # self.icon_group.draw(self.screen)
                self.icon_group.update()
                for icon in self.icon_group:
                    if icon.name[0] != 'button' and icon.name != 'arrow' and icon.name != 'button_highlight':
                        self.screen.blit(icon.image, icon.rect)

                # Inventory
                self.inventory.draw_inventory()

                # Text
                self.screen.blit(self.health_text.text_surface(), self.health_text.text_rect())
                self.banana_count = icons.Text(f'{self.banana_data.level_banana_count}', 20, (50, 40), (0, 0, 0))
                self.screen.blit(self.banana_count.text_surface(), self.banana_count.text_rect())

                qlist = []
                # Platform Collisions
                for platform in self.platform_group:

                    if platform.type == 'vine' and pygame.sprite.collide_rect(self.player, platform):
                        platform.vine(self.player)

                    if pygame.sprite.collide_rect(self.player, platform):
                        qlist.append(True)
                        self.player.collision(platform, True, qlist)
                    else:

                        qlist.append(False)
                        self.player.collision(platform, False, qlist)
                        platform.slide()

                # NPC Collisions
                for npc in self.npc_group:
                    if pygame.sprite.collide_rect(self.player, npc) and self.enemy_collision == False:
                        npc.talk(True, self.player)
                    else:
                        npc.talk(False, self.player)

                # Enemy collisions
                for sprite in self.enemy_group:

                    if self.player.rect.right >= sprite.rect.left - 70 and self.player.rect.left <= sprite.rect.right + 70:
                        self.enemy_collision = True
                        if self.player.rect.bottom == sprite.rect.bottom:
                            sprite.attack(True, self.player)
                            self.player.battle(True)

                    else:
                        self.enemy_collision = False
                        sprite.attack(False, self.player)
                        self.player.battle(False)

                # Item Collisions
                got_item = pygame.sprite.spritecollide(self.player, self.item_group, True)
                if got_item:
                    if got_item[0].name == 'Banana':
                        self.banana_data.add_bananas()
                    else:
                        self.inventory.get_item(got_item[0])

                # Door Collisiond
                for tile in self.tile_group:

                    if pygame.sprite.collide_rect(self.player, tile) and tile.type == 'door':
                        # Puts player back in starting position for the next level chosen
                        self.player.rect.x = 450
                        self.player.rect.y = 988

                        self.level_active = False
                        self.level_progression += 1

                        # Deletes all sprites from level so it does not overlap with next level chosen
                        self.tile_group.empty()
                        self.platform_group.empty()
                        for sprite in self.camera_group:
                            if sprite != self.player:
                                sprite.kill()




            elif self.select_screen:
                self.screen.fill((66, 227, 221))
                self.screen.blit(self.level_select.text_surface(), self.level_select.text_rect())

                for icon in self.icon_group:

                    if icon.name[0] == 'button':
                        self.screen.blit(icon.image, icon.rect)

                    if pygame.Rect.colliderect(icon.rect, self.cursor.rect):

                        # Highlights the number buttons when cursor is on it
                        if icon.name[0] == 'button' and icon.name[1] != 'back':
                            self.screen.blit(pygame.transform.scale(
                                pygame.image.load('graphics/icons/buttons/highlight.png').convert_alpha(), (150, 150)),
                                icon.rect)

                        # Highlights the back button when cursor is on it
                        if icon.name[0] == 'button' and icon.name[1] == 'back':
                            self.screen.blit(pygame.transform.scale(
                                pygame.image.load('graphics/icons/buttons/back_button_highlight.png').convert_alpha(),
                                (90, 60)),
                                icon.rect)

                        if self.key_pressed == 'enter':
                            if icon.name[1] == 'back':
                                self.start_screen = True
                                self.select_screen = False

                            elif icon.name[1] == 'one' and self.level_progression >= 0:
                                self.level = Level(maps.LEVEL1_MAP,
                                                   [self.platform_group, self.camera_group, self.tile_group, self.enemy_group])
                                self.level_active = True
                            elif icon.name[1] == 'two' and self.level_progression >= 1:
                                self.level = Level(maps.LEVEL2_MAP,
                                                   [self.platform_group, self.camera_group, self.tile_group])
                                self.level_active = True

                            elif icon.name[1] == 'three' and self.level_progression >= 2:
                                print('three')

                            elif icon.name[1] == 'four' and self.level_progression >= 3:
                                print('three')
                            elif icon.name[1] == 'five' and self.level_progression >= 4:
                                print('three')

                            elif icon.name[1] == 'six' and self.level_progression >= 5:
                                print('three')

                            elif icon.name[1] == 'seven' and self.level_progression >= 6:
                                print('three')

                            elif icon.name[1] == 'eight' and self.level_progression >= 7:
                                print('three')

                            elif icon.name[1] == 'nine' and self.level_progression >= 8:
                                print('three')

                            elif icon.name[1] == '10' and self.level_progression >= 9:
                                print('three')
                            else:
                                print("You must complete previous level")

                self.cursor.update()

            elif self.start_screen:
                self.screen.fill((66, 227, 221))
                self.screen.blit(self.title.text_surface(), self.title.text_rect())
                self.screen.blit(self.play.text_surface(), self.play.text_rect())
                self.screen.blit(self.tutorial.text_surface(), self.tutorial.text_rect())

            pygame.display.update()
            self.clock.tick(FPS)


if __name__ == '__main__':
    game = Game()
    game.run()
