import pygame
import random

class FriendlyDrone:
    def __init__(self, x, y, speed=3):
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.speed = speed

    def chase(self, target):
        direction = target.position - self.position

        if direction.length() > 0:
            direction = direction.normalize()

        self.velocity = direction * self.speed

    def avoid_obstacle(self, obstacle, safe_distance=60):
        """
        Steer away from an obstacle when the drone gets too close.
        """
        distance = self.position.distance_to(obstacle)

        if 0 < distance < safe_distance:
           direction = self.position - obstacle
           direction = direction.normalize()

           strength = (safe_distance - distance) / safe_distance
           self.velocity += direction * strength

           if self.velocity.length() > self.max_speed:
              self.velocity.scale_to_length(self.max_speed)
              

    def avoid_collisions(self, drones, min_distance=28, max_force=0.25):
        """
        Maintain a minimum safe distance from other friendly drones.
        Prevents drones from occupying the same position.
        """
        separation = pygame.Vector2(0, 0)
        count = 0

        for other in drones:
            if other is self:
                continue

            offset = self.position - other.position
            distance = offset.length()

            if distance < min_distance:
                if distance > 0.001:
                    offset = offset.normalize()
                else:
                    # Handle drones occupying exactly the same position.
                    offset = pygame.Vector2(1, 0)

                separation += offset / max(distance, 1)
                count += 1

        if count > 0:
            separation /= count

            if separation.length() > 0:
                desired = separation.normalize() * self.speed
                steering = desired - self.velocity

                if steering.length() > max_force:
                    steering.scale_to_length(max_force)

                self.velocity += steering

                if self.velocity.length() > self.speed:
                    self.velocity.scale_to_length(self.speed)

    #SEEK AND ARRIVE FUNCTIONS ADDED TO THE FRIENDLY DRONE CLASS
    def seek(self, target):
        desired = target.position - self.position

        if desired.length() == 0:
            return

        desired = desired.normalize() * self.speed
        steering = desired - self.velocity

        max_force = 0.1
        if steering.length() > max_force:
            steering.scale_to_length(max_force)

        self.velocity += steering

        if self.velocity.length() > self.speed:
            self.velocity.scale_to_length(self.speed)

    def arrive(self, target):
        offset = target.position - self.position
        distance = offset.length()

        if distance <= 5:
            self.position = target.position.copy()
            self.velocity.update(0, 0)
            return

        arrival_radius = 80
        desired_speed = self.speed * min(1, distance / arrival_radius)
        desired = offset.normalize() * desired_speed

        steering = desired - self.velocity

        max_force = 0.1
        if steering.length() > max_force:
            steering.scale_to_length(max_force)

        self.velocity += steering

        if self.velocity.length() > self.speed:
            self.velocity.scale_to_length(self.speed)

    def _steering_force(self, desired):
        if desired.length() == 0:
            return pygame.Vector2(0, 0)

        desired = desired.normalize() * self.speed
        steering = desired - self.velocity

        max_force = 0.08
        if steering.length() > max_force:
            steering.scale_to_length(max_force)

        return steering

    def separation(self, drones, neighbor_radius=70):
        steering = pygame.Vector2(0, 0)
        count = 0

        for other in drones:
            if other is self:
                continue

            offset = self.position - other.position
            distance = offset.length()

            if 0 < distance < neighbor_radius:
                steering += offset.normalize() / distance
                count += 1

        if count == 0:
            return pygame.Vector2(0, 0)

        steering /= count
        return self._steering_force(steering)

    def alignment(self, drones, neighbor_radius=70):
        average_velocity = pygame.Vector2(0, 0)
        count = 0

        for other in drones:
            if other is self:
                continue

            distance = self.position.distance_to(other.position)

            if distance < neighbor_radius:
                average_velocity += other.velocity
                count += 1

        if count == 0:
            return pygame.Vector2(0, 0)

        average_velocity /= count
        return self._steering_force(average_velocity)

    def cohesion(self, drones, neighbor_radius=70):
        center = pygame.Vector2(0, 0)
        count = 0

        for other in drones:
            if other is self:
                continue

            distance = self.position.distance_to(other.position)

            if distance < neighbor_radius:
                center += other.position
                count += 1

        if count == 0:
            return pygame.Vector2(0, 0)

        center /= count
        desired = center - self.position

        return self._steering_force(desired)

    def flock(self, drones, neighbor_radius=70):
        separation_force = self.separation(drones, neighbor_radius)
        alignment_force = self.alignment(drones, neighbor_radius)
        cohesion_force = self.cohesion(drones, neighbor_radius)

        self.velocity += (
            separation_force * 3.0
            + alignment_force * 0.8
            + cohesion_force * 0.5
        )

        if self.velocity.length() > self.speed:
            self.velocity.scale_to_length(self.speed)

    def avoid_boundaries(self, width, height, margin=60):
        steering = pygame.Vector2(0, 0)

        if self.position.x < margin:
            steering.x = 1
        elif self.position.x > width - margin:
            steering.x = -1

        if self.position.y < margin:
            steering.y = 1
        elif self.position.y > height - margin:
            steering.y = -1

        if steering.length_squared() > 0:
            steering = steering.normalize() * self.speed
            self.velocity += (steering - self.velocity) * 0.15

            if self.velocity.length() > self.speed:
                self.velocity.scale_to_length(self.speed)

    def update(self):
        self.position += self.velocity
        


class HostileDrone:
    def __init__(self, x, y, speed=2):
        self.position = pygame.Vector2(x, y)
        self.speed = speed
        self.velocity = pygame.Vector2(random.choice([-1,1]) * speed, random.choice([-1,1]) * speed)
        

    def update(self, width, height):
        self.position += self.velocity
        if self.position.x <= 0 or self.position.x >= width:
                    self.velocity.x *= -1
        
        if self.position.y <= 0 or self.position.y >= height:
                    self.velocity.y *= -1


class Asset:
    def __init__(self, x, y):
        self.position = pygame.Vector2(x, y)