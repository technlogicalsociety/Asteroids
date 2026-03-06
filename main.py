from shot import Shot
import sys
from logger import log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
import pygame
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from logger import log_state
def main():
    pygame.init()
    my_clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    while True:

        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return



        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                   log_event("asteroid_shot")
                   shot.kill()
                   asteroid.split()
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        dt = my_clock.tick(60) / 1000


if __name__ == "__main__":
    main()
