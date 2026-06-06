import pygame
from game import settings


class Camera:
    def __init__(self):
        self.offset = pygame.math.Vector2(0, 0)
        self._shake_frames = 0
        self._shake_mag = 0

    def update(self, target: pygame.sprite.Sprite):
        x = target.rect.centerx - settings.SCREEN_WIDTH  // 2
        y = target.rect.centery - settings.SCREEN_HEIGHT // 2
        x = max(0, min(x, settings.MAP_WIDTH  - settings.SCREEN_WIDTH))
        y = max(0, min(y, settings.MAP_HEIGHT - settings.SCREEN_HEIGHT))
        self.offset.x = x
        self.offset.y = y

    def shake(self, frames: int = 4, magnitude: int = 5):
        self._shake_frames = frames
        self._shake_mag = magnitude

    def apply(self, rect: pygame.Rect) -> pygame.Rect:
        shifted = rect.move(-self.offset.x, -self.offset.y)
        if self._shake_frames > 0:
            import random
            dx = random.randint(-self._shake_mag, self._shake_mag)
            dy = random.randint(-self._shake_mag, self._shake_mag)
            self._shake_frames -= 1
            shifted = shifted.move(dx, dy)
        return shifted

    def apply_vec(self, pos) -> tuple:
        sx = pos[0] - self.offset.x
        sy = pos[1] - self.offset.y
        if self._shake_frames > 0:
            import random
            sx += random.randint(-self._shake_mag, self._shake_mag)
            sy += random.randint(-self._shake_mag, self._shake_mag)
        return (sx, sy)
