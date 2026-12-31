class Metrics:
    """Collect throughput, waiting-time and queue-length measurements."""

    def __init__(self):
        self.completed_vehicles = 0
        self.total_wait_time = 0.0
        self.average_queue = 0.0
        self.queue_samples = 0
        self.sample_timer = 0.0
        self.maximum_queue = 0

    def record_departure(self, vehicle):
        self.completed_vehicles += 1
        self.total_wait_time += vehicle.wait_time

    def update(self, dt, vehicles, queue_total):
        """Sample the queue once per simulated second."""
        if dt <= 0:
            return

        self.sample_timer += dt
        while self.sample_timer >= 1.0:
            self.average_queue += queue_total
            self.queue_samples += 1
            self.maximum_queue = max(self.maximum_queue, queue_total)
            self.sample_timer -= 1.0

    def average_waiting_time(self):
        if self.completed_vehicles == 0:
            return 0.0
        return self.total_wait_time / self.completed_vehicles

    def average_queue_length(self):
        if self.queue_samples == 0:
            return 0.0
        return self.average_queue / self.queue_samples
