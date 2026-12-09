import json
import matplotlib.pyplot as plt


def main():
    with open("results.json", "r") as f:
        data = json.load(f)

    best_fits = data["best_fits"]
    avg_fits = data["avg_fits"]
    epochs = list(range(1, len(best_fits) + 1))

    plt.figure(figsize=(8, 5))
    plt.plot(epochs, best_fits, label="Najlepszy osobnik", linewidth=2)
    plt.plot(epochs, avg_fits, label="Średnia populacji", linestyle="--")

    plt.title("Postęp ewolucji pojazdu")
    plt.xlabel("Epoka")
    plt.ylabel("Fitness")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("wykres_postepu.png")
    plt.show()


if __name__ == "__main__":
    main()