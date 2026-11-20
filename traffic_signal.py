
import pygame

class TrafficSignal:
    COLOURS = {
        "RED": (255, 0, 0),
        "YELLOW": (255, 220, 0),
        "GREEN": (0, 200, 0)
    }

    def __init__(self):
        self.state = "RED"

    def change_signal(self, new_state):
        self.state = new_state

    def draw(self, screen, x, y):
        pygame.draw.rect(
            screen,
            (25, 25, 25),
            (x, y, 35, 90),
            border_radius=8
        )

        states = ["RED", "YELLOW", "GREEN"]

        for i, state in enumerate(states):
            if self.state == state:
                colour = self.COLOURS[state]
            else:
                colour = (65, 65, 65)

            pygame.draw.circle(
                screen,
                colour,
                (x + 17, y + 17 + i * 28),
                10
            )
