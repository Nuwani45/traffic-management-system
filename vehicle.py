import pygame


class Vehicle:
    """A vehicle agent travelling through the four-way intersection."""

    # Pixels per second; movement is scaled by elapsed frame time.
    SPEED = 150.0
    FOLLOWING_GAP = 16.0

    def __init__(self, x, y, direction):
        self.x = float(x)
        self.y = float(y)
        self.direction = direction
        self.speed = self.SPEED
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
        """Prevent a vehicle from closing the gap to a vehicle ahead."""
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

            if ahead and 0 <= gap < self.FOLLOWING_GAP:
                return False

        return True

    def update(self, vehicles, green_axis, dt):
        """Update this agent using dt seconds rather than frame-based motion."""
        if dt <= 0:
            return

        self.waiting = False
        distance = self.speed * dt

        if not self.can_move(vehicles):
            self.waiting = True
            self.wait_time += dt
            return

        # Stop at the stop line until the matching direction receives green.
        if not self.entered:
            if self.direction == "NORTH":
                crossing = self.y - distance <= 430
                allowed = green_axis == "NS"
                if crossing and not allowed:
                    self.y = 430.0
                    self.waiting = True
            elif self.direction == "SOUTH":
                crossing = self.y + distance >= 228
                allowed = green_axis == "NS"
                if crossing and not allowed:
                    self.y = 228.0
                    self.waiting = True
            elif self.direction == "EAST":
                crossing = self.x + distance >= 378
                allowed = green_axis == "EW"
                if crossing and not allowed:
                    self.x = 378.0
                    self.waiting = True
            elif self.direction == "WEST":
                crossing = self.x - distance <= 580
                allowed = green_axis == "EW"
                if crossing and not allowed:
                    self.x = 580.0
                    self.waiting = True

        if self.waiting:
            self.wait_time += dt
            return

        if self.direction == "NORTH":
            self.y -= distance
            if self.y <= 430:
                self.entered = True
        elif self.direction == "SOUTH":
            self.y += distance
            if self.y >= 228:
                self.entered = True
        elif self.direction == "EAST":
            self.x += distance
            if self.x >= 378:
                self.entered = True
        elif self.direction == "WEST":
            self.x -= distance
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
