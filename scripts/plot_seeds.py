import json
import matplotlib.pyplot as plt
import config


def plot_runs(runs, label, color):
    avg = []
    low = []
    high = []
    for epoch in range(len(runs[0]["best_fits"])):
        values = [run["best_fits"][epoch] for run in runs]
        avg.append(sum(values) / len(values))
        low.append(min(values))
        high.append(max(values))

    epochs = range(1, len(avg) + 1)
    plt.plot(epochs, avg, label=label, color=color, linewidth=2)
    plt.fill_between(epochs, low, high, color=color, alpha=0.2)


def main():
    name = f"evo_k{config.K_TOURNAMENT}_m{config.MUTATION_RATE}"
    with open(f"results/{name}.json", "r") as f:
        evolution = json.load(f)
    with open("baseline.json", "r") as f:
        baseline = json.load(f)

    wins = 0
    for evo, base in zip(evolution, baseline):
        evo_fit = evo["best_fits"][-1]
        base_fit = base["best_fits"][-1]
        if evo_fit > base_fit:
            wins += 1
        print(f"Seed {evo['seed']} | Ewolucja: {evo_fit:.2f} | Losowe: {base_fit:.2f}")
    print(f"Ewolucja lepsza w {wins}/{len(evolution)} przebiegach")

    plt.figure(figsize=(8, 5))
    plot_runs(evolution, "Ewolucja (średnia z seedów)", "tab:blue")
    plot_runs(baseline, "Losowe szukanie (średnia z seedów)", "tab:green")
    plt.title(f"Ewolucja i losowe szukanie, k = {config.K_TOURNAMENT}, mutacja = {config.MUTATION_RATE}")
    plt.xlabel("Epoka")
    plt.ylabel("Najlepszy fitness")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"results/{name}.png")
    plt.show()


if __name__ == "__main__":
    main()