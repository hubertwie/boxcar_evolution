**PLIKI**

config.py – wszystkie stałe projektu w jednym miejscu z opisem

boxcar/genotype.py – losowanie genotypu (8 bloków po 4 geny) i przycinanie genów do zakresów (potrzebne po mutacjach)

boxcar/terrain.py – generowanie trasy z seeda i pozycja mety

boxcar/physics.py – zamiana genotypu na auto w Pymunku i evaluate() zwracające fitness

scripts/demo_one_car.py – animacja jednego losowego auta

scripts/demo_manual_car.py – animacja auta o genotypie wpisanym ręcznie w pliku

tests/test_genotype.py – sprawdza, że losowy genotyp jest zawsze poprawny

tests/test_determinism.py – sprawdza, że ten sam genotyp i trasa dają zawsze ten sam wynik

**URUCHAMIANIE**

python -m pytest

python -m scripts.demo_one_car

python -m scripts.demo_manual_car
