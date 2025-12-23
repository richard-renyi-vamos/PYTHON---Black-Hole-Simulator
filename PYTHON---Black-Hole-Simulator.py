import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Constants
# -----------------------------
G = 6.67430e-11          # Gravitational constant
c = 3e8                  # Speed of light
M = 5e30                 # Mass of black hole (kg)
dt = 0.01                # Time step
steps = 4000

# Schwarzschild radius (event horizon)
r_s = 2 * G * M / c**2

# -----------------------------
# Particle initial conditions
# -----------------------------
pos = np.array([1.2e7, 0.0])   # Starting position
vel = np.array([0.0, 2500.0])  # Initial velocity

trajectory_x = []
trajectory_y = []

# -----------------------------
# Simulation loop
# -----------------------------
for _ in range(steps):
    r = np.linalg.norm(pos)

    if r <= r_s:
        print("☠️ Particle crossed the event horizon!")
        break

    force_mag = G * M / r**2
    force_dir = -pos / r
    acc = force_mag * force_dir

    vel += acc * dt
    pos += vel * dt

    trajectory_x.append(pos[0])
    trajectory_y.append(pos[1])

# -----------------------------
# Visualization
# -----------------------------
plt.figure(figsize=(7, 7))
plt.plot(trajectory_x, trajectory_y, label="Particle path")
plt.scatter(0, 0, color="black", s=100, label="Black Hole")

# Event horizon
circle = plt.Circle((0, 0), r_s, color="red", fill=False, linestyle="--", label="Event Horizon")
plt.gca().add_patch(circle)

plt.xlabel("X position")
plt.ylabel("Y position")
plt.title("🕳️ Black Hole Gravity Simulator")
plt.legend()
plt.axis("equal")
plt.grid()
plt.show()
