import pygame
import pymunk
import config
from boxcar.terrain import make_terrain
from boxcar.physics import build_world, evaluate, step_world

WIDTH, HEIGHT = 1200, 700
SKIP = round(5 / config.DT)

genotype = [
      [
        17.695416735072396,
        0.55758073008287254,
        14.645589569457922,
        0.9976436718828732
      ],
      [
        21.94946093223991,
        0.5945882203631878,
        7.473514260821842,
        77.49910319460133
      ],
      [
        15.632597874209132,
        0.55302706445000649,
        14.699906970183687,
        26.78699686472496
      ],
      [
        47.84913533884668,
        0.9596655176761039,
        17.95935870698998,
        94.38951178447502
      ],
      [
        23.568760874155473,
        0.55970529131077528,
        11.997537994745674,
        50.06830597342325
      ],
      [
        19.127253246058782,
        0.6357768826907912,
        12.132686239470335,
        8.594495868639115
      ],
      [
        48.61157960036576,
        0.7611408024210478,
        36.66539927643058,
        80.16124191326166
      ],
      [
        16.130850223003307,
        0.10770258090762547,
        30.91882161324648,
        68.31772367067325
      ]
    ]

terrain = make_terrain()
print("fitness (headless):", evaluate(genotype, terrain), "meta:", terrain.finish_x)

space, body = build_world(genotype, terrain)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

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
                    step_world(space)
            if event.key == pygame.K_RIGHT:
                for _ in range(SKIP):
                    step_world(space)
                frame += SKIP

    step_world(space)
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