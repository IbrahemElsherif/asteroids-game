import pygame
from constants import SCREEN_HEIGHT , SCREEN_WIDTH 
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField 
from shot import Shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    
    screen  = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0
    
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2    
    
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    
    player1 = Player(x, y)
    astr_field = AsteroidField()
    # shot = Shot(x, y)
    while True:
        log_state()
        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                    return 
        
        screen.fill("black")
        
        # Draw spirits
        for pl in drawable:
            pl.draw(screen)
        
        # Updates positions/state.
        updatable.update(dt)

        # CHeck collision
        for i in asteroids: 
            if i.collides_with(player1):
                log_event("player_hit")
                print("Game over!") 
                sys.exit()
            for s in shots:
                if i.collides_with(s):
                    log_event("asteroid_shot")
                    i.split()
                    pygame.sprite.Sprite.kill(s)
                    
        # flips the buffer once per frame.         
        pygame.display.flip()
            

if __name__ == "__main__":
    main()
