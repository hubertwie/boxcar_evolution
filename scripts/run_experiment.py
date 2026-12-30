import json
import os
import random
from boxcar.terrain import make_terrain
import config
from boxcar.genotype import *
from boxcar.physics import evaluate
def run_experiment(seed = config.SEED):
    rng = random.Random(seed)
    pop = [random_genotype(rng, None) for _ in range(config.POP_SIZE)]
    terrain = make_terrain()

    best_fits = []
    avg_fits = []
    diversities = []
    best_genotypes = []

    for epoch in range(config.EPOCHS):
        fits = [evaluate(ind, terrain) for ind in pop]
        best_fit = max(fits)
        avg_fit = sum(fits) / len(fits)
        best_genotype = pop[fits.index(best_fit)]

        behaviors = {(round(f / 25) * 25, sum(1 for b in ind if b[1] > 0.5)) for ind, f in zip(pop, fits)}
        diversities.append(len(behaviors) / len(pop) * 100)

        best_fits.append(best_fit)
        avg_fits.append(avg_fit)
        best_genotypes.append([block[:] for block in best_genotype])

        print(f"Seed {seed} | Epoka {epoch + 1}/{config.EPOCHS} | Najlepszy: {best_fit:.2f} | Średnia: {avg_fit:.2f}")
        pop = evolve(pop, fits, rng)

    data = {
        "seed": seed,
        "best_fits": best_fits,
        "avg_fits": avg_fits,
        "diversities": diversities,
        "best_genotypes": best_genotypes,
    }
    return data

def main():
    os.makedirs("results", exist_ok=True)
    file_name = f"results/evo_k{config.K_TOURNAMENT}_m{config.MUTATION_RATE}.json"
    results = []
    for seed in config.SEEDS:
        data = run_experiment(seed)
        results.append(data)
        with open(file_name, "w") as f:
            json.dump(results, f, indent=2)
        if seed == config.SEED:
            with open("results.json", "w") as f:
                json.dump(data, f, indent=2)

if __name__ == "__main__":
    main()