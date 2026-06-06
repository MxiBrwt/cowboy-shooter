import pygame
from game import settings
from game.utils.asset_loader import load_font


class Button:
    def __init__(self, text: str, center: tuple[int, int], width=240, height=52, font_size=32):
        self.text = text
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = center
        self._font = load_font(None, font_size)
        self.hovered = False

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Returns True if this button was clicked."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False

    def update(self):
        self.hovered = self.rect.collidepoint(pygame.mouse.get_pos())

    def draw(self, surface: pygame.Surface):
        bg = settings.C_GOLD if self.hovered else settings.C_BROWN
        border = settings.C_GOLD
        pygame.draw.rect(surface, bg, self.rect, border_radius=6)
        pygame.draw.rect(surface, border, self.rect, 2, border_radius=6)
        label = self._font.render(self.text, True, settings.C_WHITE)
        surface.blit(label, label.get_rect(center=self.rect.center))
