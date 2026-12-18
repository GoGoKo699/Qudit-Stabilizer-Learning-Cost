# Fresh primitive extraction and learning width are different tasks

[Model](model.md) · [Measurement](measurement.md) · [Restricted width](width.md) · [Worked example](../learning/WORKED_EXAMPLE.md)

The companion [Stabilizer Generator Copy Threshold](https://github.com/GoGoKo699/Stabilizer-Generator-Copy-Threshold) investigates unambiguous extraction of a stabilizer label from one fresh packet. Its [prime-power extraction account](https://github.com/GoGoKo699/Stabilizer-Generator-Copy-Threshold/blob/main/science/primitive-extraction.md) and [arbitrary-POVM converse](https://github.com/GoGoKo699/Stabilizer-Generator-Copy-Threshold/blob/main/science/primitive-converse.md) own the proofs and exact witness checks. The consequence for this repository is a separation of task definitions, not a strengthened lower bound for its learning architecture.

## Model comparison

| Resource or condition | Full unsigned subgroup learning here | Companion fresh primitive extraction |
|---|---|---|
| State family | Any pure state satisfying the strict gap | Pure stabilizer state with a free rank-n maximal isotropic module |
| Dimension | Any local dimension | Here, powers of two with exponent at least three |
| Output | Exact generators for the entire unsigned subgroup | One correct primitive unsigned Weyl label, or failure |
| Error | A positive failure/error tolerance on the final learned subgroup | Unambiguous: wrong labels have zero probability |
| Previous data | Classical baseline and repeated blocks allowed | No previous state-dependent data; just the fresh packet |
| Width lower bound | Exact minimum for universal moment-preserving tensor-character architectures | Arbitrary joint POVM obstruction at dimension eight and at least five sites |

In the latter problem, primitive means that at least one coordinate of the label is odd, not merely that the label is nonzero. The free stabilizer promise guarantees primitive labels exist. The general subgroup-learning promise does not: the subgroup in the [worked example](../learning/WORKED_EXAMPLE.md) has no primitive member at all. In both tasks the input consists of identical pure-state copies rather than conjugated copies; the stabilizer eigenphases are unknown.

## Why the five-copy statements do not imply one another

The [restricted width theorem](width.md) requires the same ordinary tensor-character representation for every input state, with moments preserving the full hidden group and its gap. Its arithmetic obstruction at $`8\mid d`$ forbids all four-entry primitive coefficient tuples satisfying $`\sum_i a_i^2=0\pmod d`$. This obstruction holds even for one qudit, where a four-copy general POVM need not have the prescribed moment structure.

The companion establishes the following positive and negative results for a fresh packet at $`d=8`$:

| Number of sites | Four-copy primitive-extraction conclusive probability |
|---|---|
| 1 | A joint projective witness measurement succeeds with probability 1/2 on every promised state |
| 2 | A joint witness protocol succeeds with probability at least 1/5120 on every promised state, including entangled states |
| At least 5 | Zero for every promised state and every unambiguous joint POVM |

For one qudit the computational stabilizer line has fourth-tensor witnesses

```math
|w_z\rangle=\frac{|z\rangle^{\otimes4}-|z+4\rangle^{\otimes4}}{\sqrt{2}},\qquad 0\leq z\lt4.
```

Their orthogonality to each other line's fourth tensors allows transport by Clifford operations to one projective measurement with a failure outcome. For two qudits an unnormalized witness certifying $`Z_1`$ is defined by the quartic amplitude expression

```math
(a_{00}^2-a_{04}^2)^2-(a_{40}^2-a_{44}^2)^2,\qquad a_{xy}=\langle x,y|\psi\rangle.
```

It vanishes exactly on every promised state lacking that label. Its normalized witness has squared overlap $`3/16`$ on each computational corner tensor. Choosing a uniformly random full stabilizer module and measuring the corresponding translated witnesses gives the conservative worst-case bound in the table. Exact enumeration of 960 free maximal isotropic modules and their 61,440 signed states verifies all 60,672 wrong-label states at this dimension. The companion supplies the exact algebraic exclusion proof and code; these finite counts do not prove the large-system statement.

The obstruction for at least five sites comes instead from a span identity: the fourth tensor power of the all-zero basis state belongs to the span of fourth tensors of promised states not containing candidate $`Z_1`$. For an unambiguous effect $`E_{Z_1}`$, positivity and zero error force its square root to annihilate that wrong-label span. Thus this effect also annihilates the all-zero tensor. The companion's exact span certificate and Clifford covariance extend the argument to all valid primitive labels and all promised states. This is genuinely an arbitrary-measurement result under the fresh-packet promise, unlike the scalar-character classification here.

The four-copy threshold at three or four sites and the arbitrary-POVM four-copy converse at higher powers of two are not resolved by these results. The small-system witnesses are lower bounds on achievable success, not claims of optimal conclusive probability.

## Five copies can also sample a primitive label directly

The companion's fresh five-copy upper bound uses the same raw Weyl convention as our [measurement](measurement.md), but stronger integer conditions eliminate eigenphases without a baseline. At $`d=2^e`$, $`e\ge3`$, choose integer coefficients with

```math
a_1=1,\qquad \sum_i a_i=0,\qquad \sum_i a_i^2=0\pmod{2d}.
```

For $`d=8`$, the tuple $`(1,1,1,3,-6)`$ has zero sum and square sum 48. To lift a solution at $`d=2^t`$ to $`2^{t+1}`$, if its square sum is not already divisible by $`2^{t+2}`$, add $`2^t`$ to an odd coefficient other than the first and subtract $`2^t`$ from an even coefficient. The sum and parities are unchanged, while the square sum changes by $`2^{t+1}`$ modulo $`2^{t+2}`$. Hence induction yields such a tuple for each power of two.

With $`q=v\cdot w`$, the ordered-Weyl law gives the integer-power identity

```math
P_{a x}=\omega^{-q a(a-1)/2}P_x^a,\qquad x=(v,w).
```

For a common eigenstate of the free stabilizer module $`L`$, when $`x\in L`$ the eigenvalue powers multiply to one because the coefficient sum is zero. The remaining Weyl phases multiply to one because the square sum vanishes modulo twice the dimension. When $`x\notin L`$ the single-copy moment is zero by maximal isotropy, and the first coefficient is one. Thus the Fourier moment of the five-copy commuting measurement is exactly the indicator of $`L`$, not just a unit-modulus character on $`L`$. Fourier inversion makes $`Y=(r,s)`$ uniform on the ordinary annihilator $`L^{\mathrm{ann}}`$. The relabeling $`(r,s)\mapsto(s,-r)`$ converts this into a uniform member of the symplectic orthogonal of $`L`$, namely $`L`$ itself.

In a free rank-$`n`$ maximal isotropic module over $`\mathbb Z_{2^e}`$, exactly the fraction $`2^{-n}`$ of labels have all coordinates even. Reporting a sampled label only when primitive gives success $`1-2^{-n}`$, without prior data or errors. Together with the companion's arbitrary-POVM converse this fixes the minimum nontrivial fresh-packet size at five for $`d=8`$ and $`n\ge5`$.

## What changes for full subgroup learning?

The coefficient tuple giving the direct fresh sampler is a useful special-case measurement on free stabilizer inputs. It does not replace the baseline argument for arbitrary gapped pure states: off-subgroup expectations need not be zero, the subgroup need not be maximal or free, and there need not be any primitive labels. The converse assumes no prior state-dependent information and requires exact exclusion of every wrong output. A learning algorithm can use previous measurement results and a nonzero final error tolerance and need not emit any certified primitive label during an individual measurement. Consequently neither this converse nor the small-system witnesses determine the optimal unrestricted coherent width for full subgroup learning.

The [copy-complexity theorem](model.md), the [baseline and generation argument](copy_upper.md), and the [scalar-character arithmetic minima](width.md) retain their original claims and resource scopes. The new comparison identifies precisely the distinct promise and output for which an unrestricted fresh-packet lower bound is available.
