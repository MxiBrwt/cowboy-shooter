import pygame
import sys
from game.states.base_state import BaseState
from game.ui.button import Button
from game.utils.asset_loader import load_font
from game import settings


def _draw_background(surface: pygame.Surface):
    w, h = surface.get_size()
    # Sky gradient (sepia tones)
    for y in range(h):
        t = y / h
        r = int(settings.C_SEPIA_BG[0] * (1 - t) + settings.C_DARK_SAND[0] * t)
        g = int(settings.C_SEPIA_BG[1] * (1 - t) + settings.C_DARK_SAND[1] * t)
        b = int(settings.C_SEPIA_BG[2] * (1 - t) + settings.C_DARK_SAND[2] * t)
        pygame.draw.line(surface, (r, g, b), (0, y), (w, y))
    # Ground strip
    pygame.draw.rect(surface, settings.C_DARK_SAND, (0, h * 2 // 3, w, h // 3))
    # Simple sun
    pygame.draw.circle(surface, settings.C_GOLD, (w - 100, 80), 50)
    pygame.draw.circle(surface, (255, 240, 180), (w - 100, 80), 44)


class MenuState(BaseState):
    def __init__(self, game):
        super().__init__(game)
        cx = settings.SCREEN_WIDTH // 2
        self._btn_play = Button("PLAY",  (cx, 360))
        self._btn_quit = Button("QUIT",  (cx, 430))
        self._font_title  = load_font(None, 72)
        self._font_sub    = load_font(None, 22)

    def handle_events(self, events):
        for e in events:
            if self._btn_play.handle_event(e):
                from game.states.gameplay import GameplayState
                self.game.push_state(GameplayState(self.game))
            if self._btn_quit.handle_event(e):
                pygame.quit()
                sys.exit()

    def update(self, dt):
        self._btn_play.update()
        self._btn_quit.update()

    def draw(self, surface):
        _draw_background(surface)

        # Title
        title = self._font_title.render("DEAD RECKONING", True, settings.C_GOLD)
        shadow = self._font_title.render("DEAD RECKONING", True, settings.C_DARK_BROWN)
        cx = settings.SCREEN_WIDTH // 2
        surface.blit(shadow, shadow.get_rect(center=(cx + 3, 193)))
        surface.blit(title,  title.get_rect(center=(cx, 190)))

        sub = self._font_sub.render("A WILD WEST TOP-DOWN SHOOTER", True, settings.C_TAN)
        surface.blit(sub, sub.get_rect(center=(cx, 250)))

        # Decorative line
        pygame.draw.line(surface, settings.C_GOLD,
                         (cx - 220, 280), (cx + 220, 280), 2)

        self._btn_play.draw(surface)
        self._btn_quit.draw(surface)

        hint = self._font_sub.render("WASD  Move    LMB  Shoot    R  Reload    ESC  Pause",
                                     True, settings.C_GREY)
        surface.blit(hint, hint.get_rect(center=(cx, settings.SCREEN_HEIGHT - 24)))
