import pygame
from game import settings


# Layout: list of (world_x, world_y, type)
OBSTACLE_LAYOUT = [
    (400, 400, "barrel"), (430, 400, "barrel"),
    (800, 300, "rock"),
    (600, 700, "wagon"),
    (1200, 500, "barrel"), (1230, 500, "barrel"), (1215, 478, "barrel"),
    (900, 900, "rock"),
    (1500, 700, "wagon"),
    (300, 1100, "rock"),
    (1700, 1200, "barrel"), (1730, 1200, "barrel"),
    (1000, 1400, "wagon"),
    (500, 1600, "rock"),
    (1300, 1700, "barrel"),
    (700, 1800, "rock"),
]

_COLORS = {
    "barrel": (settings.C_BROWN,      settings.C_DARK_BROWN, 18, 24),
    "rock":   (settings.C_GREY,       settings.C_DARK_BROWN, 26, 20),
    "wagon":  (settings.C_DARK_BROWN, settings.C_BROWN,      50, 28),
}


def _make_surface(kind: str) -> pygame.Surface:
    fg, border, w, h = _COLORS[kind]
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.ellipse(surf, fg, surf.get_rect())
    pygame.draw.ellipse(surf, border, surf.get_rect(), 2)
    return surf


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x: int, y: int, kind: str, groups):
        super().__init__(*groups)
        self.image = _make_surface(kind)
        self.rect = self.image.get_rect(center=(x, y))


def create_obstacles(groups) -> list:
    return [Obstacle(x, y, kind, groups) for x, y, kind in OBSTACLE_LAYOUT]
