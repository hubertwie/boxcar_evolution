import json
import matplotlib.pyplot as plt
import config


def main():
    with open("results.json", "r") as f:
        data = json.load(f)

    best_fits = data["best_fits"]
    avg_fits = data["avg_fits"]
    diversities = data["diversities"]
    seed = data.get("seed", "?")
    epochs = list(range(1, len(best_fits) + 1))

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True)

    ax1.plot(epochs, best_fits, label="Najlepszy osobnik", linewidth=2)
    ax1.plot(epochs, avg_fits, label="Średnia populacji", linestyle="--")
    with open(f"results/baseline_v{config.N_VERTICES}.json", "r") as f:
        baseline = json.load(f)
    for run in baseline:
        if run["seed"] == seed:
            fits = run["best_fits"]
            ax1.plot(range(1, len(fits) + 1), fits, label="Losowe szukanie", linestyle=":")
    ax1.set_title(f"Postęp ewolucji pojazdu (seed = {seed})")
    ax1.set_ylabel("Fitness")
    ax1.legend()
    ax1.grid(True)

    ax2.plot(epochs, diversities, label="Różne zachowania (% populacji)", color="green", linewidth=2)
    ax2.set_xlabel("Epoka")
    ax2.set_ylabel("Różnorodność [%]")
    ax2.set_ylim(0, 105)
    ax2.legend()
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig("wykres_postepu.png")
    plt.show()


if __name__ == "__main__":
    main()