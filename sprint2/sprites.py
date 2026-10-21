from pathlib import Path

import pygame


ASSET_DIR = Path(__file__).parent / "assets"


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, image_name, position, size=(64, 64)):
        super().__init__()
        image_path = ASSET_DIR / image_name
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, size)
        self.rect = self.image.get_rect(center=position)


class PlayerSprite(GameSprite):
    def __init__(self, position):
        super().__init__("tile006.png", position)


class GoblinSprite(GameSprite):
    def __init__(self, position):
        super().__init__("tile000.png", position)


class OrcSprite(GameSprite):
    def __init__(self, position):
        super().__init__("tile001.png", position)


class SlimeSprite(GameSprite):
    def __init__(self, position):
        super().__init__("tile002.png", position)


class BoulderSprite(GameSprite):
    def __init__(self, position):
        super().__init__("tile003.png", position)


class BulletSprite(GameSprite):
    def __init__(self, position):
        super().__init__("tile005.png", position)


class FireSprite(GameSprite):
    def __init__(self, position):
        super().__init__("tile004.png", position)
