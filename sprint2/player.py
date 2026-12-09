import pygame


class Player:
    def __init__(self, sprite, health=100, dmgmod=1, speed=3, weapons=None):
        self.sprite = sprite
        self.health = health
        self.dmgmod = dmgmod
        self.speed = speed
        self.cooldownmod = 1
        self.weapons = weapons if weapons is not None else []

    def update(self, keys, screen_rect, enemies):
        movement = pygame.Vector2(0, 0)

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            movement.x -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            movement.x += 1
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            movement.y -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            movement.y += 1

        if movement.length_squared() > 0:
            self.sprite.rect.center += movement.normalize() * self.speed

        self.sprite.rect.clamp_ip(screen_rect)

        for current_weapon in self.weapons:
            current_weapon.update(enemies)

    def take_damage(self, amount):
        self.health -= amount

    def getdmgmod(self):
        return self.dmgmod
    def getcooldownmod(self):
        return self.cooldownmod
    def levelup(self):
        self.health*=1.10
        self.dmgmod*=1.10
        self.speed*=1.10
        self.cooldownmod*=0.9