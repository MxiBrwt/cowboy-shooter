import pygame
import sys
from game.states.base_state import BaseState
from game.ui.button import Button
from game.utils.asset_loader import load_font
from game import settings


class PauseState(BaseState):
    def __init__(self, game):
        super().__init__(game)
        cx = settings.SCREEN_WIDTH // 2
        cy = settings.SCREEN_HEIGHT // 2
        self._btn_resume = Button("RESUME",    (cx, cy + 20))
        self._btn_menu   = Button("MAIN MENU", (cx, cy + 90))
        self._font = load_font(None, 48)

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                self.game.pop_state()
                return
            if self._btn_resume.handle_event(e):
                self.game.pop_state()
                return
            if self._btn_menu.handle_event(e):
                # Pop pause + gameplay, go back to menu
                self.game.pop_state()
                self.game.pop_state()
                return

    def update(self, dt):
        self._btn_resume.update()
        self._btn_menu.update()

    def draw(self, surface: pygame.Surface):
        # Draw the gameplay state underneath
        if len(self.game.state_stack) >= 2:
            self.game.state_stack[-2].draw(surface)

        # Semi-transparent overlay
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surface.blit(overlay, (0, 0))

        label = self._font.render("PAUSED", True, settings.C_GOLD)
        surface.blit(label, label.get_rect(center=(settings.SCREEN_WIDTH // 2,
                                                    settings.SCREEN_HEIGHT // 2 - 60)))
        self._btn_resume.draw(surface)
        self._btn_menu.draw(surface)
