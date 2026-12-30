import json
import os
import random
import config
from boxcar.genotype import random_genotype
from boxcar.physics import evaluate
from boxcar.terrain import make_terrain


def random_search(seed, terrain):
    rng = random.Random(seed)
    best_fit = 0
    best_genotype = None
    best_fits = []

    for epoch in range(config.EPOCHS):
        for _ in range(config.POP_SIZE):
            genotype = random_genotype(rng)
            fit = evaluate(genotype, terrain)
            if fit > best_fit:
                best_fit = fit
                best_genotype = genotype

        best_fits.append(best_fit)
        print(f"Seed {seed} | {(epoch + 1) * config.POP_SIZE} aut | Najlepszy: {best_fit:.2f}")

    return {"seed": seed, "best_fits": best_fits, "best_genotype": best_genotype}


def main():
    terrain = make_terrain()
    os.makedirs("results", exist_ok=True)
    for v in config.VERTICES_LIST:
        config.N_VERTICES = v
        results = []
        for seed in config.SEEDS:
            results.append(random_search(seed, terrain))
            with open(f"results/baseline_v{v}.json", "w") as f:
                json.dump(results, f, indent=2)


if __name__ == "__main__":
    main()