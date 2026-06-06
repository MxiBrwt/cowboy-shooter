import pygame
from game import settings
from game.utils.asset_loader import load_font


class HUD:
    def __init__(self):
        self._font_lg = load_font(None, 28)
        self._font_sm = load_font(None, 20)

    def draw(self, surface: pygame.Surface, player, wave: int, score: int, intermission: bool, wave_timer: float):
        self._draw_health(surface, player.health, player.max_health)
        self._draw_ammo(surface, player.ammo, player.max_ammo, player.reloading)
        self._draw_score(surface, score, wave)
        if intermission and wave_timer > 0:
            self._draw_wave_banner(surface, wave + 1, wave_timer)

    def _draw_health(self, surface, health, max_health):
        bar_w, bar_h = 200, 20
        x, y = 20, surface.get_height() - 40
        pygame.draw.rect(surface, settings.C_DARK_BROWN, (x, y, bar_w, bar_h), border_radius=4)
        fill = int(bar_w * max(health, 0) / max_health)
        pygame.draw.rect(surface, settings.C_RED, (x, y, fill, bar_h), border_radius=4)
        pygame.draw.rect(surface, settings.C_GOLD, (x, y, bar_w, bar_h), 2, border_radius=4)
        label = self._font_sm.render(f"HP  {health}/{max_health}", True, settings.C_WHITE)
        surface.blit(label, (x + 4, y + 2))

    def _draw_ammo(self, surface, ammo, max_ammo, reloading):
        x, y = 240, surface.get_height() - 40
        if reloading:
            txt = self._font_sm.render("RELOADING...", True, settings.C_GOLD)
            surface.blit(txt, (x, y + 2))
        else:
            for i in range(max_ammo):
                color = settings.C_GOLD if i < ammo else settings.C_DARK_BROWN
                cx = x + i * 22
                pygame.draw.circle(surface, color, (cx + 8, y + 10), 8)
                pygame.draw.circle(surface, settings.C_BROWN, (cx + 8, y + 10), 8, 2)

    def _draw_score(self, surface, score, wave):
        txt = self._font_lg.render(f"SCORE  {score:>6}", True, settings.C_GOLD)
        surface.blit(txt, txt.get_rect(topright=(surface.get_width() - 16, 12)))
        wtxt = self._font_sm.render(f"WAVE  {wave}", True, settings.C_TAN)
        surface.blit(wtxt, wtxt.get_rect(topright=(surface.get_width() - 16, 46)))

    def _draw_wave_banner(self, surface, next_wave, timer):
        alpha = min(255, int(timer / settings.WAVE_INTERMISSION * 255 * 2))
        banner = self._font_lg.render(f"-- WAVE {next_wave} INCOMING --", True, settings.C_GOLD)
        banner.set_alpha(alpha)
        surface.blit(banner, banner.get_rect(center=(surface.get_width() // 2, 60)))
