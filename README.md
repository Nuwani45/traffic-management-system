# Intelligent Multi-Agent Traffic Management System

A Python/Pygame simulation of a four-way road intersection. Vehicle agents arrive from four directions, observe the traffic-signal phase, wait at the stop line when their direction is not permitted, and maintain a minimum following gap. A traffic-signal controller operates in fixed-time or queue-responsive adaptive mode.

## Features

- Four approaches: north, south, east and west.
- Fixed-time and adaptive signal-control modes.
- Low, medium and high traffic-generation settings.
- Vehicle waiting-time and queue-length measurements.
- On-screen display of the current phase and simulation metrics.

## Requirements

- Python 3.10 or later
- Pygame (see `requirements.txt`)

## Run

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the simulation:

   ```bash
   python main.py
   ```

## Controls

| Key | Action |
|---|---|
| F | Fixed-time signal control |
| A | Adaptive signal control |
| 1 | Low traffic |
| 2 | Medium traffic |
| 3 | High traffic |
| Esc | Exit |

## How the controller works

The controller groups the queue counts into north-south and east-west totals. In fixed mode, each green phase lasts for the configured fixed duration. In adaptive mode, a green phase can end after the minimum green duration when the opposing axis has a sufficiently larger queue, or when the maximum green duration is reached. Yellow and all-red clearance phases are used between green phases.

This is a simplified educational model. It does not model turning movements, pedestrian phases, vehicle acceleration, lane changing, or real-world traffic calibration.

## Metrics

- **Completed vehicles:** number of vehicles that leave the simulation area.
- **Average waiting time:** total recorded waiting time of departed vehicles divided by the number of departed vehicles.
- **Average queue length:** mean of periodic total-queue samples.
- **Maximum queue:** largest sampled total queue.

## Experimental evaluation

For a fair comparison, run fixed and adaptive modes under the same traffic level and simulation duration, repeat each condition with recorded random seeds or repeated trials, and report the observed metrics. Do not treat one run as conclusive. Record the run duration, traffic level, mode and results in the coursework report.

## Project files

- `main.py` — simulation setup, event loop, rendering and metric display.
- `vehicle.py` — vehicle-agent movement, stop-line and following behaviour.
- `traffic_controller.py` — fixed and adaptive signal phase logic.
- `traffic_generator.py` — stochastic vehicle arrivals and traffic levels.
- `traffic_signal.py` — traffic-light rendering.
- `metrics.py` — performance measurements.

## Limitations

The model uses a simplified two-axis intersection and queue-based rule controller. Vehicle speed is constant; the model does not include route choice, turning, pedestrians, emergency-vehicle priority, or calibrated arrival distributions. These are possible future extensions.
