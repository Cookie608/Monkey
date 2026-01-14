import pygame


class Inventory():
    def __init__(self):
        self.item_list = []
        self.screen = pygame.display.get_surface()

    def get_item(self, item):
        self.item_list.append(item)

    def take_out_item(self, item):
        self.item_list.remove(item)

    def draw_inventory(self):
        num = 0

        for item in self.item_list:
            item_image = item.frames[0]
            item_image = pygame.transform.scale(item_image, (30, 30))
            pos = (70 + (35 * num), 95)

            num += 1

            self.screen.blit(item_image, pos)


class BananaCount():
    def __init__(self):
        self.total_banana_count = 0
        self.level_banana_count = 0

    def add_bananas(self):
        self.level_banana_count += 1
        self.total_banana_count += 1

    def level_banana_count(self):
        return self.level_banana_count

    def total_banana_count(self):
        return self.total_banana_count
