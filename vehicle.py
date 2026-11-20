
import pygame


class Vehicle:
    def __init__(self, x, y, direction):
        self.x = float(x)
        self.y = float(y)
        self.direction = direction
        self.speed = 2.5
        self.waiting = False
        self.entered = False
        self.wait_time = 0.0
        self.colour = (40, 130, 255)

        if direction in ("NORTH", "SOUTH"):
            self.width = 26
            self.height = 42
        else:
            self.width = 42
            self.height = 26

    def can_move(self, vehicles):
        for other in vehicles:
            if other is self or other.direction != self.direction:
                continue

            if self.direction == "NORTH":
                gap = self.y - (other.y + other.height)
                ahead = other.y < self.y

            elif self.direction == "SOUTH":
                gap = other.y - (self.y + self.height)
                ahead = other.y > self.y

            elif self.direction == "EAST":
                gap = other.x - (self.x + self.width)
                ahead = other.x > self.x

            else:
                gap = self.x - (other.x + other.width)
                ahead = other.x < self.x

            if ahead and 0 <= gap < 16:
                return False

        return True

    def update(self, vehicles, green_axis, dt):
        self.waiting = False

        if not self.can_move(vehicles):
            self.waiting = True
            self.wait_time += dt
            return

        # Check whether the next movement crosses the stop line.
        if not self.entered:
            if self.direction == "NORTH":
                crossing = self.y - self.speed <= 430
                allowed = green_axis == "NS"

                if crossing and not allowed:
                    self.y = 430
                    self.waiting = True

            elif self.direction == "SOUTH":
                crossing = self.y + self.speed >= 228
                allowed = green_axis == "NS"

                if crossing and not allowed:
                    self.y = 228
                    self.waiting = True

            elif self.direction == "EAST":
                crossing = self.x + self.speed >= 378
                allowed = green_axis == "EW"

                if crossing and not allowed:
                    self.x = 378
                    self.waiting = True

            elif self.direction == "WEST":
                crossing = self.x - self.speed <= 580
                allowed = green_axis == "EW"

                if crossing and not allowed:
                    self.x = 580
                    self.waiting = True

        if self.waiting:
            self.wait_time += dt
            return

        # Move the vehicle.
        if self.direction == "NORTH":
            self.y -= self.speed
            if self.y <= 430:
                self.entered = True

        elif self.direction == "SOUTH":
            self.y += self.speed
            if self.y >= 228:
                self.entered = True

        elif self.direction == "EAST":
            self.x += self.speed
            if self.x >= 378:
                self.entered = True

        elif self.direction == "WEST":
            self.x -= self.speed
            if self.x <= 580:
                self.entered = True

    def is_off_screen(self):
        return (
            self.x < -100 or self.x > 1100
            or self.y < -100 or self.y > 800
        )

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.colour,
            (int(self.x), int(self.y), self.width, self.height),
            border_radius=5
        )
