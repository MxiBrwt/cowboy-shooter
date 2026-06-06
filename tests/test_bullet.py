import os
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame
import pytest

pygame.init()
pygame.display.set_mode((1, 1))

from game.entities.bullet import Bullet
from game import settings


def make_bullet(owner="player", pos=(500, 500)):
    g1, g2 = pygame.sprite.Group(), pygame.sprite.Group()
    direction = pygame.math.Vector2(1, 0)
    speed  = settings.PLAYER_BULLET_SPEED if owner == "player" else settings.ENEMY_BULLET_SPEED
    damage = settings.PLAYER_BULLET_DAMAGE if owner == "player" else 20
    return Bullet(pos, direction, owner, speed, damage, [g1, g2]), g1


def test_bullet_owner_player():
    b, _ = make_bullet("player")
    assert b.owner == "player"


def test_bullet_owner_enemy():
    b, _ = make_bullet("enemy")
    assert b.owner == "enemy"


def test_bullet_moves_right():
    b, _ = make_bullet()
    initial_x = b.rect.centerx
    b.update(0.1)
    assert b.rect.centerx > initial_x


def test_bullet_out_of_map_dies():
    b, g = make_bullet(pos=(settings.MAP_WIDTH + 100, 500))
    b.update(0.01)
    assert not b.alive()


def test_bullet_damage_value():
    b, _ = make_bullet("player")
    assert b.damage == settings.PLAYER_BULLET_DAMAGE
