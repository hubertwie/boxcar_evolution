import json
import random
import matplotlib.pyplot as plt
import config
from boxcar.genotype import random_genotype
from boxcar.physics import evaluate
from boxcar.terrain import make_terrain

N_VERTICES = 8
N_RANDOM = 100


def average(numbers):
    return sum(numbers) / len(numbers)

def test_on_old_track(cars, old_track):
    results = []
    for car in cars:
        results.append(evaluate(car, old_track))
    return results

def test_on_new_tracks(cars, new_tracks):
    results = []
    for car in cars:
        distances = []
        for track in new_tracks:
            distances.append(evaluate(car, track))
        results.append(average(distances))
    return results


def main():
    with open("results/evo_v8_k7_m0.2.json", "r") as f:
        evolution = json.load(f)
    with open("results/baseline_v8.json", "r") as f:
        baseline = json.load(f)

    evo_cars = []
    for run in evolution:
        evo_cars.append(run["best_genotypes"][-1])

    best_random_cars = []
    for run in baseline:
        best_random_cars.append(run["best_genotype"])

    rng = random.Random(1000)
    random_cars = []
    for i in range(N_RANDOM):
        random_cars.append(random_genotype(rng, N_VERTICES))

    old_track = make_terrain()
    new_tracks = []
    for seed in range(101, 121):
        new_tracks.append(make_terrain(seed))

    evo_old = test_on_old_track(evo_cars, old_track)
    evo_new = test_on_new_tracks(evo_cars, new_tracks)
    best_random_old = test_on_old_track(best_random_cars, old_track)
    best_random_new = test_on_new_tracks(best_random_cars, new_tracks)
    random_old = test_on_old_track(random_cars, old_track)
    random_new = test_on_new_tracks(random_cars, new_tracks)

    print(f"Ewolucja | stara trasa: {average(evo_old):.2f} | nowe trasy: {average(evo_new):.2f}")
    for i in range(len(evolution)):
        seed = evolution[i]["seed"]
        print(f"   Seed {seed} | stara: {evo_old[i]:.2f} | nowe: {evo_new[i]:.2f}")
    print(f"Najlepsze losowe | stara trasa: {average(best_random_old):.2f} | nowe trasy: {average(best_random_new):.2f}")
    print(f"Zwykłe losowe | stara trasa: {average(random_old):.2f} | nowe trasy: {average(random_new):.2f}")

    names = ["Ewolucja", "Najlepsze losowe", "Zwykłe losowe"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5), sharey=True)

    ax1.boxplot([evo_old, best_random_old, random_old])
    ax1.set_xticks([1, 2, 3], names)
    ax1.set_title("Trasa z ewolucji")
    ax1.set_ylabel("Dystans [px]")
    ax1.grid(True)

    ax2.boxplot([evo_new, best_random_new, random_new])
    ax2.set_xticks([1, 2, 3], names)
    ax2.set_title("Średnia z 20 nowych tras")
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig("results/nowe_trasy.png")
    plt.show()


if __name__ == "__main__":
    main()