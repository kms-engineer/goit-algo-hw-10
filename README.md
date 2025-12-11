# Algorithms Homework 10

## Task 1: Production Optimization

Using PuLP library to maximize beverage production (Lemonade and Fruit Juice) given resource constraints.

### Results:
- **Lemonade:** 30 units
- **Fruit Juice:** 20 units
- **Total Production:** 50 units
---

## Task 2: Monte Carlo Integration

Computing the definite integral of **f(x) = x² + 2x + 5** on the interval **[0, 2]** using the Monte Carlo method.

### Analytical Solution:
```
F(x) = x³/3 + x² + 5x   (antiderivative)

∫₀² (x² + 2x + 5) dx = F(2) - F(0)
                     = (8/3 + 4 + 10) - 0
                     = 50/3
                     ≈ 16.6667
```

### Results Comparison:

| Method | Result |
|--------|--------|
| Analytical | 16.6667 |
| SciPy quad | 16.6667 |
| Monte Carlo (N=100) | ~14-17 |
| Monte Carlo (N=1,000) | ~16.5-16.8 |
| Monte Carlo (N=10,000) | ~16.6 |
| Monte Carlo (N=100,000) | ~16.66 |
| Monte Carlo (N=1,000,000) | ~16.666 |

### Conclusions:

1. Monte Carlo successfully approximates the integral. More points = more accuracy. To reduce error by 10x, need 100x more points.

2. SciPy quad is more accurate for simple functions.

3. For simple polynomials, analytical solution is preferable (exact result). Monte Carlo is useful for complex/high-dimensional integrals.
