from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self,dt):
        self.position += self.velocity * dt
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        new_angle = random.uniform(20,50)
        a1 = self.velocity.rotate(new_angle)
        a2 = self.velocity.rotate(new_angle * -1.0)
        n_rad = self.radius - ASTEROID_MIN_RADIUS
        as1 = Asteroid(self.position[0], self.position[1], n_rad)
        as2 = Asteroid(self.position[0], self.position[1], n_rad)
        as1.velocity = a1 * 1.2
        as2.velocity = a2 * 1.2