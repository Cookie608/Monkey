import pygame
import icons


class Tile(pygame.sprite.Sprite):
    def __init__(self, type, pos, image, size, group):
        super().__init__(group)
        self.type = type
        self.image = pygame.transform.scale(pygame.image.load(image).convert_alpha(), size)
        self.rect = self.image.get_rect(topleft=pos)


class Platform(pygame.sprite.Sprite):
    def __init__(self, type, pos, image, size, group):
        super().__init__(group)
        self.image = pygame.transform.scale(pygame.image.load(image).convert_alpha(), size)
        self.type = type

        self.rect = self.image.get_rect(topleft=pos)

        self.slide_stop_left = self.rect.left - 500
        self.slide_stop_right = self.rect.right + 10
        self.slide_move = False

    def slide(self):

        if self.type == 'slider' and self.rect.left != self.slide_stop_left and self.slide_move:
            self.rect.left -= 2
        elif self.type == 'slider':
            self.slide_move = False
        if self.type == 'slider' and self.rect.right != self.slide_stop_right and self.slide_move is False:
            self.rect.right += 2
        elif self.type == 'slider':
            self.slide_move = True

    def vine(self, player):
        keys = pygame.key.get_pressed()
        if self.type == 'vine':
            if keys[pygame.K_w]:
                print("up")
                player.gravity = 0
                player.rect.top -= 1
            elif keys[pygame.K_s]:
                print("down")
                self.gravity = 0
                player.rect.bottom += 1
            else:
                player.gravity = 13 - ((player.ground - player.rect.y) // 50)

            # if collided:
            #     keys = pygame.key.get_pressed()
            #     if keys[pygame.K_w]:
            #         self.gravity = 0
            #         self.rect.top -= 1
            #     if keys[pygame.K_s]:
            #         self.gravity = 0
            #         self.rect.bottom += 1
            # else:
            #     self.gravity = 13 - ((self.ground - self.rect.y) // 50)


class NPC(pygame.sprite.Sprite):
    def __init__(self, name, pos, size, group):
        super().__init__(group)
        self.screen = pygame.display.get_surface()
        self.name = name

        # Frames
        if self.name == 'Michael':
            self.idle_frames = [
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle2.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle3.png').convert_alpha(), size),
            ]

            self.talk_frames = [
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Talk.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle2.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Talk.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle3.png').convert_alpha(), size),
            ]

        if self.name == 'Jack':
            self.idle_frames = [
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle2.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle3.png').convert_alpha(), size),
            ]

            self.talk_frames = [
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle2.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle3.png').convert_alpha(), size),
            ]

        #Animation/Image
        self.animation_speed = .1
        self.animation_state = self.idle_frames
        self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]

        #Rectangle
        self.rect = self.image.get_rect(midbottom=pos)

        #Text/Talking
        self.text_box_group = pygame.sprite.Group()
        self.e_presses = 0

        #Tasks
        self.tasks_ongoing = 0
        self.tasks_completed = 0

    def talk(self, collided, player):
        if self.name == 'Michael':
            self.text_list = [
                icons.Text('Press e to talk too', 20, (self.rect.left - 38, self.rect.top - 28), (0, 0, 0)),
                icons.Text('Michael, go get me that banana', 20, (self.rect.left - 38, self.rect.top - 28), (0, 0, 0)),
                icons.Text('Thanks, Michael', 20, (self.rect.left - 38, self.rect.top - 28), (0, 0, 0))
            ]

        text_box = icons.Icon('graphics/icons/Text_Box1.png', 'TextBox', (64, 64),
                              (self.rect.left - 40, self.rect.top - 30),
                              self.text_box_group)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_e]:
            self.e_presses += 1

        if collided:

            self.animation_state = self.talk_frames

            if self.e_presses == 0:
                self.screen.blit(text_box.image, text_box.rect)
                self.screen.blit(self.text_list[0].text_surface(), self.text_list[0].text_rect())
            elif self.e_presses <= 8:
                self.screen.blit(text_box.image, text_box.rect)
                player.rect.right = self.rect.left + 5
                self.screen.blit(self.text_list[1].text_surface(), self.text_list[1].text_rect())
            elif self.e_presses <= 16:
                self.screen.blit(text_box.image, text_box.rect)
                player.rect.right = self.rect.left + 5
                self.screen.blit(self.text_list[2].text_surface(), self.text_list[2].text_rect())
            elif self.e_presses >= 16:
                pass
        else:
            self.e_presses = 0
            self.animation_state = self.idle_frames

        #player

    def tasks(self):
        pass

    def animation(self):

        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.animation_state):
            self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]

    def update(self):
        self.animation()


