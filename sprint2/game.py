import pygame
from player import Player
import sprites
from enemy import Enemy
from weapon import Weapon
from weapon import AOEWeapon

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
FPS = 60


def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Arena Survival")
    clock = pygame.time.Clock()
    playersprite = sprites.PlayerSprite((450, 300))
    goblinsprite = sprites.GoblinSprite((200, 200))
    projectiles = pygame.sprite.Group()
    aoes=pygame.sprite.Group()
    
    allsprites = pygame.sprite.Group(playersprite, goblinsprite)
    
    # Start the player in the center of the arena.
    player = Player(
        sprite=playersprite,
        speed=3,
    )
    bullet_weapon = Weapon(
    owner=player,
    projectile_group=projectiles,
    damage=10,
    cooldown=30,
    speed=8,
    projectile_sprite_class=sprites.BulletSprite,
    )

    rock_weapon = Weapon(
    owner=player,
    projectile_group=projectiles,
    damage=25,
    cooldown=60,
    speed=5,
    projectile_sprite_class=sprites.BoulderSprite,
    piercing=True,
    )

    fire_weapon = AOEWeapon(
    owner=player,
    projectile_group=aoes,
    damage=30,
    cooldown=90,
    radius=100,
    duration=200
    )
    player.weapons.extend([bullet_weapon, rock_weapon, fire_weapon])

    running = True
    while running:
        goblin = Enemy(goblinsprite, damage=10, speed=1)
        enemies = [goblin]
        
        # Handle window events.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # Read keyboard input once per frame.
        keys = pygame.key.get_pressed()
        player.update(keys, screen.get_rect())
        projectiles.update(screen.get_rect())
        aoes.update()

        for enemy in enemies:
            enemy.update(player)

        # Projectile collisions: damage an enemy once, then remove the projectile.
        for projectile in list(projectiles):
            for enemy in enemies:
                if enemy in projectile.hit_enemies:
                    continue

                if pygame.sprite.collide_rect(projectile, enemy.sprite):
                    enemy.take_damage(projectile.damage)
                    projectile.hit_enemies.add(enemy)

                    if not projectile.piercing:
                        projectile.kill()
                        break

        # AOE collisions: damage each enemy once per AOE instance.
        for aoe in list(aoes):
            for enemy in enemies:
                if enemy in aoe.hit_enemies:
                    continue

                distance = pygame.Vector2(aoe.rect.center).distance_to(
                    enemy.sprite.rect.center
                )
                if distance <= aoe.radius:
                    enemy.take_damage(aoe.damage)
                    aoe.hit_enemies.add(enemy)

        # Remove dead enemies from the game and their sprite group.
        for enemy in enemies[:]:
            if enemy.is_dead():
                enemy.sprite.kill()
                enemies.remove(enemy)

        if goblin in enemies and goblin.collides_with(player):
            print("collide")
        # Draw the current frame.
        screen.fill((25, 25, 35))
        allsprites.draw(screen)
        projectiles.draw(screen)
        aoes.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
