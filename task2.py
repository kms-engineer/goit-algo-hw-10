import os
import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

LOWER_BOUND = 0
UPPER_BOUND = 2


def f(x):
    return x ** 2 + 2 * x + 5


def monte_carlo_integrate(func, a, b, num_samples=10000):
    x_test = np.linspace(a, b, 1000)
    max_y = np.max(func(x_test))

    x_rand = np.random.uniform(a, b, num_samples)
    y_rand = np.random.uniform(0, max_y, num_samples)

    points_under_curve = np.sum(y_rand <= func(x_rand))
    area_ratio = points_under_curve / num_samples

    return (b - a) * max_y * area_ratio


def visualize(func, a, b, num_points=5000, quad_result=None):
    x_test = np.linspace(a, b, 1000)
    max_y = np.max(func(x_test))

    fig, ax = plt.subplots(figsize=(10, 6))

    x_plot = np.linspace(a - 0.5, b + 0.5, 400)
    ax.plot(x_plot, func(x_plot), 'b', linewidth=2, label=r'$f(x) = x^2 + 2x + 5$')

    ix = np.linspace(a, b, 100)
    ax.fill_between(ix, func(ix), color='gray', alpha=0.3, label='Integration area')

    x_rand = np.random.uniform(a, b, num_points)
    y_rand = np.random.uniform(0, max_y, num_points)
    under_curve = y_rand <= func(x_rand)

    hits = np.sum(under_curve)
    mc_estimate = (b - a) * max_y * (hits / num_points)

    ax.scatter(x_rand[under_curve], y_rand[under_curve], c='green', s=1, alpha=0.5,
               label=f'Under curve: {hits}')
    ax.scatter(x_rand[~under_curve], y_rand[~under_curve], c='red', s=1, alpha=0.5,
               label=f'Above curve: {num_points - hits}')

    ax.axvline(x=a, color='gray', linestyle='--', label=f'a = {a}')
    ax.axvline(x=b, color='gray', linestyle='--', label=f'b = {b}')
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    ax.set_title(r'Monte Carlo Integration of $f(x) = x^2 + 2x + 5$ from 0 to 2')
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)

    # Add text box with results
    textstr = f'Points: {num_points}\n'
    textstr += f'Monte Carlo: {mc_estimate:.4f}\n'
    if quad_result:
        textstr += f'SciPy quad: {quad_result:.4f}'
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
    ax.text(0.98, 0.02, textstr, transform=ax.transAxes, fontsize=10,
            verticalalignment='bottom', horizontalalignment='right', bbox=props)

    plt.tight_layout()
    plt.savefig(os.path.join(SCRIPT_DIR, 'monte_carlo_visualization.png'), dpi=150)
    plt.close()


if __name__ == "__main__":
    a, b = LOWER_BOUND, UPPER_BOUND

    print("Function: f(x) = x^2 + 2x + 5")
    print(f"Bounds: [0, 2]\n")

    quad_result, _ = spi.quad(f, a, b)
    print(f"SciPy quad: {quad_result:.6f}")

    print("\nMonte Carlo:")
    for n in [100, 1000, 10000, 100000, 1000000]:
        mc = monte_carlo_integrate(f, a, b, n)
        print(f"  N={n:>7}: {mc:.6f}")

    visualize(f, a, b, quad_result=quad_result)
    print("\nVisualization saved.")
