# Learning prime symmetries with shared erasures

For fixed detection yield 0 < p < 1, the shot cost has order p^(−n) ln(ℓ/δ)/ε. All prime factors share the very same site mask.

## Why a common detector mask still costs a logarithm

A packet returns one character label per detected site. Every prime component of a site arrives together or is erased together. The key distinction is between when a complete packet arrives and which prime components carry information within it.

### A dimension-six test

On three copies choose coefficients (1,1,2). The multiplier in the product of two raw tensor Weyls is raised to 1² + 1² + 2² = 6, so it disappears modulo six. The first coefficient preserves the expectation gap on every false direction. In the Chinese remainder basis, the physical phase operator has exponents one modulo two and two modulo three. The corresponding character labels use the dual rescaling.

In each prime dimension take the same maximally entangled vector on two sites. Mix its projector with weight ε of the normalized positive-eigenspace projector of either X ⊗ X or (XZ) ⊗ (XZ⁻¹). Both choices fix the common vector. The mixtures have different exact unsigned groups, but either one-site marginal is maximally mixed. A complete packet can distinguish their laws through the character for X ⊗ X. Its mean has modulus one in the first case and smaller modulus in the second.

### Conditioning before counting

Choose the hidden alternatives independently across primes. Given K complete packets, a prime has probability (1−ε)^(3K) of receiving only the common vector on every complete packet. Those events are independent conditional on the masks. Every such hidden bit remains fair even if the mixture flags are revealed. This explains the logarithmic cost of obtaining all components at the requested confidence.

For the upper bound, incomplete packets still help. On each visible prefix, previously learned symmetries restrict the candidates by commutation. A new difference against a fixed baseline removes a dimension with probability at least ε/2 whenever a false candidate remains. Tracking dimension avoids a dependence on the largest prime. The result assumes independent site erasures at fixed yield, squarefree dimension, symmetry dimension n−1 per field and the fixed phase-cancelling measurement.

## Proof and checks

The [full derivation in Erased-Bell-Sampling](https://github.com/GoGoKo699/Erased-Bell-Sampling/blob/8a975cc94822700c64fc263e01dabf364d2e37de/science/shared-erasures.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost/tree/3b328d54e73be794c61cba83ffa0c17cf839923b/science) supplies the starting model here.

Run `python3 verification/check_shared_erasures.py` from the repository root to [check the finite example](../verification/check_shared_erasures.py). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
