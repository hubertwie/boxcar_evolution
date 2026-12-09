import json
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
    best_genotypes = []

    for epoch in range(config.EPOCHS):
        fits = [evaluate(ind, terrain) for ind in pop]
        best_fit = max(fits)
        avg_fit = sum(fits) / len(fits)
        best_genotype = pop[fits.index(best_fit)]

        best_fits.append(best_fit)
        avg_fits.append(avg_fit)
        best_genotypes.append([block[:] for block in best_genotype])

        print(f"Epoka {epoch + 1}/{config.EPOCHS} | Najlepszy: {best_fit:.2f} | Średnia: {avg_fit:.2f}")
        pop = evolve(pop, fits, rng)

    data = {
        "best_fits": best_fits,
        "avg_fits": avg_fits,
        "best_genotypes": best_genotypes,
    }
    with open("results.json", "w") as f:
        json.dump(data, f, indent=2)
    return

def main():
    run_experiment() 

if __name__ == "__main__":
    main()