class Enemy(pygame.sprite.Sprite):
    def __init__(self, name, pos, size, group):
        super().__init__(group)
        self.screen = pygame.display.get_surface()
        self.name = name

        # Frames
        if self.name == 'RedSlime':
            self.image_direction = 'right'

            self.idle_frames = [
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle2.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/NPCs/Michael_Monkey_Idle3.png').convert_alpha(), size),
            ]

            self.attack_frames = [
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH2.png').convert_alpha(), size),
            ]

        if self.name == 'BlueSlime':
            self.image_direction = 'right'

            self.idle_frames = [
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle2.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle3.png').convert_alpha(), size),
            ]

            self.attack_frames = [
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH2.png').convert_alpha(), size),
            ]

        if self.name == 'IceMonkey':
            self.image_direction = 'right'

            self.idle_frames = [
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey1.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey2.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey3.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey4.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey5.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey6.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey7.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey8.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Ice_Monkey9.png').convert_alpha(),
                                       size),
            ]

            self.attack_frames = [
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH2.png').convert_alpha(), size),
            ]

        if self.name == 'PunkMonkey':
            self.image_direction = 'right'

            self.idle_frames = [
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Punk_Monkey1.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Punk_Monkey2.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Punk_Monkey3.png').convert_alpha(),
                                       size),
                pygame.transform.scale(pygame.image.load('graphics/sprites/Enemies/Punk_Monkey4.png').convert_alpha(),
                                       size),
            ]

            self.attack_frames = [
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/Enemies/Punk_Monkey_FIGHT1.png').convert_alpha(), size),
                pygame.transform.scale(
                    pygame.image.load('graphics/sprites/Enemies/Punk_Monkey_FIGHT2.png').convert_alpha(), size),
            ]

        # Animation/Image
        self.animation_speed = .1
        self.animation_state = self.idle_frames
        self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]

        # Rectangle
        self.rect = self.image.get_rect(topleft=(pos[0], pos[1]-41))

        #Attack
        self.attacking = False

    def attack(self, player_is_close, player):
        if player_is_close:
            self.attacking = True

            #Animation
            self.animation_state = self.attack_frames

            #Player is on left of enemy
            if player.rect.right >= self.rect.left - 70 and not player.rect.right >= self.rect.right:
                if self.image_direction == 'right':
                    self.image = pygame.transform.flip(self.image, True, False)
                if not player.rect.right >= self.rect.left + 30:
                    self.rect.right -= 1
            # Player is on right of enemy
            elif player.rect.left <= self.rect.right + 70:
                if self.image_direction == 'left':
                    self.image = pygame.transform.flip(self.image, True, False)
                if not player.rect.left <= self.rect.right - 30:
                    self.rect.left += 1

            # Health
            if player.rect.right >= self.rect.left - 30 and player.rect.left <= self.rect.right - 30:
                player.health -= 5

        else:
            self.attacking = False
            self.animation_state = self.idle_frames

    def animation(self):

        self.current_frame += self.animation_speed

        if self.current_frame >= len(self.animation_state):
            self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]

    def update(self):
        self.animation()


class Collectibles(pygame.sprite.Sprite):
    def __init__(self, name, size, pos, group):
        super().__init__(group)
        self.name = name
        # Frames
        if self.name == 'Banana':
            self.frames = [
                pygame.transform.scale(pygame.image.load(
                    'graphics/sprites/Collectibles/Single_Banana1.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load(
                    'graphics/sprites/Collectibles/Single_Banana2.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load(
                    'graphics/sprites/Collectibles/Single_Banana3.png').convert_alpha(), size),
                pygame.transform.scale(pygame.image.load(
                    'graphics/sprites/Collectibles/Single_Banana4.png').convert_alpha(), size),
            ]

        # Animation/Image
        self.animation_speed = .1
        self.animation_state = self.frames
        self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]

        self.rect = self.image.get_rect(topleft=pos)
        self.name = name

    def animation(self):

        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.animation_state):
            self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]

    def update(self):
        self.animation()
