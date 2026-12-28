import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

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
        else:
            log_event("asteroid_split")
            nuevoAngulo = random.uniform(20, 50)
            nuevoVector1 = self.velocity.rotate(nuevoAngulo)
            nuevoVector2 = self.velocity.rotate(-nuevoAngulo)
            nuevoRadio = self.radius - ASTEROID_MIN_RADIUS
            nuevoAsteroide1 = Asteroid(self.position.x, self.position.y, nuevoRadio)
            nuevoAsteroide1.velocity = nuevoVector1 * 1.2
            nuevoAsteroide2 = Asteroid(self.position.x, self.position.y, nuevoRadio)
            nuevoAsteroide2.velocity = nuevoVector2 * 1.2
