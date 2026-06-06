import pygame
import os

_image_cache: dict = {}
_sound_cache: dict = {}
_font_cache:  dict = {}

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets")


def load_image(rel_path: str, colorkey=None) -> pygame.Surface:
    if rel_path in _image_cache:
        return _image_cache[rel_path]
    full = os.path.join(ASSETS_DIR, "images", rel_path)
    if os.path.exists(full):
        img = pygame.image.load(full).convert_alpha()
    else:
        # fallback: 32x32 magenta square so we can run without art
        img = pygame.Surface((32, 32), pygame.SRCALPHA)
        img.fill((255, 0, 255))
    if colorkey is not None:
        img.set_colorkey(colorkey)
    _image_cache[rel_path] = img
    return img


def load_sound(rel_path: str) -> pygame.mixer.Sound | None:
    if not pygame.mixer.get_init():
        return None
    if rel_path in _sound_cache:
        return _sound_cache[rel_path]
    full = os.path.join(ASSETS_DIR, "sounds", rel_path)
    if os.path.exists(full):
        snd = pygame.mixer.Sound(full)
        _sound_cache[rel_path] = snd
        return snd
    return None


def load_font(name: str | None, size: int) -> pygame.font.Font:
    key = (name, size)
    if key in _font_cache:
        return _font_cache[key]
    if name:
        full = os.path.join(ASSETS_DIR, "fonts", name)
        if os.path.exists(full):
            font = pygame.font.Font(full, size)
            _font_cache[key] = font
            return font
    font = pygame.font.SysFont("serif", size, bold=True)
    _font_cache[key] = font
    return font
