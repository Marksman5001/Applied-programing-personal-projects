import pygame


class Enemy:
    def __init__(self, sprite, damage=10, speed=1, health=20):
        self.sprite = sprite
        self.damage = damage
        self.speed = speed
        self.health = health

    def update(self, target):
        direction = pygame.Vector2(target.sprite.rect.center) - self.sprite.rect.center

        if direction.length_squared() > 0:
            self.sprite.rect.center += direction.normalize() * self.speed

    def take_damage(self, amount):
        self.health -= amount

    def is_dead(self):
        return self.health <= 0

    def collides_with(self, target):
        return pygame.sprite.collide_rect(self.sprite, target.sprite)
