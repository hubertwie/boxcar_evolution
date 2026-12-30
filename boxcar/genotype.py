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

def tournament(pop, fits, rng, k=config.K_TOURNAMENT):
    best = None
    for _ in range(k):
        i = rng.randrange(len(pop))
        if best is None or fits[i] > fits[best]:
            best = i
    return pop[best]

def crossover(parent1, parent2, rng):
    parent1_copy = [block[:] for block in parent1]
    parent2_copy = [block[:] for block in parent2]

    cut = rng.randint(1, len(parent1_copy) - 1)
    child = parent1_copy[:cut] + parent2_copy[cut:]
    return child

def mutation(genotype, rng):
    for block in genotype:
        for g in range (len(block)):
            if rng.random()<config.MUTATION_RATE:
                low = GENE_MIN[g]
                high = GENE_MAX[g]
                span = high-low
                block[g]  = block[g] + rng.gauss(0, span* config.MUTATION_STEP)        
    return clamp_genotype(genotype)

def evolve(pop, fits, rng):
    paired = zip(pop, fits)
    ranked = sorted(paired, reverse=True, key= lambda pair: pair[1])
    new_pop = [ind for ind, fit in ranked[:config.ELITE_SIZE]]

    while len(new_pop)<len(pop):
        p1= tournament(pop, fits, rng, config.K_TOURNAMENT)
        p2 = tournament(pop, fits, rng, config.K_TOURNAMENT)
        child = crossover(p1, p2, rng)
        mutated = mutation(child, rng)
        new_pop.append(mutated)
    return new_pop