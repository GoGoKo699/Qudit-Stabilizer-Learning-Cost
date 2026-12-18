# Exact coherent width of the tensor-character primitive

[Model](model.md) · [Measurement](measurement.md) · [Upper bound](copy_upper.md)

The five-copy ceiling is uniform in dimension. For the specified scalar tensor-character class, the minimum block size has a simple arithmetic classification. This does not establish a minimum coherent width for general learning algorithms.

## Restricted class

For a coefficient tuple $`a=(a_1,\ldots,a_k)\in(\mathbb Z_d)^k`$, consider the family

```math
U_x=\bigotimes_{i=1}^k P_{a_i x},\qquad x\in G.
```

The class jointly measures these commuting operators as a character representation and must distinguish every state's hidden group through its moments: they must have unit magnitude exactly on the unsigned group and retain the promise gap off it. The necessary and sufficient conditions are

```math
\sum_i a_i^2=0\bmod d,\qquad \gcd(a_1,\ldots,a_k,d)=1.
```

The first condition is necessary for commutation by applying the commutator law to a conjugate shift-phase pair on one site, and suffices for an ordinary raw-shift-phase representation. If the coefficients all have a common divisor with $`d`$, there is a nonzero label killed by every coefficient. Its moment is one for every input, including states that do not stabilize it: a nonzero shift is excluded by the all-zero state, and a nontrivial pure phase by the uniform superposition. Conversely, if the greatest common divisor is one and all $`a_i x\in L`$, a Bézout linear combination gives $`x\in L`$. Outside $`L`$ some factor of the Fourier moment thus has magnitude strictly below $`1-\varepsilon`$.

**Theorem (restricted block width).** The minimum size of such a tuple is

| Local dimension | Minimum block size |
| --- | ---: |
| $`8\mid d`$ | 5 |
| $`4\mid d`$ but $`8\nmid d`$ | 4 |
| $`4\nmid d`$ and some odd prime divisor is $`3\bmod4`$ | 3 |
| All remaining dimensions | 2 |

In every case a shortest tuple exists with first coefficient one, so the direct circuit in [Measurement](measurement.md) applies.

## Lower bounds

Primitiveness forces at least one coefficient nonzero modulo every prime dividing $`d`$. One coefficient cannot satisfy both conditions even modulo a single prime.

For an odd prime $`p`$, a two-coefficient primitive tuple with $`a^2+b^2=0\bmod p`$ has both entries nonzero modulo $`p`$. Dividing by $`a^2`$ implies that minus one is a square, impossible for $`p\equiv3\bmod4`$. Such a divisor forces at least three coefficients.

If $`4\mid d`$, a primitive tuple contains an odd coefficient, and each square is zero or one modulo four. The number of odd coefficients must be divisible by four, hence at least four. When $`8\mid d`$ and the tuple has length four, all four coefficients must be odd. But each odd square is one modulo eight, so the sum is four, not zero. At least five coefficients are needed.

## Construction modulo prime powers

For an odd prime $`p\equiv1\bmod4`$, choose a root $`b`$ of $`b^2=-1\bmod p`$. Since $`2b`$ is invertible modulo $`p`$, a root modulo $`p^t`$ extends modulo $`p^{t+1}`$ by adding $`cp^t`$: the square changes by $`2bcp^t\bmod p^{t+1}`$, so a unique suitable residue $`c\bmod p`$ exists. Hence $`(1,b)`$ works modulo all powers.

For every odd prime $`p`$, minus one is a sum of two squares modulo $`p`$: the sets $`\{a^2:a\in\mathbb F_p\}`$ and $`\{-1-b^2:b\in\mathbb F_p\}`$ each have size $`(p+1)/2`$, so intersect. At least one square root is nonzero modulo $`p`$. Keep the other fixed and lift the nonzero root by the same calculation, giving a triple $`(1,a,b)`$ modulo every odd prime power.

For powers of two:

- Modulo two the pair $`(1,1)`$ works.
- Modulo four the tuple $`(1,1,1,1)`$ works.

Modulo eight use $`(1,1,1,1,2)`$. Suppose the tuple has already been lifted modulo $`2^t`$ for $`t\geq3`$. Keep the first entry one and select another odd coefficient $`b`$. If necessary add $`2^{t-1}`$ to it. The change in its square is

```math
(b+2^{t-1})^2-b^2=2^t b+2^{2t-2}=2^t\pmod{2^{t+1}}.
```

Thus exactly the next bit of the square sum is toggled, preserving earlier congruences and oddness. Repeat to lift to every higher power of two.

Pad the local tuples with zeros to the maximum needed length, always keeping first entry one. Combine each coordinate by CRT. These constructions attain all table entries.

## Linear-label variant and limits

The condition can also be stated for linear maps $`T_i:G\to G`$ over $`\mathbb Z_d`$ in place of scalar labels, replacing $`P_{a_ix}`$ by $`P_{T_ix}`$. If moments must have unit magnitude on every state's unsigned group, each $`T_i`$ preserves every free maximal isotropic submodule. To see this, all operators labelled by such a submodule commute and have a common eigenvector. Its unsigned subgroup is exactly the submodule: an additional eigenlabel would have to be in its symplectic orthogonal, which equals the submodule. In fact any label outside this submodule has zero expectation: conjugation by a noncommuting stabilizer multiplies it by a nontrivial phase. These common eigenstates satisfy the stated strict gap.

CRT reduces to a prime-power local ring. A primitive vector $`u`$ extends to a symplectic basis: a unit coordinate supplies a partner of bracket one, the pair splits off a nondegenerate free rank-two summand, and induction gives a basis of its free nondegenerate orthogonal complement. In that basis the intersection of all free maximal isotropic submodules containing $`u`$ is its line: choose either basis vector of each remaining conjugate pair to exclude all other coordinates. Thus $`T_i u`$ lies on this line. Apply this to each standard basis vector and to the sum of each distinct pair of basis vectors. Linearity forces the scalar of each standard basis vector to agree, so $`T_i=a_i I`$. CRT combines the scalars. The same commutation and detection conditions and the exact table therefore hold for this linear-label variant with its universal moment guarantee.

Neither classification excludes other kinds of measurements, adaptive settings or statistics lacking this moment guarantee. The theorem is an arithmetic characterization of a sampler architecture, not an unrestricted learning-width lower bound.

The [companion fresh-packet comparison](primitive_extraction.md) makes this limitation concrete: at dimension eight and one or two sites, general four-copy POVMs can report a primitive stabilizer label unambiguously with positive probability. At dimension eight and at least five sites an arbitrary-POVM obstruction instead holds for that fresh primitive-output task, and a direct five-copy sampler is sufficient. This separate threshold does not impose the fresh-packet and zero-error restrictions on the learning model here.

## Preprocessing

Knowing the prime-power factorization, one can construct a shortest tuple through finite-field square roots, the lifts above and CRT. Even without factoring, a universal five-entry tuple follows from a four-square decomposition of $`d-1`$. A four-square decomposition may be found by classical search; no bit-complexity optimum for that preprocessing is asserted. This computation is independent of the input state; the sample budget uses the distinct prime-factor count, supplied or precomputed as in the [model](model.md).

The gate count assumes native modular shears and local Fourier gates. Realizing these gates on another hardware encoding requires a separate cost analysis. The resource in the restricted theorem is coherent input-copy block size, not arbitrary auxiliary qudits or experimental runtime.
