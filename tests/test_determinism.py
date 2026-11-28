import random
from boxcar.genotype import random_genotype
from boxcar.terrain import make_terrain
from boxcar.physics import evaluate


def test_same_genotype_same_fitness():
    terrain = make_terrain()
    genotype = random_genotype(random.Random(1))
    results = [evaluate(genotype, terrain) for _ in range(5)]
    assert all(r == results[0] for r in results)


def test_same_seed_same_terrain():
    assert make_terrain(1).points == make_terrain(1).points