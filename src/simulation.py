import pygame
from agents import FriendlyDrone, HostileDrone, Asset
from sensing import find_neighbors
pygame.init()

#simulation window
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("DADSCS - Drone Swarm Simulation")

clock = pygame.time.Clock()

# simulation agents
friendly_drones = [
    FriendlyDrone(100, 100, 3),
    FriendlyDrone(100, 200, 3.2),
    FriendlyDrone(150, 250, 4),
    FriendlyDrone(170, 300, 3.5)
]
hostile_drone = HostileDrone(600, 400)
asset = Asset(400, 300)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not running:
        break

    screen.fill((20, 20, 20))

    
# First: calculate steering for all friendly drones
    for friendly_drone in friendly_drones:
<<<<<<< HEAD
        friendly_drone.flock(friendly_drones)
        friendly_drone.seek(hostile_drone)
        friendly_drone.avoid_boundaries(WIDTH, HEIGHT)
        friendly_drone.update()  
          neighbors = find_neighbors(friendly_drones, friendly_drone, 50)
          friendly_drone.chase(hostile_drone)
          friendly_drone.update()
    hostile_drone.update(WIDTH, HEIGHT)
=======
      friendly_drone.flock(friendly_drones)
      friendly_drone.seek(hostile_drone)
      friendly_drone.avoid_boundaries(WIDTH, HEIGHT)
>>>>>>> e813b58 (feat: improve friendly drone collision avoidance)

    # New: prevent friendly drones from overlapping
      friendly_drone.avoid_collisions(
        friendly_drones,
        min_distance=28
        )

# Second: update all friendly drone positions
    for friendly_drone in friendly_drones:
       friendly_drone.update()

# Update hostile drone once per frame
    hostile_drone.update(WIDTH, HEIGHT)

    # Update and draw your simulation here
    
    for friendly_drone in friendly_drones:
        pygame.draw.circle(
            screen,
            (0, 0, 255),
            (int(friendly_drone.position.x),
             int(friendly_drone.position.y)),
            8
        )

    # Draw hostile drone
    pygame.draw.circle(
        screen,
        (255, 50, 50),
        (int(hostile_drone.position.x),
         int(hostile_drone.position.y)),
        10
    )

    # Draw asset
    pygame.draw.circle(
        screen,
        (0, 255, 0),
        (int(asset.position.x),
         int(asset.position.y)),
        12
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()