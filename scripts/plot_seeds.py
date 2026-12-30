import json
import matplotlib.pyplot as plt
import config


def plot_runs(ax, runs, key, label, color):
    for run in runs:
        ax.plot(range(1, len(run[key]) + 1), run[key], color=color, linewidth=0.6, alpha=0.5)

    avg = []
    low = []
    high = []
    for epoch in range(len(runs[0][key])):
        values = [run[key][epoch] for run in runs]
        avg.append(sum(values) / len(values))
        low.append(min(values))
        high.append(max(values))

    epochs = range(1, len(avg) + 1)
    ax.plot(epochs, avg, label=label, color=color, linewidth=2)
    ax.fill_between(epochs, low, high, color=color, alpha=0.2)


def plot_variant(v, k, m):
    name = f"evo_v{v}_k{k}_m{m}"
    with open(f"results/{name}.json", "r") as f:
        evolution = json.load(f)
    with open(f"results/baseline_v{v}.json", "r") as f:
        baseline = json.load(f)

    print(f"--- {name} ---")
    wins = 0
    for evo, base in zip(evolution, baseline):
        evo_fit = evo["best_fits"][-1]
        base_fit = base["best_fits"][-1]
        if evo_fit > base_fit:
            wins += 1
        print(f"Seed {evo['seed']} | Ewolucja: {evo_fit:.2f} | Losowe: {base_fit:.2f}")
    print(f"Ewolucja lepsza w {wins}/{len(evolution)} przebiegach")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 8), sharex=True)
    plot_runs(ax1, evolution, "best_fits", "Ewolucja (średnia z seedów)", "tab:blue")
    plot_runs(ax1, baseline, "best_fits", "Losowe szukanie (średnia z seedów)", "tab:green")
    ax1.set_title(f"Ewolucja i losowe szukanie, wierzchołki = {v}, k = {k}, mutacja = {m}")
    ax1.set_ylabel("Najlepszy fitness")
    ax1.legend()
    ax1.grid(True)

    plot_runs(ax2, evolution, "diversities", "Różne zachowania (% populacji)", "tab:blue")
    ax2.set_xlabel("Epoka")
    ax2.set_ylabel("Różnorodność [%]")
    ax2.set_ylim(0, 105)
    ax2.legend()
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig(f"results/{name}.png")
    plt.close()


def main():
    for v in config.VERTICES_LIST:
        for k in config.K_LIST:
            for m in config.MUTATION_RATE_LIST:
                plot_variant(v, k, m)


if __name__ == "__main__":
    main()