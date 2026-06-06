import random
import pygame
from game import settings


class WaveManager:
    def __init__(self):
        self.wave = 0
        self.intermission = False
        self._timer = 0.0
        self._pending_spawns: list[dict] = []

    def start(self):
        self._begin_wave(1)

    def _begin_wave(self, number: int):
        self.wave = number
        self.intermission = False
        count = settings.WAVE_BASE_COUNT + (number - 1) * settings.WAVE_COUNT_STEP
        self._pending_spawns = self._build_spawn_list(count, number)

    def _build_spawn_list(self, count: int, wave: int) -> list[dict]:
        tiers = list(settings.ENEMY_TIERS.keys())
        # Higher waves unlock heavier enemies
        available = tiers[: min(wave, len(tiers))]
        return [{"tier": random.choice(available)} for _ in range(count)]

    def update(self, dt: float, enemy_group: pygame.sprite.Group) -> list[dict]:
        """Returns list of enemy spawn dicts this frame."""
        spawns = []
        if self.intermission:
            self._timer -= dt
            if self._timer <= 0:
                self._begin_wave(self.wave + 1)
            return spawns

        # Stagger spawns: one enemy every 0.6 s
        self._timer -= dt
        if self._timer <= 0 and self._pending_spawns:
            spawns.append(self._pending_spawns.pop(0))
            self._timer = 0.6

        # Wave complete when no pending spawns and all enemies dead
        if not self._pending_spawns and len(enemy_group) == 0:
            self.intermission = True
            self._timer = settings.WAVE_INTERMISSION

        return spawns
