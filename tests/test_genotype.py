import random
import config
from boxcar.genotype import random_genotype, GENE_MIN, GENE_MAX


def test_random_genotype_is_valid():
    rng = random.Random(1)
    for _ in range(100):
        genotype = random_genotype(rng)
        assert len(genotype) == config.N_VERTICES
        for block in genotype:
            assert len(block) == config.GENES_PER_BLOCK
            for g in range(config.GENES_PER_BLOCK):
                assert GENE_MIN[g] <= block[g] <= GENE_MAX[g]