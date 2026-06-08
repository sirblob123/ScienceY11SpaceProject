
import random
import itertools
import math

# ============================================================
# CONFIGURATION
# ============================================================

GRID_SIZE = 20
N_CELLS = GRID_SIZE * GRID_SIZE

filters = {
    "F1": 160,  # 40%
    "F2": 160,  # 40%
    "F3": 80,   # 20%
    "F4": 80,   # 20%
    "F5": 40    # 10%
}

probabilities = {
    "F1": 0.40,
    "F2": 0.40,
    "F3": 0.20,
    "F4": 0.20,
    "F5": 0.10
}

ITERATIONS = 100000

# ============================================================
# INITIAL RANDOM FILTERS
# ============================================================

cells = list(range(N_CELLS))

mask = {}

for f, count in filters.items():
    mask[f] = set(random.sample(cells, count))

# ============================================================
# COMBINATIONS
# ============================================================

all_combos = []

names = list(filters.keys())

for r in range(1, len(names) + 1):
    for combo in itertools.combinations(names, r):
        all_combos.append(combo)

# ============================================================
# SCORING FUNCTION
# ============================================================

def score(mask):

    total = 0.0

    for combo in all_combos:

        expected_prob = 1.0

        for f in combo:
            expected_prob *= probabilities[f]

        expected = expected_prob * N_CELLS

        overlap = set.intersection(*(mask[f] for f in combo))

        actual = len(overlap)

        total += (actual - expected) ** 2

    return total

# ============================================================
# OPTIMIZATION
# ============================================================

best_score = score(mask)

print("Initial score:", best_score)

for step in range(ITERATIONS):

    f = random.choice(names)

    inside = random.choice(tuple(mask[f]))
    outside = random.choice(tuple(set(cells) - mask[f]))

    mask[f].remove(inside)
    mask[f].add(outside)

    new_score = score(mask)

    if new_score < best_score:
        best_score = new_score

        if step % 1000 == 0:
            print(step, best_score)

    else:
        mask[f].remove(outside)
        mask[f].add(inside)

print("\nFinal score:", best_score)

# ============================================================
# REPORT
# ============================================================

print("\nCOMBINATION ACCURACY\n")

for combo in all_combos:

    expected_prob = 1.0

    for f in combo:
        expected_prob *= probabilities[f]

    expected = expected_prob * N_CELLS

    overlap = set.intersection(*(mask[f] for f in combo))

    actual = len(overlap)

    print(
        combo,
        "expected =",
        round(expected, 2),
        "actual =",
        actual,
        "error =",
        round(actual - expected, 2)
    )

# ============================================================
# OUTPUT COORDINATES
# ============================================================

for f in names:

    print("\n" + "=" * 60)
    print(f)
    print("=" * 60)

    coords = []

    for idx in sorted(mask[f]):
        row = idx // GRID_SIZE + 1
        col = idx % GRID_SIZE + 1
        coords.append((row, col))

    print("\nCoordinates:\n")
    print(coords)

# ============================================================
# ASCII GRIDS
# ============================================================

for f in names:

    print("\n" + "=" * 60)
    print(f"GRID {f}")
    print("=" * 60)

    for r in range(GRID_SIZE):

        row_chars = []

        for c in range(GRID_SIZE):

            idx = r * GRID_SIZE + c

            if idx in mask[f]:
                row_chars.append("O")
            else:
                row_chars.append("X")

        print(" ".join(row_chars))
