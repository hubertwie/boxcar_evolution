**PLIKI**

config.py – wszystkie stałe projektu w jednym miejscu z opisem

boxcar/genotype.py – losowanie genotypu (8 bloków po 4 geny) i przycinanie genów do zakresów (potrzebne po mutacjach)

boxcar/terrain.py – generowanie trasy z seeda i pozycja mety

boxcar/physics.py – zamiana genotypu na auto w Pymunku i evaluate() zwracające fitness

scripts/demo_one_car.py – animacja jednego losowego auta

scripts/demo_manual_car.py – animacja auta o genotypie wpisanym ręcznie w pliku

tests/test_genotype.py – sprawdza, że losowy genotyp jest zawsze poprawny

tests/test_determinism.py – sprawdza, że ten sam genotyp i trasa dają zawsze ten sam wynik

boxcar/evolution.py - selekcja turniejowa, krzyżowanie, mutacja i tworzenie kolejnej epoki

scripts/run_experiment.py - główna pętla ewolucyjna z zapisem wyników i najlepszych genotypów do results.json

scripts/plot_results.py - rysowanie wykresów postępu (najlepszy i średni fitness) na podstawie results.json

scripts/demo_best_cars.py - animacja najlepszych pojazdów w oknie Pygame na podstawie results.json (gdy zwiększymy ilość epok to wyświetlać np. co 5 epokę).

**URUCHAMIANIE**

python -m pytest

python -m scripts.demo_one_car

python -m scripts.demo_our_car

python -m scripts.demo_best_cars

python -m scripts.plot_results

python -m scripts.run_experiment

python -m scripts.plot_seeds
