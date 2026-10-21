import pygame


class Projectile(pygame.sprite.Sprite):
    def __init__(self, sprite, speed, damage, direction, piercing=False):
        super().__init__()
        self.sprite = sprite
        self.image = sprite.image
        self.rect = sprite.rect
        self.speed = speed
        self.damage = damage
        self.piercing = piercing
        self.hit_enemies = set()
        self.direction = pygame.Vector2(direction)

        if self.direction.length_squared() > 0:
            self.direction = self.direction.normalize()

    def update(self, screen_rect=None):
        self.rect.center += self.direction * self.speed

        if screen_rect is not None and not screen_rect.colliderect(self.rect):
            self.kill()


class AOE(pygame.sprite.Sprite):    
    def __init__(self, sprite, damage, radius, duration=30):
        super().__init__()
        self.sprite = sprite
        self.image = sprite.image
        self.rect = sprite.rect
        self.damage = damage
        self.radius = radius
        self.duration = duration
        self.hit_enemies = set()

    def update(self):
        self.duration -= 1
        if self.duration <= 0:
            self.kill()
