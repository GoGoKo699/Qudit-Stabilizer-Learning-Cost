# Qudit Stabilizer Learning Cost

**How many copies of an unknown qudit state are needed to learn all of its exact unsigned Weyl symmetries?** The optimal copy bound is independent of the prime exponents and prime sizes of the local dimension, and can be attained while measuring at most five copies together.

Let the input be independent copies of an unknown pure state $`|\psi\rangle`$ on $`n`$ qudits, each of dimension $`d`$. Write $`P_{v,w}=X^v Z^w`$ for the product Weyl operator with label $`(v,w)\in\mathbb Z_d^{2n}`$. The target is the exact unsigned stabilizer subgroup

```math
L=\{(v,w):|\langle\psi|P_{v,w}|\psi\rangle|=1\}.
```

The promise separates all other labels from exact symmetries by an amplitude gap: $`|\langle\psi|P_{v,w}|\psi\rangle|\lt 1-\varepsilon`$ for every $`(v,w)\notin L`$. The state need not be a stabilizer state.

## [Learning prime symmetries with shared erasures](science/shared-erasures.md)

For fixed detection yield 0 < p < 1, the shot cost has order p^(−n) ln(ℓ/δ)/ε. All prime factors share the very same site mask. The [joint analysis](science/shared-erasures.md) connects this model with [Erased-Bell-Sampling](https://github.com/GoGoKo699/Erased-Bell-Sampling).

## Principal results

Let the number of distinct prime factors of $`d`$ be $`\ell`$. For $`d\ge2`$, $`n\ge1`$, $`0\lt\varepsilon\le1/16`$, and failure probability $`0\lt\delta\le1/4`$, the minimax number of supplied state copies for exact recovery of $`L`$ obeys

```math
T_*(n,d,\varepsilon,\delta)
=\Theta\!\left(\frac{n+\ln(\ell/\delta)}{\varepsilon}\right).
```

The implicit constants are absolute. The lower bound allows arbitrary joint measurements on all copies. The upper bound uses a fixed measurement on a small block of identical copies, a reusable classical baseline, and subgroup generation. Its quantum operations consist of modular controlled additions and single-qudit Fourier measurements.

| Local dimension | Minimum coherent copies |
|---|---:|
| 8 divides d | 5 |
| 4 divides d, but 8 does not | 4 |
| 4 does not divide d, and an odd prime divisor is 3 modulo 4 | 3 |
| Otherwise | 2 |

This arithmetic classification applies to primitive scalar-coefficient measurements, not all possible joint quantum measurements. The constant-width sampling principle draws on prior work; the [related-work account](references/RELATED_WORK.md) distinguishes the copy-complexity theorem, the direct implementation, and the measurement-class result from earlier stabilizer-learning algorithms.

## Companion result: fresh primitive-label extraction

The [Stabilizer Generator Copy Threshold](https://github.com/GoGoKo699/Stabilizer-Generator-Copy-Threshold) studies a different task: one fresh packet of identical copies of a pure stabilizer state with a free maximal isotropic module, returning one primitive label or failure with no wrong outputs. At dimension eight, four-copy measurements have positive conclusive probability on one and two qudits, yet every unambiguous joint POVM on four copies has zero conclusive probability at five or more qudits. A separate direct five-copy sampler gives primitive-label success probability $`1-2^{-n}`$ for every local dimension $`2^e`$, $`e\ge3`$.

The [model comparison](science/primitive_extraction.md) explains the exact fresh-packet threshold of five for dimension eight and at least five sites, the small-system witnesses, and why these results do not establish unrestricted coherent-width optimality for subgroup learning. The table above remains the arithmetic classification of the specified tensor-character architecture.

## Read the science

Start with the [scientific route](science/README.md) and [model and exact claims](science/model.md). The measurement cancels the Weyl multiplication phase, producing a classical outcome distribution; a baseline subtraction yields samples in the annihilator of $`L`$. Prime-primary quotient ranks then control how many samples are needed, while hard families of genuine qudit states establish the matching lower bounds.

| To inspect | Read |
|---|---|
| Input access, promise, target and theorem | [Model](science/model.md) |
| Commuting measurements and a direct circuit | [Measurement](science/measurement.md) |
| Anti-concentration, quotient generation and confidence | [Copy upper bound](science/copy_upper.md) |
| Physical hard instances and limits on arbitrary measurements | [Copy lower bound](science/copy_lower.md) |
| Exact arithmetic classification in the specified measurement class | [Coherent width](science/width.md) |
| Fresh primitive-label threshold versus subgroup-learning width | [Companion comparison](science/primitive_extraction.md) |
| Established ingredients and nearby results | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the project

The single educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. The [educational bridge](learning/ANCHOR.md) maps relevant sections of the author's available manuscript to the project's notation and proof ingredients. The [30-milestone map](learning/MILESTONES.md) connects Weyl operators, Fourier sampling, finite-module generation and information-theoretic converses. The [worked example](learning/WORKED_EXAMPLE.md) shows the full measurement and subgroup recovery for an eight-level qudit.

Use the [learning route](learning/README.md) for self-directed study or the [LLM reading guide](llms.txt) for direct navigation to particular claims.

## Reproduce the finite checks

From the repository root, using Python 3.11 or later:

```sh
python -m pip install -r verification/requirements.txt
python verification/check_science.py
python verification/check_fresh_sampler.py
```

The deterministic diagnostics examine coefficient minima, the shear measurement, finite subgroup generation, strict-gap hard instances, information and discrimination bounds, and the companion direct sampler on selected free stabilizers. See [verification](verification/README.md) for the exact scope and dependencies. The checks support the finite ingredients; the analytic arguments establish the asymptotic theorem.

## Scope

The task is exact *unsigned subgroup* recovery under the stated gap, not signed stabilizer-state tomography, approximate symmetry finding, or state-preparation-oracle learning. Total copies and simultaneous coherent input copies are different resources. The native circuit counts modular controlled additions and qudit Fourier transformations; classical prime decomposition and coefficient preparation are separate preprocessing costs, not quantum sample costs. No universal optimality claim is made for coherent width, and no hardware execution time or general query-oracle speedup is asserted.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
