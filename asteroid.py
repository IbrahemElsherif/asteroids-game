from circleshape import CircleShape
import pygame
from logger import log_event
from constants import PLAYER_RADIUS, LINE_WIDTH, ASTEROID_MIN_RADIUS
import random 

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
    
        angle = random.uniform(20, 50) 
        vector_1 = pygame.Vector2(self.velocity).rotate(angle)
        vector_2 = pygame.Vector2(self.velocity).rotate(angle * -1)
        old_radius = self.radius
        small_radius = old_radius - ASTEROID_MIN_RADIUS
        
        asteroid_1 = Asteroid(self.position.x, self.position.y, small_radius)
        asteroid_1.velocity = vector_1 * 1.2
        asteroid_2 = Asteroid(self.position.x, self.position.y, small_radius)
        asteroid_2.velocity = vector_2 * 1.2
