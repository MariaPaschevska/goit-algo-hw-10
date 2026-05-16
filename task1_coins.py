"""
Завдання 1: Касова система — жадібний алгоритм та динамічне програмування
"""

import time

COINS = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount: int) -> dict:
    """
    Жадібний алгоритм видачі решти.
    Час: O(n * k), де n — кількість номіналів, k — кількість монет певного номіналу.
    На практиці — O(n), оскільки для кожного номіналу лише одне ділення.
    """
    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result


def find_min_coins(amount: int) -> dict:
    """
    Динамічне програмування для мінімальної кількості монет.
    Час: O(amount * n), де n — кількість номіналів.
    Пам'ять: O(amount).
    """
    # dp[i] = мінімальна кількість монет для суми i
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    # coin_used[i] = остання монета, використана для суми i
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    # Відновлення результату
    result = {}
    remaining = amount
    while remaining > 0:
        coin = coin_used[remaining]
        result[coin] = result.get(coin, 0) + 1
        remaining -= coin

    return dict(sorted(result.items()))


def benchmark(amount: int):
    """Порівняння часу виконання двох алгоритмів."""
    # Жадібний
    start = time.perf_counter()
    greedy_result = find_coins_greedy(amount)
    greedy_time = time.perf_counter() - start

    # Динамічне програмування
    start = time.perf_counter()
    dp_result = find_min_coins(amount)
    dp_time = time.perf_counter() - start

    print(f"\n{'=' * 55}")
    print(f"Сума: {amount}")
    print(f"{'=' * 55}")
    print(f"Жадібний алгоритм:")
    print(f"    Результат : {greedy_result}")
    print(f"    Монет     : {sum(greedy_result.values())}")
    print(f"    Час       : {greedy_time:.6f} сек")
    print(f"Динамічне програмування:")
    print(f"    Результат : {dp_result}")
    print(f"    Монет     : {sum(dp_result.values())}")
    print(f"    Час       : {dp_time:.6f} сек")


if __name__ == "__main__":
    # Базовий приклад із завдання
    print("\n=== Базовий приклад: сума 113 ===")
    print("Жадібний  :", find_coins_greedy(113))
    print("Динам. пр.:", find_min_coins(113))

    # Порівняння продуктивності
    print("\n=== Порівняння продуктивності ===")
    for amount in [113, 1_000, 10_000, 100_000]:
        benchmark(amount)