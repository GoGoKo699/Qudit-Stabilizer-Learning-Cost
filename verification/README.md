# Reproducible scientific diagnostics

Run from the repository root, using Python 3.11 or later:

```sh
python -m pip install -r verification/requirements.txt
python verification/check_science.py
python verification/check_fresh_sampler.py
```

The deterministic script checks:

- The arithmetic minimum coherent-copy width for the **scalar coefficient class**, including both first-coefficient-one and primitive coefficient vectors, for every local dimension from 2 through 100.
- The direct modular-shear and Fourier measurement's characteristic function against the product of Weyl moments on 15 random complex states, including two-qudit entangled states.
- The strict gap and exact unsigned stabilizer subgroup of the lower-bound family on selected prime powers, including a nonzero relative phase.
- The Chinese remainder theorem (CRT) decomposition of Weyl moments and strict-gap binary families on selected composite local dimensions.
- Primary quotient generation (the Frattini criterion) for every subgroup of a small non-free module, and the probability bound for every proper subgroup and supported baseline outcome in four finite sampler instances.
- The excitation-count dephasing, sector dimension bound, and Holevo bound on three subspaces for up to four copies.
- The tensor-product Helstrom dual feasibility and matching product-measurement success for small binary product ensembles.

The separate fresh-sampler diagnostic checks the stronger integer coefficient conditions at powers of two up through exponent 64, and compares the computed product Weyl moments and Fourier probabilities with their analytic indicator and uniform-annihilator forms on selected free stabilizer states with unknown eigenphases, including a two-qudit entangled input. This tests the direct fresh primitive sampler discussed in the [companion comparison](../science/primitive_extraction.md); the companion repository owns the exact four-copy span and witness checks.

These are finite numerical and exact combinatorial diagnostics. They do not prove the asymptotic sample-complexity theorem, certify all dimensions, establish unrestricted measurement-width optimality, or measure hardware wall-clock costs. The proof and its resource scope are in the [scientific account](../science/).
