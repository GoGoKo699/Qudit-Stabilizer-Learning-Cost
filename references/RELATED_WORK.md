# Related work and attribution

The problem here is copy-access recovery of the exact unsigned Weyl stabilizer of a gapped, unknown pure qudit state. This comparison focuses on directly overlapping results. It is not a systematic review of all stabilizer learning, tomography, property testing, or hidden-subgroup problems.

<a id="hinsche2026"></a>
## Hinsche, Eisert and Carrasco (2026)

Marcel Hinsche, Jens Eisert and Jose Carrasco, *Abelian State Hidden Subgroup Problem: Learning Stabilizer Groups and Beyond*, [PRX Quantum **7**, 020337 (2026)](https://doi.org/10.1103/6frk-891j). [arXiv:2505.15770v3](https://arxiv.org/html/2505.15770v3), especially Sections II–III, Theorems 5–6 and the proper-subgroup anti-concentration argument.

This work develops the abelian state hidden-subgroup framework and treats stabilizer learning through Fourier sampling of an ordinary representation built from several copies. Its Theorem 6 gives a qudit hidden-stabilizer algorithm using

```math
O\!\left(n\log d\,\max\{d,1/\varepsilon\}\right)
```

copies, with coherent width of order the local dimension (a parity-dependent tensor power in the stabilizer reduction). The present proof uses the established viewpoint of measuring an ordinary representation of a finite abelian group and the anti-concentration mechanism: a distribution whose nontrivial character expectations stay away from one cannot be concentrated in a proper subgroup. Here the representations have bounded block size and the subsequent recovery analyzes rank in each primary quotient.

<a id="allcock2025"></a>
## Allcock et al. (2025, revised 2026)

Jonathan Allcock, Joao F. Doriguello, Gábor Ivanyos and Miklos Santha, *Reconquering Bell sampling on qudits: stabilizer learning and testing, quantum pseudorandomness bounds, and more*, [arXiv:2510.06848v3](https://arxiv.org/html/2510.06848v3), revised August 25, 2026. See Result 1, Section 3 (particularly Fact 38 and Lemma 39), Theorem 53, Algorithm 2 and Lemma 74.

Theorem 53 directly addresses the same strict-gap unsigned subgroup problem. If the prime decomposition is $`d=\prod_{i=1}^{\ell}p_i^{e_i}`$ and $`p_{\max}`$ is its largest prime divisor, its copy bound is

```math
O\!\left(\frac{1}{\varepsilon}
\min\left\{n\sum_{i=1}^{\ell}e_i+\ln(1/\delta),
n\ln p_{\max}+\ln(\ell/\delta)\right\}\right).
```

It uses at most eight simultaneous input copies in Algorithm 2. Its prime-dimensional guarantee already has the copy scaling reached here for prime dimensions; a new constant-width principle is **not** claimed. Their construction uses Lagrange's four-square theorem to build a matrix whose transpose times itself is minus the identity modulo the local dimension. The resulting transformed Bell measurement can also be marginalized: retain one of the four Bell outcomes, whose measurement acts on one ordinary copy and the four transformed input copies. Its character moments, expressed in raw ordered Weyl operators and with outcome relabeling, have the corresponding scalar-coefficient product structure. Thus bounded width of at most five copies is already implicit in that construction.

The present [measurement account](../science/measurement.md) supplies a direct scalar shear, and the [upper bound](../science/copy_upper.md) uses rank growth in the primary quotients rather than counting subgroup-chain steps or all hyperplanes. This removes both the sum of prime exponents and the logarithm of the largest prime from the dimension-uniform copy bound. The [lower-bound account](../science/copy_lower.md) shows that the remaining dependence on the number of sites, gap, distinct prime factors and confidence is necessary under the physical copy model. The restricted [width classification](../science/width.md) specifies exactly what construction class its arithmetic minima apply to.

Result 4 and Corollary 54 of the same work give linear-in-site-count copy complexity at fixed confidence for learning exact stabilizer states at arbitrary local dimension, with at most eight input copies coherent per measurement. In particular this is a relevant comparator for the smaller free pure-stabilizer family, but ordinary learning from repeated observations is not the companion's fresh-packet unambiguous primitive-output problem.

<a id="liu2026"></a>
## Liu et al. (2026)

Yuhan Liu, Jose Carrasco, Jens Eisert and Armando Bellante, *The power of oracle access: Optimal sample and query complexity of the abelian state hidden subgroup problem*, [arXiv:2609.35656v1](https://arxiv.org/html/2609.35656v1), September 28, 2026. See Section 5 on the copy lower bound, Section 6.2 on stabilizer learning, and Section 7 on the remaining application-specific problems.

Their general StateHSP theorem identifies the optimal copy and preparation-oracle query complexities in that broader representation model. In particular, the hard family and information-theoretic proof in Section 5 establish the necessity of inverse-gap dependence for general StateHSP copy access. The excitation-count argument here adapts their technique of a common random phase on a weak information-bearing component, so that conditioning on the excitation count cancels an otherwise extraneous entropy term.

The stabilizer reduction of Section 6.2 is for prime local dimension and employs a tensor power of the ordinary Weyl representation; its copy accounting retains a local-dimension factor. The generic lower bound is not itself a lower bound on the physical stabilizer-learning family, and their discussion identifies matching bounds for the individual applications as further work. The present problem requires physical pure qudit states with the promised Weyl gap; the construction of such hard instances, including independent information across distinct prime factors, is consequently essential. This repository does not claim the general StateHSP lower bound or its preparation-oracle improvement.

<a id="watrous2018"></a>
## Watrous (2018)

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. [Author's official book page](https://cs.uwaterloo.ca/~watrous/TQI/), with manuscript, chapters and errata.

The cited textbook is the single [educational anchor](../learning/ANCHOR.md). Its discrete Weyl calculus (Section 4.1.2), discrimination theorem (Section 3.1, Theorem 3.4), and Holevo information bound (Section 5.3.3, Theorem 5.49) give foundations used in the project. The bridge identifies the additional algebra and reasoning supplied here.

## Companion fresh primitive-label problem

[Stabilizer Generator Copy Threshold](https://github.com/GoGoKo699/Stabilizer-Generator-Copy-Threshold) treats the distinct one-packet extraction task. The [companion comparison](../science/primitive_extraction.md) identifies the new arbitrary-measurement four-copy no-go at dimension eight and at least five sites, positive small-system witnesses, and a separate phase-safe five-copy primitive sampler under the free stabilizer promise. The companion owns the analytic proof and exact certificates. Its no-error single-label problem is not equivalent to learning the full subgroup with a gap and error tolerance.

## Scope of the comparison

The headline result concerns the worst case over arbitrary pure states with the stated gap. It does not imply optimal learning for the smaller class of exact stabilizer states, nor a lower bound on finding a single nonzero stabilizer label. It does not concern signed stabilizer recovery, state-preparation access or unrestricted coherent-width optimality. The external references above are selected for their direct technical relevance; the stated mathematical results and their proof scope, rather than an unqualified priority claim, define the contribution.

A structured [bibliography](references.bib) records the corresponding source metadata and versions.
