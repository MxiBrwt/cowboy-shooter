import os
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame
import pytest

pygame.init()
pygame.display.set_mode((1, 1))

from game.utils.wave_manager import WaveManager
from game import settings


def test_starts_at_wave_1():
    wm = WaveManager()
    wm.start()
    assert wm.wave == 1


def test_wave_1_spawn_count():
    wm = WaveManager()
    wm.start()
    assert len(wm._pending_spawns) == settings.WAVE_BASE_COUNT


def test_wave_2_has_more_spawns():
    wm = WaveManager()
    wm.start()
    wm._begin_wave(2)
    assert len(wm._pending_spawns) == settings.WAVE_BASE_COUNT + settings.WAVE_COUNT_STEP


def test_intermission_triggers_when_no_enemies():
    wm = WaveManager()
    wm.start()
    wm._pending_spawns.clear()
    empty_group = pygame.sprite.Group()
    wm.update(0.01, empty_group)
    assert wm.intermission is True


def test_next_wave_after_intermission():
    wm = WaveManager()
    wm.start()
    wm._pending_spawns.clear()
    empty = pygame.sprite.Group()
    wm.update(0.01, empty)  # triggers intermission
    assert wm.wave == 1
    wm.update(settings.WAVE_INTERMISSION + 0.1, empty)
    assert wm.wave == 2
