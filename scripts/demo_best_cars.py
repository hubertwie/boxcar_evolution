import random
import pygame
import pymunk
import config
from boxcar.genotype import random_genotype
from boxcar.terrain import make_terrain
from boxcar.physics import build_world, evaluate
import json

with open("results/evo_v12_k2_m0.1.json", "r", encoding="utf-8") as plik:
  dane = json.load(plik)[2]

WIDTH, HEIGHT = 1200, 700
SKIP = round(5 / config.DT)

rng = random.Random(0)
genotypes = dane["best_genotypes"]
terrain = make_terrain()

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


for i in range(0, len(genotypes), 7):
    genotype = genotypes[i]
    print("epoka", i+1, "fitness (headless):", evaluate(genotype, terrain), "meta:", terrain.finish_x)
    pygame.display.set_caption(f"Epoka {i + 1}")
    space, body = build_world(genotype, terrain)

    running = True
    frame = 0
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    frame = max(0, frame - SKIP)
                    space, body = build_world(genotype, terrain)
                    for _ in range(frame):
                        space.step(config.DT)
                if event.key == pygame.K_RIGHT:
                    for _ in range(SKIP):
                        space.step(config.DT)
                    frame += SKIP

        space.step(config.DT)
        frame += 1
        cam_x = body.position.x - WIDTH // 3

        def to_screen(p):
            return (p[0] - cam_x, HEIGHT - p[1])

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