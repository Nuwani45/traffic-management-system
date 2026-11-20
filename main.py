
import pygame

from vehicle import Vehicle
from traffic_signal import TrafficSignal
from traffic_controller import TrafficController
from traffic_generator import TrafficGenerator
from metrics import Metrics

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(
    "Intelligent Multi-Agent Traffic Management System"
)

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 19)
small_font = pygame.font.SysFont("Arial", 15)

BACKGROUND = (80, 140, 80)
ROAD = (55, 55, 55)
YELLOW = (255, 210, 0)
WHITE = (255, 255, 255)

# Create system components
vehicles = []
controller = TrafficController()
generator = TrafficGenerator("MEDIUM")
metrics = Metrics()

# Create four traffic signal displays
north_signal = TrafficSignal()
south_signal = TrafficSignal()
east_signal = TrafficSignal()
west_signal = TrafficSignal()

mode = "ADAPTIVE"
traffic_level = "MEDIUM"

def get_queues():
    queues = {
        "NORTH": 0,
        "SOUTH": 0,
        "EAST": 0,
        "WEST": 0
    }

    for car in vehicles:
        if car.entered:
            continue

        if car.direction == "NORTH" and 430 <= car.y <= 610:
            queues["NORTH"] += 1

        elif car.direction == "SOUTH" and -10 <= car.y <= 228:
            queues["SOUTH"] += 1

        elif car.direction == "EAST" and -10 <= car.x <= 378:
            queues["EAST"] += 1

        elif car.direction == "WEST" and 580 <= car.x <= 1000:
            queues["WEST"] += 1

    return queues


def draw_road():
    screen.fill(BACKGROUND)

    # Roads
    pygame.draw.rect(
        screen, ROAD, (0, 275, WIDTH, 150)
    )
    pygame.draw.rect(
        screen, ROAD, (425, 0, 150, HEIGHT)
    )

    # Road markings
    for x in range(0, WIDTH, 80):
        pygame.draw.line(
            screen, YELLOW,
            (x, 350), (x + 40, 350), 3
        )

    for y in range(0, HEIGHT, 80):
        pygame.draw.line(
            screen, YELLOW,
            (500, y), (500, y + 40), 3
        )

    # Stop lines
    pygame.draw.line(
        screen, WHITE, (425, 430), (475, 430), 3
    )
    pygame.draw.line(
        screen, WHITE, (525, 270), (575, 270), 3
    )
    pygame.draw.line(
        screen, WHITE, (420, 275), (420, 325), 3
    )
    pygame.draw.line(
        screen, WHITE, (580, 375), (580, 425), 3
    )


def draw_information(queues):
    total_queue = sum(queues.values())

    information = [
        "INTELLIGENT TRAFFIC MANAGEMENT SYSTEM",
        f"Control Mode: {mode}",
        f"Traffic Level: {traffic_level}",
        f"Current Phase: {controller.phase}",
        f"Vehicles in system: {len(vehicles)}",
        f"Completed vehicles: {metrics.completed_vehicles}",
        f"Average waiting time: {metrics.average_waiting_time():.2f} s",
        f"Average queue length: {metrics.average_queue_length():.2f}",
        f"Current total queue: {total_queue}",
        "Controls: F = Fixed | A = Adaptive | 1 = Low | 2 = Medium | 3 = High"
    ]

    y = 10

    for i, line in enumerate(information):
        colour = YELLOW if i == 0 else WHITE
        text = font.render(line, True, colour)
        screen.blit(text, (10, y))
        y += 27


running = True

while running:
    dt = clock.tick(60) / 1000.0

    # Handle keyboard and window events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key == pygame.K_f:
                mode = "FIXED"

            elif event.key == pygame.K_a:
                mode = "ADAPTIVE"

            elif event.key == pygame.K_1:
                traffic_level = "LOW"
                generator.set_level("LOW")

            elif event.key == pygame.K_2:
                traffic_level = "MEDIUM"
                generator.set_level("MEDIUM")

            elif event.key == pygame.K_3:
                traffic_level = "HIGH"
                generator.set_level("HIGH")

    # Observe current traffic queues
    queues = get_queues()

    # Update intelligent traffic controller
    controller.update(dt, queues, mode)

    # Apply controller decisions to traffic lights
    states = controller.get_signal_states()

    north_signal.change_signal(states[0])
    south_signal.change_signal(states[1])
    east_signal.change_signal(states[2])
    west_signal.change_signal(states[3])

    # Generate new vehicles
    new_vehicle = generator.update(dt, vehicles)

    if new_vehicle is not None:
        x, y, direction = new_vehicle
        vehicles.append(Vehicle(x, y, direction))

    # Update all vehicle agents
    for car in vehicles:
        car.update(
            vehicles,
            controller.green_axis,
            dt
        )

    # Remove vehicles that have left the screen
    for car in vehicles[:]:
        if car.is_off_screen():
            metrics.record_departure(car)
            vehicles.remove(car)

    # Collect performance measurements
    queues = get_queues()
    total_queue = sum(queues.values())

    metrics.update(dt, vehicles, total_queue)

    # Draw simulation
    draw_road()

    for car in vehicles:
        car.draw(screen)

    north_signal.draw(screen, 590, 200)
    south_signal.draw(screen, 375, 430)
    east_signal.draw(screen, 590, 430)
    west_signal.draw(screen, 375, 200)

    draw_information(queues)

    pygame.display.flip()

pygame.quit()
