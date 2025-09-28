import random
import sys
from typing import Dict, List
import matplotlib.pyplot as plt

SUMS: List[int] = list(range(2, 13))

# Аналітичні ймовірності для двох чесних кубиків (частки від 1.0):
ANALYTICAL: Dict[int, float] = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}


def simulate_rolls(n_rolls: int, seed: int | None = 42) -> Dict[int, int]:
    """Монте-Карло: кидаємо два кубики n_rolls разів, рахуємо частоти сум."""
    if seed is not None:
        random.seed(seed)
    counts = {s: 0 for s in SUMS}
    for _ in range(n_rolls):
        s = random.randint(1, 6) + random.randint(1, 6)
        counts[s] += 1
    return counts


def probs_from_counts(counts: Dict[int, int]) -> Dict[int, float]:
    total = sum(counts.values())
    return {s: counts[s] / total for s in SUMS}


def print_table(mc_probs: Dict[int, float], analytical: Dict[int, float]) -> None:
    print("Сума |  Монте-Карло  |  Аналітично  |  Різниця (п.п.)")
    print("-----+---------------+---------------+-----------------")
    for s in SUMS:
        mc = mc_probs[s] * 100
        an = analytical[s] * 100
        diff = mc - an
        print(f"{s:>4} | {mc:>8.2f}%     | {an:>8.2f}%     | {diff:+8.2f}")


def plot_probs(
    mc_probs: Dict[int, float],
    analytical: Dict[int, float],
    filename: str = "dice_monte_carlo.png",
) -> None:
    sums = SUMS
    mc = [mc_probs[s] for s in sums]
    an = [analytical[s] for s in sums]

    x = range(len(sums))
    width = 0.4

    plt.figure(figsize=(9, 5))
    plt.bar([xi - width / 2 for xi in x], mc, width=width, label="Монте-Карло")
    plt.bar([xi + width / 2 for xi in x], an, width=width, label="Аналітично")
    plt.xticks(list(x), sums)
    plt.ylabel("Імовірність")
    plt.title("Ймовірності сум при киданні двох кубиків: Монте-Карло vs Аналітика")
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    try:
        plt.show()
    except Exception:
        # Якщо середовище без GUI — просто збережемо файл
        pass


def main():
    # Кількість кидків можна передати як аргумент командного рядка, напр.: python task_7.py 200000
    try:
        n_rolls = int(sys.argv[1]) if len(sys.argv) > 1 else 200_000
    except ValueError:
        n_rolls = 200_000

    counts = simulate_rolls(n_rolls)
    mc_probs = probs_from_counts(counts)

    print(f"Кількість кидків: {n_rolls}")
    print_table(mc_probs, ANALYTICAL)

    # Проста перевірка адекватності: Монте-Карло близько до аналітики (похибка не більше ~1.5 п.п. для 200k спроб)
    for s in SUMS:
        assert (
            abs(mc_probs[s] - ANALYTICAL[s]) < 0.015
        ), "Ймовірності занадто далеко від аналітичних — збільшіть n_rolls."

    plot_probs(mc_probs, ANALYTICAL)


if __name__ == "__main__":
    main()
