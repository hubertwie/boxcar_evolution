import json
import imageio
import pygame
import pymunk
import config
from boxcar.terrain import make_terrain
from boxcar.physics import build_world

INPUT_FILE = "results_z_bugiem/evo_v12_k2_m0.1.json"
OUTPUT_FILE = "blad_fizyki.mp4"
WIDTH, HEIGHT = 1200, 720
FPS = 60

with open(INPUT_FILE, "r") as f:
    genotype = json.load(f)[2]["best_genotypes"][-1]

terrain = make_terrain()
space, body = build_world(genotype, terrain)
screen = pygame.Surface((WIDTH, HEIGHT))
video = imageio.get_writer(OUTPUT_FILE, fps=FPS)

for step in range(int(config.SIM_TIME / config.DT)):
    space.step(config.DT)

    cam_x = body.position.x - WIDTH // 3
    cam_y = max(0, body.position.y - 500)

    def to_screen(p):
        return (p[0] - cam_x, HEIGHT - (p[1] - cam_y))

    screen.fill((255, 255, 255))

    # teren
    pts = [to_screen(p) for p in terrain.points]
    pygame.draw.lines(screen, (0, 0, 0), False, pts, 2)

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

    video.append_data(pygame.surfarray.array3d(screen).swapaxes(0, 1))

    if body.position.x >= terrain.finish_x:
        break

video.close()
print("Zapisano", OUTPUT_FILE, "| x koncowe:", body.position.x)