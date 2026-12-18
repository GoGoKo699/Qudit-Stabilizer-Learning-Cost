# Educational anchor and bridge

## Selected source

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018 (first edition, published April 2018). The author's [official book page](https://cs.uwaterloo.ca/~watrous/TQI/) supplies the manuscript and individual chapters, with an errata link. Section numbers and page numbers below are those of the 2018 book as supplied in the author's standard-layout manuscript. The manuscript is linked rather than redistributed.

This source teaches the discrete Weyl calculus, the quantum measurement model, optimal discrimination, and entropy methods used by the project. It does not establish the copy-complexity or arithmetic-width results of this repository.

## A directed reading route

| Section | Read for | Connection in this project |
|---|---|---|
| [§1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), pp. 8–34 | Operators, tensor products, spectra and norms | Eigenvector criterion for stabilizer membership; factorization of moments on identical copies |
| [§2.1.2, §2.3.1–2.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), pp. 61–66 and 100–119 | States, positive operator-valued measurements, measurement outcomes, ensembles | Meaning of a copy and a joint spectral measurement; unrestricted measurements in the converse |
| [§4.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf), pp. 212–214 | Discrete Weyl operators, multiplication, Fourier transform | Projective representation on one qudit and cancellation of its multiplication phases on several copies |
| [§1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), pp. 47–52; [§5.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), pp. 250–264 | Probability bounds; classical entropy and information | Rank-increase events, confidence, and information required to learn a hidden subgroup |
| [§3.1.1–3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), pp. 125–138 | Holevo–Helstrom theorem (Theorem 3.4) and state-discrimination optimization | Two-state lower bound and multiplicativity of the exact decoding success for independent state ensembles |
| [§5.2.1–5.2.2, §5.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), pp. 265–275 and 294–305 | von Neumann entropy and accessible information; Holevo's theorem (Theorem 5.49) | Information bound for a family indexed by vector subspaces and excitation-sector entropy |
| [§7.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf), pp. 391–399 | Permutation-invariant subspaces | Counting the information-bearing sector of many identical tensor copies without counting placements as independent hidden data |

## Translating the notation

Watrous's §4.1.2 uses the positive integer $`n`$ for the dimension of one system and calls its shift and phase operators $`U`$ and $`V`$. Here $`d`$ is the dimension *of one qudit*, $`n`$ is the number of qudits, and the same shift and phase operators are denoted $`X`$ and $`Z`$. Their ordered product is denoted $`P_{(v,w)}`$ in the scientific account; the equivalent $`W_{v,w}`$ notation is used in the bridge and worked example:

```math
P_{(v,w)}=W_{v,w}=X^v Z^w,\qquad
X|j\rangle=|j+1\bmod d\rangle,\qquad Z|j\rangle=\omega^j|j\rangle,
\quad \omega=e^{2\pi i/d}.
```

For several sites, each label is a pair of length-$`n`$ vectors over $`\mathbb Z_d`$. The measurement and subgroup calculations use the ordinary dot-product pairing of labels and outcomes. Do not confuse this pairing with the alternating form that determines commutation between Weyl operators.

Watrous denotes an ensemble by a positive-operator-valued map whose outputs incorporate their probabilities. In this project's lower bound, it is equivalent to write an ensemble as a family of states $`\rho_z`$ with probabilities $`p_z`$. The Holevo information then reads

```math
\chi=S\left(\sum_z p_z\rho_z\right)-\sum_z p_z S(\rho_z).
```

Entropy in this expression may be measured in bits; the copy-complexity theorem uses natural logarithms, which differ by a constant factor. Measurements on multiple input copies are ordinary measurements on their tensor-product register, with no restriction in the lower-bound model.

## Missing steps from the textbook to the result

1. The exact stabilizer of an arbitrary pure state is specified by the labels for which the Weyl expectation has modulus one. The gap condition provides a uniform separation outside that subgroup. See [Model](../science/model.md).
2. The project constructs a *commuting* family of tensor-product Weyl operators by cancelling their multiplication phase with a coefficient vector. Measuring it produces a classical character-valued distribution. See [Measurement](../science/measurement.md).
3. Subtracting a single measured baseline removes unknown character phases. Anti-concentration against proper subgroups, followed by prime-primary rank generation, proves that the annihilator can be recovered without paying for each prime exponent or for the prime size in the copy count. The finite-ring facts and concentration argument are supplied in [Upper bound](../science/copy_upper.md), rather than assumed to be in the textbook.
4. A gap-preserving family of states whose subgroup encodes a vector subspace, and independent binary families over distinct prime factors, make the information and discrimination methods quantitative. The project-specific phase averaging construction and its attribution, the entropy estimate, and the tensor-product decoding calculation are in [Lower bound](../science/copy_lower.md).
5. Number-theoretic existence and minimal length of the phase-cancelling coefficient vector are proved in [Width](../science/width.md). This is an arithmetic classification of this particular measurement construction.
6. In the [companion fresh-extraction comparison](../science/primitive_extraction.md), TQI §2.3.1 supplies the positive-effect and failure-outcome formalism, §4.1.2 the Weyl multiplication law, and §7.1.1 the symmetric tensor setting for wrong-label spans. The companion supplies the actual witnesses, exact span identity, and direct five-copy upper bound; none is stated or proved in the textbook.

The anchor supplies the quantum information foundations. The finite-ring generation proof, the matched lower bound, and the restricted width calculation require the additional arguments in the scientific account. The [milestone map](MILESTONES.md) follows those arguments in their dependency order.
