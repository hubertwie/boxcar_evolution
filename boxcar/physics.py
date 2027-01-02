import math
import pymunk
import config


def build_world(genotype, terrain):
    space = pymunk.Space()
    space.gravity = config.GRAVITY

    for i in range(len(terrain.points) - 1):
        segment = pymunk.Segment(space.static_body, terrain.points[i], terrain.points[i + 1], 2)
        segment.friction = 1.0
        space.add(segment)

    body = build_car(space, genotype)
    return space, body


def build_car(space, genotype):
    n = len(genotype)

    vertices = []
    for i in range(n):
        radius = genotype[i][0]
        angle = 2 * math.pi * i / n
        vertices.append((radius * math.cos(angle), radius * math.sin(angle)))

    start_y = config.GROUND_Y + config.VERTEX_RADIUS_MAX + config.WHEEL_RADIUS_MAX + 10

    car_filter = pymunk.ShapeFilter(group=1)

    # nadwozie
    body = pymunk.Body()
    body.position = (config.START_X, start_y)
    space.add(body)
    for i in range(n):
        next_i = (i + 1) % n
        triangle = pymunk.Poly(body, [(0, 0), vertices[i], vertices[next_i]])
        triangle.density = config.BODY_DENSITY
        triangle.friction = 0.5
        triangle.filter = car_filter
        space.add(triangle)

    # kola
    for i in range(n):
        wheel_present = genotype[i][1]
        wheel_radius = genotype[i][2]
        torque = genotype[i][3]

        if wheel_present > config.WHEEL_PRESENT_THRESHOLD:
            vx, vy = vertices[i]

            wheel = pymunk.Body()
            wheel.position = (config.START_X + vx, start_y + vy)
            circle = pymunk.Circle(wheel, wheel_radius)
            circle.density = config.WHEEL_DENSITY
            circle.friction = config.WHEEL_FRICTION
            circle.filter = car_filter
            space.add(wheel, circle)

            joint = pymunk.PivotJoint(body, wheel, (vx, vy), (0, 0))
            space.add(joint)

            motor = pymunk.SimpleMotor(body, wheel, config.MOTOR_SPEED / wheel_radius)
            motor.max_force = torque * config.TORQUE_SCALE
            space.add(motor)

    return body


def step_world(space):
    for _ in range(config.SUBSTEPS):
        space.step(config.DT / config.SUBSTEPS)


def evaluate(genotype, terrain):
    space, body = build_world(genotype, terrain)

    n_steps = int(config.SIM_TIME / config.DT)
    best_x = body.position.x
    for step in range(n_steps):
        step_world(space)
        if body.velocity.length > config.MAX_SPEED:
            break
        if body.position.x > best_x:
            best_x = body.position.x
        if best_x >= terrain.finish_x:
            break

    return best_x