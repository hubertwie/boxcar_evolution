import pygame
import pymunk
import config
from boxcar.terrain import make_terrain
from boxcar.physics import build_world, evaluate

WIDTH, HEIGHT = 900, 500

genotype = [
    [30.0, 0.0, 0.0, 0.0],
    [22.0, 0.0, 0.0, 0.0],
    [20.0, 0.0, 0.0, 0.0],
    [22.0, 0.0, 0.0, 0.0],
    [30.0, 0.0, 0.0, 0.0],
    [50.0, 1.0, 15.0, 80.0],
    [10.0, 0.0, 0.0, 0.0],
    [50.0, 1.0, 15.0, 80.0],
]

terrain = make_terrain()
print("fitness (headless):", evaluate(genotype, terrain), "meta:", terrain.finish_x)

space, body = build_world(genotype, terrain)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    space.step(config.DT)
    cam_x = body.position.x - WIDTH // 3

    def to_screen(p):
        return (p[0] - cam_x, HEIGHT - p[1] + 100)

    screen.fill((255, 255, 255))

    # teren
    pts = [to_screen(p) for p in terrain.points]
    pygame.draw.lines(screen, (0, 0, 0), False, pts, 2)
    # meta
    finish_top = to_screen((terrain.finish_x, 1000))
    finish_bottom = to_screen((terrain.finish_x, 0))
    pygame.draw.line(screen, (0, 160, 0), finish_top, finish_bottom, 3)

    # auto
    for shape in space.shapes:
        if isinstance(shape, pymunk.Poly):
            pts = [to_screen(shape.body.local_to_world(v)) for v in shape.get_vertices()]
            pygame.draw.polygon(screen, (200, 60, 60), pts, 2)
        elif isinstance(shape, pymunk.Circle):
            center = to_screen(shape.body.position)
            pygame.draw.circle(screen, (60, 60, 200), center, int(shape.radius), 2)
            end = to_screen(shape.body.local_to_world((shape.radius, 0)))
            pygame.draw.line(screen, (60, 60, 200), center, end, 2)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()