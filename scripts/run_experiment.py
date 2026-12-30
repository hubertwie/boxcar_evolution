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

def run_variant(v, k, m, save_main):
    config.N_VERTICES = v
    config.K_TOURNAMENT = k
    config.MUTATION_RATE = m
    print(f"--- wierzcholki = {v}, k = {k}, mutacja = {m} ---")

    results = []
    for seed in config.SEEDS:
        data = run_experiment(seed)
        results.append(data)
        with open(f"results/evo_v{v}_k{k}_m{m}.json", "w") as f:
            json.dump(results, f, indent=2)
        if save_main and seed == config.SEED:
            with open("results.json", "w") as f:
                json.dump(data, f, indent=2)

def main():
    os.makedirs("results", exist_ok=True)
    main_variant = (config.N_VERTICES, config.K_TOURNAMENT, config.MUTATION_RATE)
    for v in config.VERTICES_LIST:
        for k in config.K_LIST:
            for m in config.MUTATION_RATE_LIST:
                run_variant(v, k, m, (v, k, m) == main_variant)

if __name__ == "__main__":
    main()