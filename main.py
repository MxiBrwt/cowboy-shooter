import sys
import pygame
from game import settings
from game.states.menu import MenuState


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        pygame.display.set_caption(settings.TITLE)
        self.clock = pygame.time.Clock()
        self.state_stack: list = []
        self.push_state(MenuState(self))

    def push_state(self, state):
        self.state_stack.append(state)

    def pop_state(self):
        if self.state_stack:
            self.state_stack.pop()

    def replace_state(self, state):
        if self.state_stack:
            self.state_stack.pop()
        self.state_stack.append(state)

    def run(self):
        while self.state_stack:
            dt = self.clock.tick(settings.FPS) / 1000.0

            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            current = self.state_stack[-1]
            current.handle_events(events)
            current.update(dt)
            current.draw(self.screen)
            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    Game().run()
