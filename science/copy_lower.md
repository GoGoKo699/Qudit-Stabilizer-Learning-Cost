# Matching copy lower bounds

[Model](model.md) · [Measurement](measurement.md) · [Upper bound](copy_upper.md)

The lower bound permits any collective measurement on all input copies. Its three parts concern the number of sites, distinct prime factors and required confidence. The constants are uniform in the dimension and its factorization.

The excitation-sector information technique below adapts [Liu, Carrasco, Eisert and Bellante, arXiv:2609.35656, section 5](https://arxiv.org/html/2609.35656v1). Their general StateHSP hard instances do not arise from stabilizer learning (section 7). Our hard families are explicit qudit states with exactly identifiable Weyl symmetries.

Choose $`\alpha=2\varepsilon`$, so $`0\lt\alpha\leq1/8`$. The separation of $`\alpha`$ and $`\varepsilon`$ ensures the strict gap promise.

## Hard states in any local dimension

Write $`d=\prod_i q_i`$ with coprime prime powers $`q_i=p_i^{e_i}`$. The basis relabelling $`|j\rangle\mapsto\bigotimes_i|j\bmod q_i\rangle`$ identifies a qudit with a tensor product. The shift becomes a product of shifts. For $`Q_i=d/q_i`$, choose $`u_i`$ inverse to $`Q_i`$ modulo $`q_i`$. The Chinese remainder formula gives

```math
\omega_d^{wj}=\prod_i\omega_{q_i}^{u_i(w\bmod q_i)(j\bmod q_i)}.
```

Thus phase powers factor as well, after invertible label rescalings. Sitewise application identifies all raw Weyl labels bijectively across the factors. Expectation magnitudes on product states multiply, so the global unsigned group corresponds exactly to the product of the local-factor unsigned groups. If a label is outside that product, at least one factor is outside its subgroup; a strict gap in each factor therefore gives the same global gap.

Within any $`q=p^e`$ register embed the $`p`$-level computational basis via $`j\mapsto p^{e-1}j`$. Phases on this subspace depend on their exponents modulo $`p`$, and shifts outside its embedded additive subgroup send the subspace to a disjoint coset.

## Site-count lower bound

For $`n\geq4`$, choose one factor $`q=p^e`$. Fix all other factors in computational zero states. Set $`r=\lfloor n/2\rfloor`$. For each $`r`$-dimensional subspace $`V\leq\mathbb F_p^n`$, let $`N=|V|`$ and define

```math
|\xi_V\rangle=\frac1{\sqrt{N-1}}\sum_{v\in V\setminus\{0\}}|p^{e-1}v\rangle,\qquad
|\psi_{V,\theta}\rangle=\sqrt{1-\alpha}|0^n\rangle+
e^{i\theta}\sqrt{\alpha}|\xi_V\rangle.
```

Here $`\theta\in[0,2\pi)`$ is an unknown phase; $`|\xi_V\rangle`$ is normalized and orthogonal to zero.

### Exact group and strict gap

For the selected factor the subgroup is

```math
L_V=\{(0,w):w\bmod p\in V^\perp\},
```

with the ordinary finite-field dot-product annihilator. For a pure phase operator, if $`w\bmod p\in V^\perp`$ all basis phases on the support equal one. Otherwise the character sum over $`V`$ vanishes, so the expectation is $`1-\alpha-\alpha/(N-1)`$, positive and at most $`1-\alpha\lt1-\varepsilon`$.

A shift outside $`p^{e-1}V`$ produces zero overlap because the support and its translate are disjoint. For a nonzero shift within this subspace, at most two terms pair zero's amplitude with a small amplitude; all remaining $`N-2`$ terms pair two small amplitudes. For every $`\theta`$ and phase exponent the triangle inequality yields

```math
2\frac{\sqrt{\alpha(1-\alpha)}}{\sqrt{N-1}}
+\frac{(N-2)\alpha}{N-1}\leq2\sqrt{\alpha}+\alpha\lt1-\alpha.
```

The last inequality holds because $`2\sqrt{\alpha}+2\alpha\leq1/\sqrt2+1/4\lt1`$. Hence no nonzero shift stabilizes and the strict gap holds. From $`L_V`$ we recover $`V`$ by reducing phase labels modulo $`p`$ and taking their annihilator.

The number of distinct targets is

```math
M=\prod_{j=0}^{r-1}\frac{p^n-p^j}{p^r-p^j}\geq p^{r(n-r)}.
```

Each factor in this Gaussian binomial coefficient is at least $`p^{n-r}`$. Choose a uniform target $`V`$ and an independent uniform phase $`\theta`$. The phase is drawn *once* for the whole input, so the learner receives $`t`$ identical pure-state copies. Every fixed target and phase is promised.

### Excitation-sector information bound

Let $`b_j={t\choose j}\alpha^j(1-\alpha)^{t-j}`$. The coherent expansion is

```math
|\psi_{V,\theta}\rangle^{\otimes t}
=\sum_{j=0}^t e^{ij\theta}\sqrt{b_j}\,|\Phi_{V,j}\rangle,
```

where $`|\Phi_{V,j}\rangle`$ is the normalized sum over placements of $`j`$ copies of $`|\xi_V\rangle`$ and $`t-j`$ copies of zero. Distinct placements are orthogonal (zero versus nonzero subspace), and different excitation counts lie in fixed orthogonal sectors. Averaging over the shared phase eliminates inter-sector terms:

```math
\sigma_V=\sum_j b_j|\Phi_{V,j}\rangle\langle\Phi_{V,j}|.
```

The entropy in bits is exactly $`S(\sigma_V)=H(b)`$, independent of the target.

For each $`j`$, every possible $`|\Phi_{V,j}\rangle`$ lies in the image of one fixed isometry from the $`j`$-fold tensor product of the embedded nonzero computational subspace. This isometry places input registers in increasing slot order into each $`j`$-slot subset, inserts zero elsewhere and sums the placements with coefficient $`{t\choose j}^{-1/2}`$. Distinct placements occupy mutually orthogonal zero/nonzero patterns; this proves it is an isometry. The input dimension is at most $`p^{nj}`$. Thus the uniform sector-average state $`\overline{\rho}_j`$ has

```math
S(\overline{\rho}_j)\leq\log_2\mathrm{rank}(\overline{\rho}_j)
\leq nj\log_2 p.
```

The ensemble average is block-diagonal with entropy $`H(b)+\sum_j b_jS(\overline{\rho}_j)`$. For any measurement's decoded target $`\widehat V`$, Holevo's bound gives

```math
\begin{aligned}
I(V;\widehat V)&\leq S(\overline{\sigma})-\frac1M\sum_V S(\sigma_V)\\
&=\sum_j b_jS(\overline{\rho}_j)\leq t\alpha n\log_2 p .
\end{aligned}
```

The excitation-count entropy cancels exactly. No additional logarithm of the gap remains, even for arbitrarily small positive gaps.

Worst-case success at least $`1-\delta\geq3/4`$ holds also on this ensemble. Fano's inequality implies

```math
I(V;\widehat V)\geq\frac34\log_2 M-1
\geq\left[\frac34r(n-r)-1\right]\log_2 p.
```

The bracket is at least $`n^2/16`$ when $`n\geq4`$. Consequently

```math
t\geq\frac{n}{16\alpha}=\frac{n}{32\varepsilon}.
```

The small site counts below four are treated by the binary confidence bound.

## Distinct-prime-factor lower bound

For each factor $`q_i=p_i^{e_i}`$, prepare one of two first-site states, with every other site in zero:

```math
|u_{i,0}\rangle=|0\rangle,\qquad
|u_{i,1}\rangle=\sqrt{1-\alpha}|0\rangle+
\frac{\sqrt{\alpha}}{\sqrt{p_i-1}}\sum_{j=1}^{p_i-1}|p_i^{e_i-1}j\rangle.
```

Choose independent uniform bits $`b_i`$ and use the product over all factors, inverting the CRT basis relabelling to obtain a physical qudit state. In factor $`i`$, the subgroup at the first site for the zero state consists of all phase labels, whereas the subgroup for $`|u_{i,1}\rangle`$ consists only of phase labels with exponent divisible by $`p_i`$. This follows from the preceding subgroup and gap calculation for the full one-dimensional subspace of $`\mathbb F_{p_i}`$ with phase zero. All other sites contribute fixed known subgroups. The exact global subgroup therefore determines the complete bit string, and all such states obey the strict gap.

With $`t`$ copies, the squared overlap of the binary pair in each factor is $`(1-\alpha)^t`$. Optimal equiprobable binary discrimination has success given by the Helstrom expression

```math
s_t=\frac{1+\sqrt{1-(1-\alpha)^t}}2.
```

The optimal success probability of identifying the entire independent string is $`s_t^\ell`$, even with a joint measurement across factors. For the upper bound use the minimum-error discrimination dual program. For each pair let $`D_i`$ be an optimal positive dual operator dominating both $`\rho_{i,b}/2`$, of trace $`s_t`$, where $`\rho_{i,b}`$ is the $`t`$-copy density matrix of the local pair member. The tensor product of these dual operators dominates each global prior-weighted density matrix, since tensoring positive-operator inequalities preserves order. Its trace is $`s_t^\ell`$, an upper bound on joint success. Product Helstrom measurements achieve exactly this value.

Since $`1-s_t\geq(1-\alpha)^t/4`$, success at least $`3/4`$ requires

```math
\frac34\leq s_t^\ell\leq\exp[-\ell(1-\alpha)^t/4].
```

Hence

```math
t\geq\frac{\ln(\ell/[4\ln(4/3)])}{-\ln(1-\alpha)}.
```

For $`\ell\geq2`$, the numerator exceeds $`(\ln\ell)/2`$. Also $`-\ln(1-\alpha)\leq8\alpha/7`$ by the range of $`\alpha`$. Therefore $`t=\Omega(\ln\ell/\varepsilon)`$; for $`\ell=1`$ the logarithmic term is zero. This dependence on distinct prime factors is necessary for uniform exact recovery.

## Confidence lower bound

Take a single binary pair above and keep all other factors fixed. Success at least $`1-\delta`$ requires

```math
(1-\alpha)^t\leq4\delta(1-\delta)
```

by the Helstrom expression. Thus

```math
t\geq\frac{\ln(1/[4\delta(1-\delta)])}{-\ln(1-\alpha)}
=\Omega\!\left(\frac{\ln(1/\delta)}{\varepsilon}\right).
```

For $`\delta\leq1/16`$ the numerator is at least $`\ln(1/\delta)/2`$; for $`1/16\leq\delta\leq1/4`$ it is at least $`\ln(4/3)\geq\ln(1/\delta)/10`$. The resulting uniform lower bound of $`7\ln(1/\delta)/(160\varepsilon)`$ also supplies a constant multiple of $`n/\varepsilon`$ for $`n\leq3`$.

## Combining the bounds

The same learner must satisfy each lower bound because all hard families lie in the promised model at the chosen dimension and site count. The maximum of three nonnegative terms is at least a third of their sum. Consequently

```math
T_*(n,d,\varepsilon,\delta)
=\Omega\!\left(\frac{n+\ln(\ell/\delta)}{\varepsilon}\right).
```

This matches the [copy upper bound](copy_upper.md) with uniform constants. The priors used for the lower bound are mixtures over promised *pure* inputs, not an assumption of mixed-state access, and the proof permits unrestricted collective measurements.
