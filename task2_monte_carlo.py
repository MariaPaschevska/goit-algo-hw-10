"""
Завдання 2: Обчислення визначеного інтеграла методом Монте-Карло
Функція: f(x) = x^2, інтервал [0, 2]
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

def f(x):
    return x ** 2


def monte_carlo_integral(f, a: float, b: float, n: int = 1_000_000) -> float:
    """
    Метод Монте-Карло для обчислення визначеного інтеграла.

    Алгоритм:
      1. Генеруємо n випадкових точок x ∈ [a, b].
      2. Обчислюємо середнє значення функції.
      3. Множимо на довжину інтервалу (b - a).

    Похибка зменшується як 1/√n.
    """
    x_random = np.random.uniform(a, b, n)
    y_values = f(x_random)
    integral = (b - a) * np.mean(y_values)
    return integral


def plot_results(f, a: float, b: float, n_points: int = 1000):
    """Побудова графіка з позначеною областю інтегрування."""
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = f(x)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y, "r", linewidth=2, label=r"$f(x) = x^2$")

    ix = np.linspace(a, b, 200)
    iy = f(ix)
    ax.fill_between(ix, iy, color="steelblue", alpha=0.35, label="Область інтегрування")

    # Випадкові точки Монте-Карло для візуалізації
    np.random.seed(42)
    x_mc = np.random.uniform(a, b, n_points)
    y_max = f(b)
    y_mc = np.random.uniform(0, y_max, n_points)
    under = y_mc <= f(x_mc)
    ax.scatter(x_mc[under], y_mc[under], s=0.5, color="green", alpha=0.4, label="Точки під кривою")
    ax.scatter(x_mc[~under], y_mc[~under], s=0.5, color="tomato", alpha=0.4, label="Точки над кривою")

    ax.axvline(x=a, color="gray", linestyle="--", linewidth=1)
    ax.axvline(x=b, color="gray", linestyle="--", linewidth=1)
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, f(b) + 0.3])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Метод Монте-Карло: інтеграл f(x) = x² від {a} до {b}")
    ax.legend(loc="upper left", markerscale=8)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("/mnt/user-data/outputs/monte_carlo_plot.png", dpi=150)
    plt.show()
    print("Графік збережено: monte_carlo_plot.png")


def convergence_analysis(f, a: float, b: float, exact: float):
    """Аналіз збіжності методу Монте-Карло при різних n."""
    sample_sizes = [100, 1_000, 10_000, 100_000, 1_000_000]
    results = []
    errors = []

    np.random.seed(0)
    for n in sample_sizes:
        mc = monte_carlo_integral(f, a, b, n)
        results.append(mc)
        errors.append(abs(mc - exact))

    print(f"\n{'n':>10}  {'MC результат':>14}  {'Абс. похибка':>14}")
    print("-" * 44)
    for n, res, err in zip(sample_sizes, results, errors):
        print(f"{n:>10,}  {res:>14.8f}  {err:>14.8f}")


if __name__ == "__main__":
    a, b = 0, 2
    N = 1_000_000

    # --- Метод Монте-Карло ---
    np.random.seed(42)
    mc_result = monte_carlo_integral(f, a, b, N)

    # --- Аналітичний результат: ∫x² dx = x³/3 → (8/3 - 0) = 2.6̄ ---
    analytical = (b ** 3) / 3 - (a ** 3) / 3  # = 8/3

    # --- SciPy quad ---
    quad_result, quad_error = spi.quad(f, a, b)

    print("=" * 50)
    print("  РЕЗУЛЬТАТИ ІНТЕГРУВАННЯ f(x) = x²  [0, 2]")
    print("=" * 50)
    print(f"  Метод Монте-Карло (n={N:,}) : {mc_result:.8f}")
    print(f"  Аналітично (x³/3)          : {analytical:.8f}")
    print(f"  SciPy quad                 : {quad_result:.8f}")
    print(f"  Похибка quad               : {quad_error:.2e}")
    print("-" * 50)
    print(f"  |MC - аналітика|           : {abs(mc_result - analytical):.6f}")
    print(f"  |MC - quad|                : {abs(mc_result - quad_result):.6f}")
    print("=" * 50)

    # --- Аналіз збіжності ---
    print("\n=== Аналіз збіжності Монте-Карло ===")
    convergence_analysis(f, a, b, analytical)

    # --- Графік ---
    plot_results(f, a, b, n_points=2000)