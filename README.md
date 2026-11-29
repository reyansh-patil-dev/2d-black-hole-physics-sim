# 2D Black Hole Orbital Physics Simulator

An interactive 2D gravitational physics simulation and arcade game built in Python using Pygame.

## Features
- **Inverse-Square Gravity:** Real-time gravitational acceleration ($F \propto 1/r^2$) pulling both a star and an asteroid toward a central black hole with distance softening to prevent division-by-zero spikes.
- **Dual-Entity Thrust Controls:** Pilot the star or the asteroid independently using keyboard thrusters while battling orbital pull.
- **Dynamic Particle Trails:** Real-time position history rendering with toggleable geometric trail modes.

## Controls
- **Arrow Keys:** Apply thrust to the Star
- **G + WASD:** Activate and pilot the Asteroid
- **T:** Toggle star trail shape (circles vs. triangles)
- **Space:** Respawn star
- **R:** Reset simulation

## How to Run
1. Install Pygame Community Edition:
   ```bash
   pip install pygame-ce
