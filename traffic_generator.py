
import random

class TrafficGenerator:
    def __init__(self, level="MEDIUM"):
        self.timer = 0.0
        self.set_level(level)

    def set_level(self, level):
        self.level = level

        if level == "LOW":
            self.minimum_interval = 2.5
            self.maximum_interval = 4.0

        elif level == "HIGH":
            self.minimum_interval = 0.6
            self.maximum_interval = 1.2

        else:
            self.minimum_interval = 1.3
            self.maximum_interval = 2.5

    def update(self, dt, vehicles):
        self.timer += dt

        if self.timer < self.next_interval:
            return None

        self.timer = 0.0
        self.next_interval = random.uniform(
            self.minimum_interval,
            self.maximum_interval
        )

        direction = random.choice(
            ["NORTH", "SOUTH", "EAST", "WEST"]
        )

        # Avoid creating a new vehicle too close
        # to another vehicle at the entry point.
        for car in vehicles:
            if car.direction != direction:
                continue

            if direction == "NORTH" and car.y > 620:
                return None
            if direction == "SOUTH" and car.y < 80:
                return None
            if direction == "EAST" and car.x < 80:
                return None
            if direction == "WEST" and car.x > 920:
                return None

        if direction == "NORTH":
            return (460, 750, direction)

        if direction == "SOUTH":
            return (514, -50, direction)

        if direction == "EAST":
            return (-50, 300, direction)

        return (950, 358, direction)

    @property
    def next_interval(self):
        return getattr(self, "_next_interval", 0.0)

    @next_interval.setter
    def next_interval(self, value):
        self._next_interval = value
