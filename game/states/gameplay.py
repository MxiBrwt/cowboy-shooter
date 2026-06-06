import pygame
import random
from game.states.base_state import BaseState
from game.entities.player import Player
from game.entities.enemy import Enemy
from game.entities.obstacle import create_obstacles
from game.utils.camera import Camera
from game.utils.wave_manager import WaveManager
from game.ui.hud import HUD
from game import settings
from game.utils.asset_loader import load_sound


def _build_map_surface() -> pygame.Surface:
    surf = pygame.Surface((settings.MAP_WIDTH, settings.MAP_HEIGHT))
    surf.fill(settings.C_SAND)
    rng = random.Random(42)
    # Scatter dark dots for texture
    for _ in range(4000):
        x = rng.randint(0, settings.MAP_WIDTH  - 1)
        y = rng.randint(0, settings.MAP_HEIGHT - 1)
        r = rng.randint(1, 3)
        shade = rng.randint(0, 30)
        col = (settings.C_DARK_SAND[0] - shade,
               settings.C_DARK_SAND[1] - shade,
               max(0, settings.C_DARK_SAND[2] - shade))
        pygame.draw.circle(surf, col, (x, y), r)
    # Border fence
    pygame.draw.rect(surf, settings.C_DARK_BROWN, surf.get_rect(), 8)
    return surf


class GameplayState(BaseState):
    def __init__(self, game):
        super().__init__(game)

        # Sprite groups
        self.all_sprites  = pygame.sprite.Group()
        self.enemy_group  = pygame.sprite.Group()
        self.player_bullets = pygame.sprite.Group()
        self.enemy_bullets  = pygame.sprite.Group()
        self.obstacle_group = pygame.sprite.Group()

        create_obstacles([self.obstacle_group, self.all_sprites])

        spawn = (settings.MAP_WIDTH // 2, settings.MAP_HEIGHT // 2)
        self.player = Player(spawn, [self.all_sprites])

        self.camera = Camera()
        self.wave_mgr = WaveManager()
        self.wave_mgr.start()
        self.hud = HUD()
        self.score = 0

        self._map_surf = _build_map_surface()
        self._snd_music = load_sound("music.ogg")
        if self._snd_music:
            pygame.mixer.music.load  # use channel 0 for music if needed

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                from game.states.pause import PauseState
                self.game.push_state(PauseState(self.game))
                return
            self.player.handle_event(e, self.player_bullets, self.all_sprites)

    def update(self, dt: float):
        if not self.player.alive:
            from game.states.game_over import GameOverState
            self.game.replace_state(GameOverState(self.game, self.score, self.wave_mgr.wave))
            return

        # Spawn enemies from wave manager
        spawns = self.wave_mgr.update(dt, self.enemy_group)
        for s in spawns:
            e = Enemy(s["tier"], self.wave_mgr.wave, [self.enemy_group, self.all_sprites])

        # Update all entities
        self.player.update(dt, obstacle_group=self.obstacle_group)
        for e in self.enemy_group:
            e.update(dt, player=self.player,
                     bullet_group=self.enemy_bullets,
                     all_sprites=self.all_sprites,
                     obstacle_group=self.obstacle_group)
        self.player_bullets.update(dt)
        self.enemy_bullets.update(dt)

        # Collisions: player bullets hit enemies
        hits = pygame.sprite.groupcollide(self.enemy_group, self.player_bullets, False, True)
        for enemy, bullets in hits.items():
            for b in bullets:
                killed = enemy.take_damage(b.damage)
                if killed:
                    self.score += enemy.score_value

        # Collisions: enemy bullets hit player
        hits = pygame.sprite.spritecollide(self.player, self.enemy_bullets, True)
        for b in hits:
            self.player.take_damage(b.damage)
            self.camera.shake(4, 5)

        # Collisions: bullets hit obstacles
        pygame.sprite.groupcollide(self.obstacle_group, self.player_bullets, False, True)
        pygame.sprite.groupcollide(self.obstacle_group, self.enemy_bullets,  False, True)

        self.camera.update(self.player)

    def draw(self, surface: pygame.Surface):
        # Draw map
        surface.blit(self._map_surf, (-self.camera.offset.x, -self.camera.offset.y))

        # Draw all sprites with camera offset
        for sprite in self.all_sprites:
            surface.blit(sprite.image, self.camera.apply(sprite.rect))

        # Draw bullets (not in all_sprites to control draw order)
        for b in self.player_bullets:
            surface.blit(b.image, self.camera.apply(b.rect))
        for b in self.enemy_bullets:
            surface.blit(b.image, self.camera.apply(b.rect))

        self.hud.draw(surface, self.player,
                      self.wave_mgr.wave, self.score,
                      self.wave_mgr.intermission,
                      self.wave_mgr._timer)
