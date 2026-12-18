# Model and main result

[Overview](../README.md) · [Measurement](measurement.md) · [Upper bound](copy_upper.md) · [Lower bound](copy_lower.md) · [Block width](width.md)

## Input and output

Let $`d\geq2`$ be the known local qudit dimension and $`n\geq1`$ the number of qudits. Write $`R=\mathbb Z_d`$ and $`G=R^{2n}`$. The learner receives independently prepared copies of a fixed unknown pure state $`|\psi\rangle\in(\mathbb C^d)^{\otimes n}`$. Preparation access, an inverse preparation circuit, a description of the state and copies of its conjugate are not supplied.

Let $`\omega=e^{2\pi i/d}`$ and use the raw shift and phase operators

```math
X|j\rangle=|j+1\rangle,\qquad Z|j\rangle=\omega^j|j\rangle.
```

All labels are reduced modulo $`d`$. For $`x=(v,w)\in G`$, define $`P_x=X^vZ^w`$ (also denoted $`W_x=P_x`$ in the learning examples) as the corresponding tensor product on the $`n`$ sites. Unlike a Weyl convention with half phases, this notation makes no distinction between odd and even local dimension. The multiplication and commutation laws are

```math
P_xP_{x'}=\omega^{w\cdot v'}P_{x+x'},\qquad
P_xP_{x'}=\omega^{w\cdot v'-w'\cdot v}P_{x'}P_x.
```

The target is the unsigned stabilizer subgroup

```math
L=L(\psi)=\{x\in G:|\langle\psi|P_x|\psi\rangle|=1\}.
```

For a unitary, attaining expectation magnitude one means that the vector is an eigenvector. The product and inverse of operators having the state as an eigenvector also have it as an eigenvector, so $`L`$ is a subgroup. Closure under integer multiples makes it an $`R`$-submodule. The commutation law shows that $`L`$ is isotropic with respect to the symplectic pairing $`w\cdot v'-w'\cdot v`$: a common eigenvector implies that the commutation phase is one.

The supplied promise gap $`\varepsilon`$ is strict:

```math
|\langle\psi|P_x|\psi\rangle|\lt1-\varepsilon
\quad\text{for every }x\notin L.
```

Given $`\varepsilon,\delta`$, the learner must output generators for the exact subgroup $`L`$ with probability at least $`1-\delta`$ for every promised state. Learning its eigenphases is a different task. Neither nontriviality nor a prescribed size of $`L`$ is assumed.

For subgroup reconstruction we use the ordinary dot pairing instead of the symplectic pairing. For $`S\leq G`$, define

```math
S^{\mathrm{ann}}=\{y\in G:x\cdot y=0\pmod d\text{ for all }x\in S\},
\qquad x\cdot y=v\cdot r+w\cdot s,
```

where $`y=(r,s)`$. This is the character annihilator since the dot pairing parametrizes all characters of $`G`$. The characters trivial on a subgroup identify the dual of its quotient. Consequently $`|S^{\mathrm{ann}}|=|G|/|S|`$ and $`(S^{\mathrm{ann}})^{\mathrm{ann}}=S`$. The two pairings must not be identified without a change of coordinates.

## Uniform copy complexity

Let $`\ell=\ell(d)`$ count distinct prime divisors, without multiplicity, in

```math
d=\prod_{i=1}^{\ell}p_i^{e_i}.
```

The minimax copy complexity $`T_*(n,d,\varepsilon,\delta)`$ is the minimum worst-case number of input copies sufficient for the exact subgroup task, allowing arbitrary joint measurements and classical processing. For fixed worst-case count, adaptive protocols can be padded to that count and represented as one measurement on the joint input.

**Theorem.** For every $`n\geq1,\ d\geq2`$, $`0\lt\varepsilon\leq1/16`$ and $`0\lt\delta\leq1/4`$,

```math
T_*(n,d,\varepsilon,\delta)
=\Theta\!\left(\frac{n+\ln(\ell/\delta)}{\varepsilon}\right),
```

with constants independent of every parameter. The upper bound uses at most five coherent input copies at a time, with no quantum reference to previous blocks. The lower bound holds even for unrestricted collective measurements on all copies.

The [measurement construction](measurement.md) and [upper-bound proof](copy_upper.md) give the algorithm. The [lower-bound proof](copy_lower.md) supplies promised physical qudit states for every factorization of the local dimension. The [block-width proof](width.md) gives an exact arithmetic classification within a specified tensor-character measurement class, not a lower bound on arbitrary learning protocols.

A [companion task](primitive_extraction.md) requires one primitive label without error from one fresh packet, under a free pure-stabilizer promise rather than the general gap promise. Its arbitrary-POVM lower bound at dimension eight and at least five sites is not a coherent-width lower bound for this full-subgroup learning model, which can use previous classical outcomes and a nonzero final error tolerance.

## Access and accounting

The copy-complexity statement treats $`d`$ as a known model parameter, so $`\ell(d)`$ and a short modular coefficient vector can be prepared beforehand. This preprocessing is independent of the unknown input and consumes zero input copies. [Measurement](measurement.md) and [Block width](width.md) describe the coefficient construction. The [Upper bound](copy_upper.md) charges all input copies, including the baseline, and explains modular postprocessing. If the dimension is supplied without factorization and one does not determine its factor count, replacing $`\ell`$ by $`\lfloor\log_2 d\rfloor`$ provides a valid but potentially weaker budget. Copy optimality does not imply an optimal bit-complexity or a physical noise threshold.

## Relationship to prior work

[Allcock, Doriguello, Ivanyos and Santha, arXiv:2510.06848v3](https://arxiv.org/abs/2510.06848v3), theorem 53, give an eight-copy-block algorithm with bound

```math
O\!\left(\frac{1}{\varepsilon}
\min\left\{n\sum_i e_i+\ln\frac1\delta,\
n\ln p_{\max}+\ln\frac{\ell}{\delta}\right\}\right).
```

Their conjugation operation also implies smaller single-output marginal blocks; reducing eight input copies to five alone is therefore not claimed as new. The theorem above sharpens dimension-dependent factors by using vector-space generation in each prime-primary quotient, and establishes a matching worst-case lower bound.

[Hinsche, Eisert and Carrasco, PRX Quantum 7, 020337 (2026)](https://doi.org/10.1103/6frk-891j), [arXiv:2505.15770v3](https://arxiv.org/abs/2505.15770v3), theorem 6, use a Fourier-sampling representation on multiple qudit copies. Their stated bound is $`O(n\log d\max\{d,1/\varepsilon\})`$ copies. The present circuit is a phase-safe tensor-character Fourier sampler with a dimension-independent ceiling on its coherent block size.

[Liu, Carrasco, Eisert and Bellante, arXiv:2609.35656](https://arxiv.org/abs/2609.35656), sections 3 and 5, establish optimal sample and preparation-query bounds for general abelian StateHSP. Their worst-case general copy bound depends on the logarithm of the quotient order. That is not an application-specific stabilizer lower bound: section 7 explicitly leaves matching bounds for the applications, including hidden stabilizer groups, as a separate question. Here the explicit Weyl-symmetry model, including composite dimensions, gives a sharper copy dependence and physically realizable hard families. The lower bound adapts their phase-averaged information method rather than claiming that proof technique itself is new. Their stronger preparation-query model is outside our scope.

See [Related work](../references/RELATED_WORK.md) for the bibliography and detailed comparisons.
