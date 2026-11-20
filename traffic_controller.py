
class TrafficController:
    def __init__(self):
        self.phase = "NS_GREEN"
        self.elapsed = 0.0

        self.fixed_green = 8.0
        self.yellow_time = 2.0
        self.all_red_time = 1.0

        self.minimum_green = 4.0
        self.maximum_green = 12.0

    @property
    def green_axis(self):
        if self.phase == "NS_GREEN":
            return "NS"

        if self.phase == "EW_GREEN":
            return "EW"

        return None

    def update(self, dt, queues, mode):
        self.elapsed += dt

        ns_queue = queues["NORTH"] + queues["SOUTH"]
        ew_queue = queues["EAST"] + queues["WEST"]

        if self.phase == "NS_GREEN":
            if mode == "FIXED":
                should_switch = self.elapsed >= self.fixed_green
            else:
                should_switch = (
                    self.elapsed >= self.maximum_green
                    or (
                        self.elapsed >= self.minimum_green
                        and ew_queue > ns_queue + 1
                    )
                )

            if should_switch:
                self.phase = "NS_YELLOW"
                self.elapsed = 0.0

        elif self.phase == "NS_YELLOW":
            if self.elapsed >= self.yellow_time:
                self.phase = "ALL_RED_TO_EW"
                self.elapsed = 0.0

        elif self.phase == "ALL_RED_TO_EW":
            if self.elapsed >= self.all_red_time:
                self.phase = "EW_GREEN"
                self.elapsed = 0.0

        elif self.phase == "EW_GREEN":
            if mode == "FIXED":
                should_switch = self.elapsed >= self.fixed_green
            else:
                should_switch = (
                    self.elapsed >= self.maximum_green
                    or (
                        self.elapsed >= self.minimum_green
                        and ns_queue > ew_queue + 1
                    )
                )

            if should_switch:
                self.phase = "EW_YELLOW"
                self.elapsed = 0.0

        elif self.phase == "EW_YELLOW":
            if self.elapsed >= self.yellow_time:
                self.phase = "ALL_RED_TO_NS"
                self.elapsed = 0.0

        elif self.phase == "ALL_RED_TO_NS":
            if self.elapsed >= self.all_red_time:
                self.phase = "NS_GREEN"
                self.elapsed = 0.0

    def get_signal_states(self):
        if self.phase == "NS_GREEN":
            return ("GREEN", "GREEN", "RED", "RED")

        if self.phase == "NS_YELLOW":
            return ("YELLOW", "YELLOW", "RED", "RED")

        if self.phase == "EW_GREEN":
            return ("RED", "RED", "GREEN", "GREEN")

        if self.phase == "EW_YELLOW":
            return ("RED", "RED", "YELLOW", "YELLOW")

        return ("RED", "RED", "RED", "RED")
