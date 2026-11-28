import random
import config

GENE_MIN = [config.VERTEX_RADIUS_MIN, 0.0, config.WHEEL_RADIUS_MIN, config.TORQUE_MIN]
GENE_MAX = [config.VERTEX_RADIUS_MAX, 1.0, config.WHEEL_RADIUS_MAX, config.TORQUE_MAX]


def random_genotype(rng, n_vertices=None):
    if n_vertices is None:
        n_vertices = config.N_VERTICES
    genotype = []
    for i in range(n_vertices):
        block = []
        for g in range(config.GENES_PER_BLOCK):
            block.append(rng.uniform(GENE_MIN[g], GENE_MAX[g]))
        genotype.append(block)
    return genotype


def clamp_genotype(genotype):
    new_genotype = []
    for block in genotype:
        new_block = []
        for g in range(config.GENES_PER_BLOCK):
            low = GENE_MIN[g]
            high = GENE_MAX[g]
            value = block[g]
            if value > high:
                value = 2 * high - value
            if value < low:
                value = 2 * low - value
            value = min(max(value, low), high)
            new_block.append(value)
        new_genotype.append(new_block)
    return new_genotype