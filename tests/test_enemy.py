import os
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame
import pytest

pygame.init()
pygame.display.set_mode((1, 1))

from game import settings


def make_enemy(tier="scout", wave=1):
    from game.entities.enemy import Enemy
    g = pygame.sprite.Group()
    return Enemy(tier, wave, [g])


def test_scout_spawns():
    e = make_enemy("scout")
    assert e.tier == "scout"
    assert e.health == settings.ENEMY_TIERS["scout"]["health"]


def test_wave_scales_health():
    e1 = make_enemy("scout", wave=1)
    e5 = make_enemy("scout", wave=5)
    assert e5.health > e1.health


def test_take_damage_reduces_health():
    e = make_enemy()
    e.take_damage(10)
    assert e.health == settings.ENEMY_TIERS["scout"]["health"] - 10


def test_death_on_lethal_damage():
    e = make_enemy()
    result = e.take_damage(9999)
    assert result is True
    assert not e.alive()  # sprite.alive() returns False after kill()


def test_all_tiers_create():
    for tier in settings.ENEMY_TIERS:
        e = make_enemy(tier)
        assert e.tier == tier
