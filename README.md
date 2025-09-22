# Monty Hall Simulation: Pseudorandom vs Cryptographically Secure Random

![monty](https://github.com/user-attachments/assets/e7215ef1-246a-4518-be5a-2c7d84311232)

## Overview

This repo compares the python `random` library (pseudorandom) against the `secrets` library (cryptographically secure) in a Monte Carlo simulation of the Monty Hall problem.

## Results

Both implementations produce statistically identical results:

| Library | 1M Trials Result | Theoretical |
|---------|------------------|-------------|
| `random` (pseudorandom) | 66.6% win rate | 66.7% (2/3) |
| `secrets` (crypto-secure) | 66.7% win rate | 66.7% (2/3) |

## Finding: Pseudorandom is Sufficient

**Why pseudorandom works well for statistical simulations:**

- **Statistical equivalence**: Both generators produce uniformly distributed numbers that are indistinguishable for probability calculations
- **Law of Large Numbers**: With sufficient trials, both converge to the theoretical probability regardless of randomness "quality"
- **Mathematical determinism**: The Monty Hall outcome depends on the logical structure of probability, not true randomness

**Practical advantages of pseudorandom (`random`) over crypto-secure (`secrets`):**

- **Performance**: Significantly faster for large-scale simulations
- **Reproducibility**: Can use `random.seed()` for consistent results across runs
- **Appropriate security level**: Statistical simulations don't require cryptographic unpredictability

## Conclusion

This experiment demonstrates that pseudorandom number generators are not just adequate but functionally equivalent to true random sources for Monte Carlo simulations. 

The choice between `random` and `secrets` should be based on use case: use `secrets` for security-critical applications (passwords, keys, tokens) and `random` for scientific simulations, games, and statistical analysis.
