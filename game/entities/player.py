import pygame
import math
from game import settings
from game.entities.bullet import Bullet
from game.utils.asset_loader import load_sound


def _make_cowboy_surface() -> pygame.Surface:
    surf = pygame.Surface((32, 32), pygame.SRCALPHA)
    # Body
    pygame.draw.ellipse(surf, settings.C_BROWN, (8, 12, 16, 18))
    # Head
    pygame.draw.circle(surf, settings.C_TAN, (16, 10), 8)
    # Hat brim + crown
    pygame.draw.rect(surf, settings.C_DARK_BROWN, (6, 4, 20, 4))
    pygame.draw.rect(surf, settings.C_DARK_BROWN, (10, 0, 12, 6))
    # Gun barrel stub pointing right
    pygame.draw.rect(surf, settings.C_GREY, (24, 15, 8, 3))
    return surf


class Player(pygame.sprite.Sprite):
    def __init__(self, pos: tuple, groups):
        super().__init__(*groups)
        self._base_image = _make_cowboy_surface()
        self.image = self._base_image.copy()
        self.rect = self.image.get_rect(center=pos)
        self._pos = pygame.math.Vector2(pos)

        self.health = settings.PLAYER_MAX_HEALTH
        self.max_health = settings.PLAYER_MAX_HEALTH
        self.ammo = settings.PLAYER_MAX_AMMO
        self.max_ammo = settings.PLAYER_MAX_AMMO
        self.reloading = False
        self._reload_timer = 0.0

        self._shoot_cooldown = 0.0

        self._snd_shot   = load_sound("shot.wav")
        self._snd_empty  = load_sound("empty.wav")
        self._snd_reload = load_sound("reload.wav")

    @property
    def alive(self) -> bool:
        return self.health > 0

    def handle_event(self, event: pygame.event.Event, bullet_group, all_sprites):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and not self.reloading and self.ammo < self.max_ammo:
                self._start_reload()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._try_shoot(bullet_group, all_sprites)

    def _try_shoot(self, bullet_group, all_sprites):
        if self.reloading or self._shoot_cooldown > 0:
            return
        if self.ammo <= 0:
            if self._snd_empty:
                self._snd_empty.play()
            return
        mx, my = pygame.mouse.get_pos()
        # Convert screen mouse pos to world pos
        from game.utils.camera import Camera  # imported lazily to avoid circular
        direction = pygame.math.Vector2(mx - settings.SCREEN_WIDTH // 2,
                                        my - settings.SCREEN_HEIGHT // 2)
        if direction.length() == 0:
            direction = pygame.math.Vector2(1, 0)
        tip = self._pos + direction.normalize() * 18
        Bullet(tip, direction, "player", settings.PLAYER_BULLET_SPEED,
               settings.PLAYER_BULLET_DAMAGE, [bullet_group, all_sprites])
        self.ammo -= 1
        self._shoot_cooldown = 0.12
        if self._snd_shot:
            self._snd_shot.play()
        if self.ammo == 0:
            self._start_reload()

    def _start_reload(self):
        self.reloading = True
        self._reload_timer = settings.PLAYER_RELOAD_TIME
        if self._snd_reload:
            self._snd_reload.play()

    def take_damage(self, amount: int):
        self.health = max(0, self.health - amount)

    def update(self, dt: float, obstacle_group=None, **kwargs):
        self._shoot_cooldown = max(0.0, self._shoot_cooldown - dt)
        if self.reloading:
            self._reload_timer -= dt
            if self._reload_timer <= 0:
                self.ammo = self.max_ammo
                self.reloading = False

        keys = pygame.key.get_pressed()
        vel = pygame.math.Vector2(0, 0)
        if keys[pygame.K_w] or keys[pygame.K_UP]:    vel.y -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:  vel.y += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:  vel.x -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: vel.x += 1
        if vel.length() > 0:
            vel = vel.normalize() * settings.PLAYER_SPEED

        # Move X then Y to allow sliding along obstacles
        self._pos.x += vel.x * dt
        self.rect.center = (int(self._pos.x), int(self._pos.y))
        if obstacle_group:
            for obs in pygame.sprite.spritecollide(self, obstacle_group, False):
                if vel.x > 0: self.rect.right  = obs.rect.left
                else:          self.rect.left   = obs.rect.right
                self._pos.x = self.rect.centerx

        self._pos.y += vel.y * dt
        self.rect.center = (int(self._pos.x), int(self._pos.y))
        if obstacle_group:
            for obs in pygame.sprite.spritecollide(self, obstacle_group, False):
                if vel.y > 0: self.rect.bottom = obs.rect.top
                else:          self.rect.top    = obs.rect.bottom
                self._pos.y = self.rect.centery

        # Clamp to map
        self._pos.x = max(16, min(settings.MAP_WIDTH  - 16, self._pos.x))
        self._pos.y = max(16, min(settings.MAP_HEIGHT - 16, self._pos.y))
        self.rect.center = (int(self._pos.x), int(self._pos.y))

        # Rotate toward mouse (in screen space, offset by camera)
        mx, my = pygame.mouse.get_pos()
        dx = mx - settings.SCREEN_WIDTH  // 2
        dy = my - settings.SCREEN_HEIGHT // 2
        angle = -math.degrees(math.atan2(dy, dx))
        self.image = pygame.transform.rotate(self._base_image, angle)
        old_center = self.rect.center
        self.rect = self.image.get_rect(center=old_center)
