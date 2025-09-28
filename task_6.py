from typing import Dict, List, Tuple

items: Dict[str, Dict[str, int]] = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(
    items: Dict[str, Dict[str, int]], budget: int
) -> Tuple[List[str], int, int]:
    """Жадібний підхід: максимізує співвідношення calories/cost, не перевищуючи бюджет."""
    ranked = sorted(
        items.items(), key=lambda kv: kv[1]["calories"] / kv[1]["cost"], reverse=True
    )
    chosen, total_cal, total_cost = [], 0, 0
    for name, info in ranked:
        c, cal = info["cost"], info["calories"]
        if total_cost + c <= budget:
            chosen.append(name)
            total_cost += c
            total_cal += cal
    return chosen, total_cal, total_cost


def dynamic_programming(
    items: Dict[str, Dict[str, int]], budget: int
) -> Tuple[List[str], int, int]:
    """ДП (0/1 рюкзак): оптимальний набір для максимуму калорій при обмеженні бюджету."""
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    cals = [items[n]["calories"] for n in names]
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        cost_i, cal_i = costs[i - 1], cals[i - 1]
        for b in range(budget + 1):
            best = dp[i - 1][b]
            if cost_i <= b:
                best = max(best, dp[i - 1][b - cost_i] + cal_i)
            dp[i][b] = best

    chosen: List[str] = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            chosen.append(names[i - 1])
            b -= costs[i - 1]
    chosen.reverse()

    total_cal = dp[n][budget]
    total_cost = sum(items[name]["cost"] for name in chosen)
    return chosen, total_cal, total_cost


if __name__ == "__main__":
    # Тестові бюджети
    budgets = [50, 75, 100]

    for B in budgets:
        g_items, g_cal, g_cost = greedy_algorithm(items, B)
        d_items, d_cal, d_cost = dynamic_programming(items, B)

        print(f"\nБюджет = {B}")
        print(f"Жадібний:   вибір={g_items}, калорії={g_cal}, вартість={g_cost}/{B}")
        print(f"Динамічний: вибір={d_items}, калорії={d_cal}, вартість={d_cost}/{B}")

        # Перевірки:
        assert g_cost <= B, "Жадібний перевищив бюджет!"
        assert d_cost <= B, "Динамічний перевищив бюджет!"
        # Динамічний алгоритм не може дати менше калорій, ніж жадібний
        assert d_cal >= g_cal, "Динамічний має бути не гірший за жадібний"
