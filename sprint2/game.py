import pygame
from player import Player
import sprites
from enemy import Enemy
from weapon import Weapon
from weapon import AOEWeapon
import random

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
FPS = 60

def Spawn(enemygroup, enemylist, difficulty =0):
    i=0
    if len(enemylist) >=100:
        i=1000000000000
    while(i<5+difficulty):
        choice=random.randint(1,6)
        spacex=random.randint(1,900)
        spacey=random.randint(1,600)
        match choice:
            case 1:
                enemy=Enemy(sprites.GoblinSprite((SCREEN_WIDTH+spacex,SCREEN_HEIGHT+spacey)), 10+difficulty, 1+difficulty/5, 20+difficulty)
            case 2:
                enemy=Enemy(sprites.OrcSprite((SCREEN_WIDTH+spacex,SCREEN_HEIGHT+spacey)), 20+difficulty, 1+difficulty/15, 100+difficulty*2)
            case 3:
                enemy=Enemy(sprites.SlimeSprite((SCREEN_WIDTH+spacex,SCREEN_HEIGHT+spacey)), 15+difficulty, 1+difficulty/10, 50+difficulty*1.5)
            case 4:
                enemy=Enemy(sprites.GoblinSprite((0-spacex,0-spacey)), 10+difficulty, 1+difficulty/5)
            case 5:
                enemy=Enemy(sprites.OrcSprite((0-spacex,0-spacey)), 20+difficulty, 1+difficulty/15)
            case 6:
                enemy=Enemy(sprites.SlimeSprite((0-spacex,0-spacey)), 15+difficulty, 1+difficulty/10)
        enemygroup.add(enemy.sprite)
        enemylist.append(enemy)
        i+=1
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
    targeting ="nearest"
    )

    rock_weapon = Weapon(
    owner=player,
    projectile_group=projectiles,
    damage=25,
    cooldown=60,
    speed=5,
    projectile_sprite_class=sprites.BoulderSprite,
    piercing=True,
    targeting="random"
    )

    fire_weapon = AOEWeapon(
    owner=player,
    projectile_group=aoes,
    damage=30,
    cooldown=90,
    radius=64,
    duration=200
    )
    player.weapons.extend([bullet_weapon, rock_weapon, fire_weapon])
    goblin = Enemy(goblinsprite, damage=10, speed=1)
    enemies = [goblin]
    running = True
    spawntimer=0
    difficulty=0
    xp=0
    lvl=10
    while running:
        
        
        # Handle window events.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # Read keyboard input once per frame.
        keys = pygame.key.get_pressed()
        player.update(keys, screen.get_rect(), enemies)
        projectiles.update(screen.get_rect())
        aoes.update()
        if spawntimer>0:
            spawntimer-=1
        if spawntimer<=0:
            spawntimer=300-difficulty
            Spawn(allsprites, enemies, difficulty)
            difficulty+=1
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
                xp+=1
            if xp>=lvl:
                print("level")
                player.levelup()
                lvl*=1.25
        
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
