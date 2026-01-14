import pygame
import icons


class Player(pygame.sprite.Sprite):
    def __init__(self, pos, size, group):
        super().__init__(group)

        #Animation/Image
        self.idle_frames = [
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle2.png').convert_alpha(), size),
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle1.png').convert_alpha(), size),
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Idle3.png').convert_alpha(), size),
        ]
        self.forward_walk_frames = [
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Walk1.png').convert_alpha(), size),
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_Walk2.png').convert_alpha(), size),
        ]
        self.attack_frames = [
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH1.png').convert_alpha(), size),
            pygame.transform.scale(pygame.image.load('graphics/player/Monkey_PUNCH2.png').convert_alpha(), size),
        ]

        self.animation_speed = .1
        self.animation_state = self.idle_frames
        self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]
        self.image_direction = 'right'

        #Rectangle
        self.rect = self.image.get_rect(midbottom=pos)

        # Ground
        self.ground = 1088
        self.on_platform = False
        self.falling = False

        #Direction and Speed
        self.direction = pygame.math.Vector2()
        self.speed = 5
        self.jumped = False
        self.can_move = True
        self.gravity = 13 - ((self.ground - self.rect.y) // 50)

        #Battle
        self.attacking = False
        self.health = 30

    def input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_d]:
            self.direction.x = 1

        elif keys[pygame.K_a]:
            self.direction.x = -1

        else:
            self.direction.x = 0

    def movement(self, speed):

        keys = pygame.key.get_pressed()

        #Run
        if keys[pygame.K_LSHIFT]:
            speed = 8

        #Jump
        if keys[pygame.K_SPACE] and self.rect.bottom == self.ground:
            self.rect.top -= 150
            self.jumped = True
        else:
            self.jumped = False

        self.rect.x += self.direction.x * speed

    def collision(self, platform, collided, qlist):

        list_falses = 0
        if collided:

            # Above platform
            if platform.rect.bottom > self.rect.bottom >= platform.rect.top > self.rect.top:
                self.rect.bottom = platform.rect.top
                self.ground = platform.rect.top
                self.on_platform = True
                if platform.type == 'vine':
                    self.rect.midbottom = platform.rect.midtop


            # Below platform
            elif self.rect.top <= platform.rect.bottom < self.rect.bottom != self.ground:
                self.rect.top = platform.rect.bottom

            # From right of platform
            elif self.rect.left <= platform.rect.right < self.rect.right and platform.type != 'vine':
                self.rect.left = platform.rect.right
                self.can_move = False

            # From left of platform
            elif self.rect.right >= platform.rect.left and platform.type != 'vine':
                self.rect.right = platform.rect.left
                self.can_move = False


        else:

            for element in qlist:
                if element:
                    collided = True

                else:
                    list_falses += 1

            if list_falses == len(qlist):
                self.ground = 1088
            if not collided:
                self.can_move = True
        if list_falses == len(qlist):
            self.ground = 1088

    def physics(self):

        #Gravity equation makes it so the player falls faster the higher she is
        #gravity = 8 - (self.rect.y // 100)

        if self.rect.bottom < self.ground:
            self.rect.bottom += self.gravity

        #pygame.Rect.colliderect()
        #Ground Collision
        if self.rect.bottom >= self.ground:
            self.rect.bottom = self.ground

    def battle(self, can_battle):
        keys = pygame.key.get_pressed()
        if can_battle and keys[pygame.K_e]:
            self.attacking = True
        else:
            self.attacking = False

        if self.health == 0:
            print('game over')

    def animation(self):

        #Attacking
        if self.attacking:
            self.animation_state = self.attack_frames
        #If standing still, monkey is idle
        elif self.direction.x == 0 and self.direction.y == 0:
            self.animation_state = self.idle_frames
        # if going forward
        elif self.direction.x == 1:
            self.animation_state = self.forward_walk_frames
            self.image_direction = 'right'
        # if going backward
        elif self.direction.x == -1:
            self.animation_state = self.forward_walk_frames
            self.image_direction = 'left'

        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.animation_state):
            self.current_frame = 0
        self.image = self.animation_state[int(self.current_frame)]

        #Flips image based on player's direction
        if self.image_direction == 'left':
            self.image = pygame.transform.flip(self.image, True, False)

    def update(self):
        self.input()
        self.movement(self.speed)
        self.animation()
        self.physics()

        #Borders
        if self.rect.left <= 200:
            self.rect.left = 200
        if self.rect.right >= 1850:
            self.rect.right = 1850



class Cursor():
    def __init__(self):
        self.x_pos = 0
        self.y_pos = 0
        self.rect = pygame.Rect((self.x_pos, self.y_pos), (50, 50))
        self.screen = pygame.display.get_surface()



    def input(self, key_pressed):

        if key_pressed == 'right_arrow' and self.x_pos == 0 and self.y_pos == 0:
            self.x_pos = 200
            self.y_pos = 300
        elif key_pressed == 'left_arrow' and self.x_pos == 200 and self.y_pos == 300:
            self.x_pos = 0
            self.y_pos = 0

        elif key_pressed == 'right_arrow' and self.x_pos != 1000:
            self.x_pos += 200
        elif key_pressed == 'right_arrow' and self.x_pos == 1000 and self.y_pos == 550:
            self.x_pos = 200
            self.y_pos = 300
        elif key_pressed == 'right_arrow' and self.x_pos == 1000:
            self.x_pos = 200
            self.y_pos = 550
        elif key_pressed == 'left_arrow' and self.x_pos == 200 and self.y_pos == 550:
            self.x_pos = 1000
            self.y_pos = 300
        elif key_pressed == 'left_arrow' and self.x_pos != 0:
            self.x_pos -= 200

    def update(self):

        self.rect = pygame.Rect((self.x_pos, self.y_pos), (90, 60))
        # pygame.draw.rect(self.screen, "yellow", self.rect, 1) #Delete later

        if self.x_pos != 0 and self.y_pos != 0:
            self.screen.blit
