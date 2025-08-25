# type: ignore
import pygame
# ^^ for some reason there is an import warning, but everything works fine; setting explicit ignore for now
from circleshape import CircleShape
from shot import Shot
from constants import *
import sys
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        # self.thrust = 0
        # self.turn_rate = 180
        # self.max_speed = 100
        # self.acceleration = 1000
        # self.drag = 0.9
        # self.rotation_speed = 1000
        self.shot_cooldown = 0

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)


    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)

        if self.shot_cooldown <= 0:
            if keys[pygame.K_SPACE]:
                self.shoot()
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN
        
        self.shot_cooldown -= dt
        
        if keys[pygame.K_ESCAPE]:
            sys.exit("Game exited")


    def shoot(self):
        # shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        # shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        # return shot

        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
    
