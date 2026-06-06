import pygame
import random
import math
from game import settings
from game.entities.bullet import Bullet
from game.utils.asset_loader import load_sound


def _make_bandit_surface(tier: str) -> pygame.Surface:
    colors = {
        "scout":      (settings.C_TAN,        settings.C_DARK_BROWN),
        "gunslinger": (settings.C_DARK_SAND,   settings.C_BROWN),
        "heavy":      (settings.C_DARK_BROWN,  settings.C_BLACK),
    }
    body_col, hat_col = colors[tier]
    surf = pygame.Surface((32, 32), pygame.SRCALPHA)
    pygame.draw.ellipse(surf, body_col, (8, 12, 16, 18))
    pygame.draw.circle(surf, settings.C_TAN, (16, 10), 8)
    pygame.draw.rect(surf, hat_col, (6, 4, 20, 4))
    pygame.draw.rect(surf, hat_col, (10, 0, 12, 6))
    pygame.draw.rect(surf, settings.C_GREY, (24, 15, 7, 3))
    return surf


def _random_spawn_pos() -> tuple:
    """Pick a position just outside the map edges."""
    edge = random.randint(0, 3)
    if edge == 0:   return (random.randint(0, settings.MAP_WIDTH), -40)
    if edge == 1:   return (random.randint(0, settings.MAP_WIDTH), settings.MAP_HEIGHT + 40)
    if edge == 2:   return (-40,                                    random.randint(0, settings.MAP_HEIGHT))
    return             (settings.MAP_WIDTH + 40,                random.randint(0, settings.MAP_HEIGHT))


class Enemy(pygame.sprite.Sprite):
    def __init__(self, tier: str, wave: int, groups):
        super().__init__(*groups)
        stats = dict(settings.ENEMY_TIERS[tier])
        # Scale stats with wave
        stats["health"]   = int(stats["health"]   * (1 + (wave - 1) * 0.15))
        stats["damage"]   = int(stats["damage"]   * (1 + (wave - 1) * 0.10))

        self.tier   = tier
        self.health = stats["health"]
        self.speed  = stats["speed"]
        self.damage = stats["damage"]
        self.shoot_interval = stats["shoot_interval"]
        self.shoot_range    = stats["shoot_range"]
        self.score_value    = stats["score"]

        self._base_image = _make_bandit_surface(tier)
        self.image = self._base_image.copy()

        pos = _random_spawn_pos()
        self.rect = self.image.get_rect(center=pos)
        self._pos = pygame.math.Vector2(pos)
        self._shoot_timer = random.uniform(0, self.shoot_interval)

        self._snd_death = load_sound("death.wav")

    def take_damage(self, amount: int) -> bool:
        """Returns True if enemy dies."""
        self.health -= amount
        if self.health <= 0:
            if self._snd_death:
                self._snd_death.play()
            self.kill()
            return True
        return False

    def update(self, dt: float, player=None, bullet_group=None, all_sprites=None, obstacle_group=None, **kwargs):
        if player is None:
            return
        target = pygame.math.Vector2(player.rect.center)
        direction = target - self._pos
        dist = direction.length()

        if dist > self.shoot_range:
            # Walk toward player
            if dist > 0:
                vel = direction.normalize() * self.speed
                self._pos += vel * dt
                self.rect.center = (int(self._pos.x), int(self._pos.y))
                if obstacle_group:
                    for obs in pygame.sprite.spritecollide(self, obstacle_group, False):
                        # Simple push-out: step back
                        self._pos -= vel * dt * 1.5
                        self.rect.center = (int(self._pos.x), int(self._pos.y))
                        break
        else:
            # Shoot at player
            self._shoot_timer -= dt
            if self._shoot_timer <= 0 and bullet_group is not None:
                self._shoot_timer = self.shoot_interval
                if all_sprites:
                    Bullet(self._pos, direction, "enemy",
                           settings.ENEMY_BULLET_SPEED, self.damage,
                           [bullet_group, all_sprites])

        # Rotate toward player
        if dist > 0:
            angle = -math.degrees(math.atan2(direction.y, direction.x))
            self.image = pygame.transform.rotate(self._base_image, angle)
            old_center = self.rect.center
            self.rect = self.image.get_rect(center=old_center)
