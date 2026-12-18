# Scientific account

The goal is to learn a pure state's exact unsigned stabilizer subgroup without reconstructing its amplitudes or eigenvalue phases. The central result is a minimax copy law, with separate accounting for the number of input copies participating in a single measurement.

## A connected route

1. [Model and exact statements](model.md) defines the ordered Weyl operators, the gap promise, the additive subgroup of exact symmetries, and the resources counted.
2. [Measurement](measurement.md) derives an ordinary commuting representation of the label group from tensor products of Weyl operators. A modular shear followed by Fourier and computational measurements produces a distribution with a controlled characteristic function.
3. [Copy upper bound](copy_upper.md) translates the distribution by a measured baseline and gives a bound on its mass in every proper subgroup. Generation is tested mathematically by the ranks of prime-primary quotients. The recovery algorithm itself outputs the annihilator of the generated module; it need not know the unknown ranks.
4. [Copy lower bound](copy_lower.md) uses actual pure states in the given local dimension, not general hidden-subgroup oracles. A subspace-indexed family forces a cost proportional to the number of sites divided by the gap, a product family across prime factors forces a logarithmic cost in their number, and binary discrimination supplies the confidence dependence. These arguments allow arbitrary collective measurements.
5. [Restricted coherent width](width.md) determines the least length of a primitive scalar-coefficient vector that cancels the Weyl multiplication phase. This is a classification of a construction, not an unrestricted lower bound on measurement width.
6. [Fresh primitive extraction and learning width](primitive_extraction.md) relates the companion fresh-packet problem to this classification: small-system four-copy witnesses, an arbitrary-POVM no-go at dimension eight for at least five sites, and a direct fresh five-copy sampler. The full subgroup-learning theorem and its scope remain unchanged.

## How the mechanisms meet

The upper bound separates three resources. The quantum measurement needs a small block of input copies; the number of blocks depends on the gap and the ranks of primary quotients; the final arithmetic reconstructs the subgroup generators over a finite ring. Counting the number of subgroup chains or possible hyperplanes pays unnecessary factors in the local dimension. Instead, every subgroup failure entails a missing direction in a primary quotient, and each unsaturated quotient has a uniform chance of increasing rank on the next sample.

The lower bound explains why the remaining costs cannot be eliminated merely by measuring more copies coherently at once. Small components of the state carry information about the exact subgroup, independent prime factors can carry independent hidden bits, and a high-confidence answer requires distinguishing nearly parallel states.

The [worked example](../learning/WORKED_EXAMPLE.md) exhibits a non-field instance where the output coordinates and baseline differences can be followed explicitly. The [related-work account](../references/RELATED_WORK.md) sets out the established measurement and information-theoretic ingredients and the precise extent of the comparisons. The [verification route](../verification/README.md) supplies checks for finite instances, while the linked scientific pages give the general arguments.
