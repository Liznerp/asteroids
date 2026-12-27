from circleshape import *
from constants import LINE_WIDTH, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, surface: pygame.display):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position = self.position + self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        dira = self.velocity.rotate(angle)
        dirb = self.velocity.rotate(-angle)
        smaller_rad = self.radius - ASTEROID_MIN_RADIUS

        astera = Asteroid(self.position.x, self.position.y, smaller_rad)
        asterb = Asteroid(self.position.x, self.position.y, smaller_rad)

        astera.velocity = dira * 1.2
        asterb.velocity = dirb * 1.2