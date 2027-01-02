N_VERTICES = 8          # liczba wierzcholkow nadwozia (8 lub 12)
GENES_PER_BLOCK = 4     # [promien_wierzcholka, obecnosc_kola, promien_kola, moment_kola]

VERTEX_RADIUS_MIN = 15.0
VERTEX_RADIUS_MAX = 50.0
WHEEL_RADIUS_MIN = 5.0
WHEEL_RADIUS_MAX = 25.0
TORQUE_MIN = 0.0
TORQUE_MAX = 100.0
WHEEL_PRESENT_THRESHOLD = 0.5   # obecnosc_kola > 0.5 -> kolo istnieje

# ---------- fizyka ----------
GRAVITY = (0, -900)     # pymunk: oska y rosnie w gore
DT = 1.0 / 60.0         # staly krok symulacji
SIM_TIME = 15.0         # sekundy wirtualnego czasu
BODY_DENSITY = 0.001
WHEEL_DENSITY = 0.001
WHEEL_FRICTION = 1.5
MOTOR_SPEED = 300.0     # docelowa predkosc obwodowa kola [px/s] (taka sama dla kazdego kola)
TORQUE_SCALE = 2000.0   # max_force silnika = moment_kola * TORQUE_SCALE

# ---------- trasa ----------
TERRAIN_SEED = 1        # jedna, stala trasa dla wszystkich przebiegow
TERRAIN_LENGTH = 10000   # px
TERRAIN_STEP_MIN = 10   # minimalna odleglosc miedzy punktami terenu
TERRAIN_STEP_MAX = 50   # maksymalna odleglosc miedzy punktami terenu
FLAT_START = 300        # poczatkowy plaski odcinek [px]
MAX_SLOPE_DEG = 55      # max nachylenie terenu (plan B: zmniejsz do 0 = plaski teren)
GROUND_Y = 200          # wysokosc bazowa terenu
FINISH_MARGIN = 100     # meta = TERRAIN_LENGTH - FINISH_MARGIN
START_X = 100           # x, w ktorym stawiamy auto

FRICTION = 1.0           # wspolczynnik tarcia terenu (1.0 = normalny, 0.0 = sliski)
FRICTION_CAR = 0.5       # wspolczynnik tarcia nadwozia (1.0 = normalny, 0.0 = sliski)

#----------- ewolucja -------------
K_TOURNAMENT = 7
MUTATION_RATE = 0.05 
MUTATION_STEP = 0.2
ELITE_SIZE = 1
SEED = 2
POP_SIZE = 100
EPOCHS = 50

# ---------- baseline ---------- 
SEEDS = range(1, 11)


# ---------- eksperymenty ----------
VERTICES_LIST = [8, 12]
K_LIST = [2, 7]
MUTATION_RATE_LIST = [0.05, 0.1, 0.2]

# ---------- poprawki fizyki po bugu ----------
SUBSTEPS = 4          # na ile mniejszych krokow dzielimy jedna klatke
MAX_SPEED = 2000.0    # szybsze auto = blad fizyki, konczymy symulacje