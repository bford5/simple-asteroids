# type: ignore
import pygame
# ^^ for some reason there is an import warning, but everything works fine; setting explicit ignore for now
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable_groups = pygame.sprite.Group()
    drawable_groups = pygame.sprite.Group()
    asteroid_groups = pygame.sprite.Group()
    shot_groups = pygame.sprite.Group()
    
    Player.containers = (updatable_groups, drawable_groups)
    Asteroid.containers = (asteroid_groups,updatable_groups, drawable_groups)
    AsteroidField.containers = (updatable_groups)
    Shot.containers = (shot_groups, updatable_groups, drawable_groups)
    
    the_player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable_groups.update(dt)

        for asteroid in asteroid_groups:
            if the_player.is_colliding(asteroid):
                sys.exit("Game over!")
            for shot in shot_groups:
                if asteroid.is_colliding(shot):
                    shot.kill()
                    asteroid.split()

        screen.fill("black")

        for drawable in drawable_groups:
            drawable.draw(screen)
        pygame.display.flip()
        
        # framerate 60fps
        dt = clock.tick(60) / 1000




if __name__ == "__main__":
    main()
