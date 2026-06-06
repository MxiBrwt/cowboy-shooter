import pygame
from abc import ABC, abstractmethod


class BaseState(ABC):
    def __init__(self, game):
        self.game = game

    @abstractmethod
    def handle_events(self, events: list[pygame.event.Event]): ...

    @abstractmethod
    def update(self, dt: float): ...

    @abstractmethod
    def draw(self, surface: pygame.Surface): ...
