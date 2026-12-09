import pygame

from effects import Projectile
from sprites import BulletSprite
from sprites import FireSprite
from effects import AOE
import random


class Weapon:
    def __init__(
        self,
        owner,
        projectile_group,
        damage=10,
        cooldown=30,
        speed=8,
        projectile_sprite_class=BulletSprite,
        piercing=False,
        targeting="random"
    ):
        self.owner = owner
        self.projectile_group = projectile_group
        self.damage = damage
        self.cooldown = 0
        self.cooldown_time = cooldown
        self.speed = speed
        self.projectile_sprite_class = projectile_sprite_class
        self.piercing = piercing
        self.targeting=targeting

    def update(self, enemies=None):
        if self.cooldown > 0:
            self.cooldown -= 1
            return

        if self.targeting == "nearest" and enemies:
            nearest = min(
                enemies,
                key=lambda enemy: pygame.Vector2(self.owner.sprite.rect.center).distance_to(
                    enemy.sprite.rect.center
                ),
            )
            direction = pygame.Vector2(
                nearest.sprite.rect.center
            ) - pygame.Vector2(self.owner.sprite.rect.center)
        else:
            angle = random.uniform(0, 360)
            direction = pygame.Vector2(1, 0).rotate(angle)

        self.fire(direction)

    def fire(self, direction):
        sprite = self.projectile_sprite_class(self.owner.sprite.rect.center)

        projectile = Projectile(
            sprite=sprite,
            speed=self.speed,
            damage=self.damage * self.owner.getdmgmod(),
            direction=direction,
            piercing=self.piercing,
        )
        self.projectile_group.add(projectile)
        self.cooldown = self.cooldown_time * self.owner.getcooldownmod()
class AOEWeapon:
    def __init__(
            self,
            owner,
            projectile_group,
            damage=10,
            cooldown=30,
            radius=100,
            speed=8,
            duration = 100,
            projectile_sprite_class=FireSprite,
        ):
        self.owner = owner
        self.projectile_group = projectile_group
        self.damage = damage
        self.cooldown = 0
        self.cooldown_time = cooldown
        self.radius=radius
        self.speed = speed
        self.duration= duration
        self.projectile_sprite_class = projectile_sprite_class

    def update(self, direction=None):
        if self.cooldown > 0:
            self.cooldown -= 1
            return
        angle = random.uniform(0, 360)
        direction = pygame.Vector2(1, 0).rotate(angle)
        self.fire(direction)

    def fire(self, direction):
        sprite = self.projectile_sprite_class(self.owner.sprite.rect.center)
        aoe = AOE(sprite=sprite, damage=self.damage, radius=self.radius, duration=self.duration)
        self.projectile_group.add(aoe)
        self.cooldown=self.cooldown_time * self.owner.getcooldownmod()
