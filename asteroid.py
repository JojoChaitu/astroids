import random

from logger import log_event
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from circleshape import CircleShape
import pygame

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if(self.radius <= ASTEROID_MIN_RADIUS):
            return
        log_event("asteroid_split")

        rand_angle1 = random.uniform(20, 50)
        velocity1 = self.velocity.rotate(rand_angle1)

        rand_angle2 = random.uniform(20, 50)
        velocity2 = self.velocity.rotate(rand_angle2)

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        ast1 = Asteroid(self.position.x, self.position.y, new_radius)
        ast2 = Asteroid(self.position.x, self.position.y, new_radius)
        ast1.velocity = velocity1*1.2
        ast2.velocity = velocity2*1.2


    def draw(self, screen) -> None:
        pygame.draw.circle(
            screen,
            "white",
            (int(self.position.x), int(self.position.y)),
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt) -> None:
        self.position += (self.velocity * dt)