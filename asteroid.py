import random
import pygame

from logger import log_event
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        rand_rot = random.uniform(20, 50)
        speed = 1.2
        self.spawn_split(rand_rot, speed)
        self.spawn_split(-rand_rot, speed)

    def spawn_split(self, rot, speed):
        split = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        split.velocity = self.velocity.rotate(rot) * speed