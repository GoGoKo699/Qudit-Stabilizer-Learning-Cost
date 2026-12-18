# A direct tensor-character measurement

[Model](model.md) · [Upper bound](copy_upper.md) · [Block width](width.md)

A block of $`k`$ input-state copies can collectively reveal a character of the ordinary label group $`G=\mathbb Z_d^{2n}`$. There is no need to physically conjugate an unknown input state.

## Commuting representation

Choose a tuple of residues

```math
a=(1,a_2,\ldots,a_k),\qquad \sum_{i=1}^k a_i^2=0\pmod d.
```

For any dimension we can take $`k\leq5`$: express $`d-1=b_1^2+b_2^2+b_3^2+b_4^2`$ by Lagrange's four-square theorem and set $`a=(1,b_1,b_2,b_3,b_4)`$, discarding unnecessary zero coefficients. The [block-width analysis](width.md) gives the exact shortest tuple in each arithmetic case.

On $`k`$ copies define

```math
U_x=\bigotimes_{i=1}^k X^{a_i v}Z^{a_i w},\qquad x=(v,w)\in G.
```

Using the raw shift-phase multiplication law,

```math
U_xU_{x'}=\omega^{w\cdot v'\sum_i a_i^2}U_{x+x'}=U_{x+x'}.
```

Thus $`U`$ is an ordinary unitary representation of the finite abelian group $`G`$. This exact phase cancellation works for even and composite dimensions; there is no implicit division by two modulo $`d`$.

The common eigenspaces are labelled by characters $`x\mapsto\omega^{x\cdot y}`$ for $`y\in G`$. The corresponding projective measurement has effects

```math
M_y=\frac1{|G|}\sum_{x\in G}\omega^{-x\cdot y}U_x.
```

Indeed the representation law and character orthogonality give $`M_{y}M_{z}=\mathbf{1}_{y=z}M_y`$, $`M_y^\dagger=M_y`$ and $`\sum_y M_y=I`$. Measuring on the block $`|\psi\rangle^{\otimes k}`$ returns a random character label $`Y\in G`$.

Let $`F(x)=\mathbb E[\omega^{x\cdot Y}]`$ be its Fourier moment. Then

```math
F(x)=\langle\psi^{\otimes k}|U_x|\psi^{\otimes k}\rangle
=\prod_{i=1}^k\langle\psi|P_{a_i x}|\psi\rangle.
```

For $`x\in L`$, all factors have unit modulus because $`L`$ is closed under scalar multiplication. The character value $`\omega^{x\cdot Y}`$ is therefore deterministic: its average has unit modulus and every possible value lies on the unit circle. For $`x\notin L`$, the first factor uses $`a_1=1`$, so

```math
|F(x)|\lt1-\varepsilon.
```

These facts hold for the full family of promised pure states, not just for stabilizer states.

## An explicit local circuit

The abstract joint measurement can be implemented using controlled shifts across copies at each site, followed by single-qudit measurements. No controlled unknown-state preparation operation is required.

At one site, regard the $`k`$ computational coordinates as $`q=(q_1,\ldots,q_k)`$. Apply the invertible modular shear

```math
y_1=q_1,\qquad y_i=q_i-a_iq_1\quad(2\leq i\leq k).
```

The shear is a unitary permutation implemented by $`k-1`$ controlled modular multiply-add gates. Each uses copy one as control and another copy as target.

Under the collective shift by $`(v,a_2v,\ldots,a_kv)`$ the new first coordinate shifts by $`v`$ while the others are unchanged. The phase from the collective phase operator becomes

```math
\omega^{w\sum_i a_i q_i}
=\omega^{w[(\sum_i a_i^2)y_1+\sum_{i=2}^k a_i y_i]}
=\omega^{w\sum_{i=2}^k a_i y_i}.
```

The first equality uses $`a_1=1`$ and the inverse shear; the null-square condition removes the term in $`y_1`$. The phase and shift act on disjoint coordinates. Measure the first coordinate in the Fourier eigenbasis

```math
|\widetilde r\rangle=d^{-1/2}\sum_{u\in R}\omega^{-ru}|u\rangle,
\qquad X^v|\widetilde r\rangle=\omega^{rv}|\widetilde r\rangle.
```

Measure the remaining coordinates computationally and report

```math
r,\qquad s=\sum_{i=2}^k a_i y_i\pmod d.
```

The simultaneous eigenvalue of $`(v,w)`$ is precisely $`\omega^{vr+ws}`$. Repeating the same gates at the $`n`$ sites produces the character label $`Y=(r,s)\in R^{2n}`$, even for an unknown state entangled across sites. Coarse-graining the computational outcomes to these reported labels implements the effects above.

A block consumes exactly $`k`$ input copies. In a native modular multiply-add gate model it uses $`(k-1)n`$ two-qudit shears and $`n`$ single-qudit Fourier operations, followed by local measurements and classical modular additions. The shears can be scheduled in $`k-1`$ layers across disjoint sites. The unit-cost gate count is not a claim about encoded-qubit compilation or fault-tolerant cost.

## Referencing a classical baseline

The phase of a character on $`L`$ depends on the state and need not be one. Keep one observed label $`Y_0`$ classically and form subsequent differences $`D=Y-Y_0`$. Condition on any baseline $`Y_0=y_0`$ of positive probability. Because both labels have the same deterministic character values on $`L`$, every difference lies in

```math
H=L^{\mathrm{ann}}.
```

Its conditional moment on $`G`$ is $`\omega^{-x\cdot y_0}F(x)`$. It equals one on $`L`$ and has magnitude strictly below $`1-\varepsilon`$ elsewhere. All subsequent differences are independent conditional on this baseline.

For the more restrictive free pure-stabilizer promise, a [companion fresh five-copy construction](primitive_extraction.md#five-copies-can-also-sample-a-primitive-label-directly) chooses coefficients whose integer sum is zero and whose square sum vanishes modulo twice the dimension, canceling the eigenphases as well. That construction is not a substitute for this general baseline argument.

Two blocks never need to coexist coherently. After measuring the initial block, only its classical label is kept. It is important to condition on the baseline rather than claiming that differences are unconditionally independent. The [generation proof](copy_upper.md) uses this conditional distribution and is uniform in the baseline.
