
import pygame
import random
import math


class SprayGame:

    def __init__(self, width=1920, height=1080):

        pygame.init()

        self.width = width
        self.height = height

        self.screen = pygame.display.set_mode(
            (width, height)
        )

        pygame.display.set_caption("Spray Paint Game")

        self.clock = pygame.time.Clock()

        self.canvas = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

        self.canvas.fill((255, 255, 255, 255))

        self.running = True

        self.color = (30, 120, 255)

        self.brush_size = 45

        self.position = None
        self.spray_pressed = False

        self.font = pygame.font.SysFont(
            "Arial", 28, bold=True
        )

        self.colors = [
            (30, 120, 255),
            (255, 50, 80),
            (30, 200, 100),
            (255, 190, 20),
            (150, 60, 220),
            (20, 20, 20)
        ]

        self.color_index = 0

    def set_input(self, position, spray):

        self.position = position
        self.spray_pressed = spray

    def spray(self, x, y):

        for _ in range(45):

            angle = random.uniform(0, math.tau)

            distance = random.gauss(0, self.brush_size / 2)

            px = int(x + math.cos(angle) * distance)
            py = int(y + math.sin(angle) * distance)

            radius = random.randint(1, 4)

            alpha = random.randint(80, 180)

            color = (*self.color, alpha)

            pygame.draw.circle(
                self.canvas,
                color,
                (px, py),
                radius
            )

    def draw_cursor(self, x, y):

        pygame.draw.circle(
            self.screen,
            self.color,
            (x, y),
            self.brush_size,
            2
        )

        pygame.draw.circle(
            self.screen,
            self.color,
            (x, y),
            4
        )

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    self.running = False

                elif event.key == pygame.K_c:

                    self.canvas.fill(
                        (255, 255, 255, 255)
                    )

                elif event.key == pygame.K_SPACE:

                    self.color_index = (
                        self.color_index + 1
                    ) % len(self.colors)

                    self.color = self.colors[
                        self.color_index
                    ]

                elif event.key == pygame.K_UP:
                    self.brush_size = min(
                        100, self.brush_size + 5
                    )

                elif event.key == pygame.K_DOWN:
                    self.brush_size = max(
                        5, self.brush_size - 5
                    )

    def render(self):

        self.handle_events()

        self.screen.fill((245, 245, 245))

        # Draw persistent paint
        self.screen.blit(self.canvas, (0, 0))

        if self.position is not None:

            nx, ny = self.position

            x = int(nx * self.width)
            y = int(ny * self.height)

            if self.spray_pressed:
                self.spray(x, y)

            self.draw_cursor(x, y)

        # HUD
        status = (
            "SPRAY ACTIVE"
            if self.spray_pressed
            else "READY"
        )

        hud = self.font.render(
            status,
            True,
            self.color
        )

        self.screen.blit(hud, (30, 25))

        info = self.font.render(
            "SPACE: COLOR | C: CLEAR | ESC: EXIT",
            True,
            (50, 50, 50)
        )

        self.screen.blit(info, (30, 65))

        pygame.display.flip()

        self.clock.tick(60)

    def close(self):

        pygame.quit()
