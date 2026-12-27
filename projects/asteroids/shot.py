from circleshape import *
from constants import SHOOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOOT_RADIUS)

    def draw(self, surface: pygame.display):
        pygame.draw.circle(surface, "white", self.position, self.radius, SHOOT_RADIUS)

    def update(self, dt: float):
        self.position = self.position + self.velocity * dt