import pygame
import math
from game import settings


class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, direction: pygame.math.Vector2, owner: str, speed: float, damage: int, groups):
        super().__init__(*groups)
        self.owner = owner
        self.damage = damage
        self.direction = direction.normalize() if direction.length() > 0 else pygame.math.Vector2(1, 0)
        self._vel = self.direction * speed

        color = settings.C_GOLD if owner == "player" else settings.C_RED
        self.image = pygame.Surface((8, 8), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (4, 4), 4)

        self.rect = self.image.get_rect(center=pos)
        self._pos = pygame.math.Vector2(pos)

        # Kill bullet when it leaves the map
        self._map_rect = pygame.Rect(0, 0, settings.MAP_WIDTH, settings.MAP_HEIGHT)

    def update(self, dt: float, **kwargs):
        self._pos += self._vel * dt
        self.rect.center = (int(self._pos.x), int(self._pos.y))
        if not self._map_rect.colliderect(self.rect):
            self.kill()
