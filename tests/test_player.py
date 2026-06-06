import os
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame
import pytest

pygame.init()
pygame.display.set_mode((1, 1))


def make_player():
    from game.entities.player import Player
    g = pygame.sprite.Group()
    return Player((100, 100), [g])


def test_initial_health():
    from game import settings
    p = make_player()
    assert p.health == settings.PLAYER_MAX_HEALTH


def test_take_damage():
    p = make_player()
    p.take_damage(30)
    assert p.health == 70


def test_health_floor():
    p = make_player()
    p.take_damage(999)
    assert p.health == 0


def test_alive_flag():
    p = make_player()
    assert p.alive is True
    p.take_damage(999)
    assert p.alive is False


def test_initial_ammo():
    from game import settings
    p = make_player()
    assert p.ammo == settings.PLAYER_MAX_AMMO
    assert p.reloading is False
