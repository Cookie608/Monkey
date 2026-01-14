import pygame


class Icon(pygame.sprite.Sprite):
    def __init__(self, image, name, size, pos,group):
        super().__init__(group)
        self.image = pygame.transform.scale(pygame.image.load(image).convert_alpha(), size)
        self.rect = self.image.get_rect(topleft=pos)
        self.name = name


class Text:
    def __init__(self, message,  size, position, color):
        super().__init__()
        self.message = message
        self.color = color
        self.size = size
        self.position = position
        self.font = pygame.font.Font('freesansbold.ttf', self.size)

    def text_surface(self):
        self.surface = self.font.render(self.message, False, self.color)
        return self.surface

    def text_rect(self):
        self.rect = self.surface.get_rect(topleft=(self.position))
        return self.rect
