import pygame
import sys
from game.states.base_state import BaseState
from game.ui.button import Button
from game.utils.asset_loader import load_font
from game import settings


class GameOverState(BaseState):
    def __init__(self, game, score: int, wave: int):
        super().__init__(game)
        self.score = score
        self.wave  = wave
        cx = settings.SCREEN_WIDTH // 2
        self._btn_retry = Button("PLAY AGAIN", (cx, 460))
        self._btn_menu  = Button("MAIN MENU",  (cx, 530))
        self._font_big = load_font(None, 64)
        self._font_md  = load_font(None, 36)
        self._font_sm  = load_font(None, 24)

    def handle_events(self, events):
        for e in events:
            if self._btn_retry.handle_event(e):
                from game.states.gameplay import GameplayState
                self.game.replace_state(GameplayState(self.game))
                return
            if self._btn_menu.handle_event(e):
                from game.states.menu import MenuState
                self.game.replace_state(MenuState(self.game))
                return

    def update(self, dt):
        self._btn_retry.update()
        self._btn_menu.update()

    def draw(self, surface: pygame.Surface):
        surface.fill(settings.C_SEPIA_BG)

        # Vignette
        w, h = surface.get_size()
        for i in range(60):
            alpha = int(i * 2)
            r = pygame.Rect(i, i, w - i * 2, h - i * 2)
            s = pygame.Surface((w, h), pygame.SRCALPHA)
            pygame.draw.rect(s, (0, 0, 0, alpha), r, 4)
            surface.blit(s, (0, 0))

        cx = w // 2
        title = self._font_big.render("YOU DIED", True, settings.C_RED)
        shadow = self._font_big.render("YOU DIED", True, settings.C_DARK_BROWN)
        surface.blit(shadow, shadow.get_rect(center=(cx + 3, 183)))
        surface.blit(title,  title.get_rect(center=(cx, 180)))

        score_txt = self._font_md.render(f"SCORE   {self.score}", True, settings.C_GOLD)
        wave_txt  = self._font_sm.render(f"Survived to Wave {self.wave}", True, settings.C_TAN)
        surface.blit(score_txt, score_txt.get_rect(center=(cx, 300)))
        surface.blit(wave_txt,  wave_txt.get_rect(center=(cx, 350)))

        pygame.draw.line(surface, settings.C_BROWN, (cx - 180, 390), (cx + 180, 390), 2)

        self._btn_retry.draw(surface)
        self._btn_menu.draw(surface)
