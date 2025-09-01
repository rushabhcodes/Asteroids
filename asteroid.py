import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, color="white", center=self.position, radius=self.radius, width=2)
        
    def update(self, dt):
        self.position += self.velocity * dt
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        v = random.uniform(20, 50)
        a = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        a.velocity = self.velocity.rotate(v) * 1.2
        b = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        b.velocity = self.velocity.rotate(-v) * 1.2
        
        