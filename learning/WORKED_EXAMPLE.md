# Worked example: an eight-level qudit

This example illustrates a promised pure state that does not need to be a stabilizer state. It also makes the non-field arithmetic visible. Set $`n=1`$, $`d=8`$, and $`\omega=e^{2\pi i/8}`$. All labels and outcome coordinates are taken modulo eight.

## 1. A state and its unsigned subgroup

Take

```math
|\psi\rangle=\frac{\sqrt{7}}{\sqrt{8}}|0\rangle+\frac{1}{\sqrt{8}}|4\rangle.
```

Let $`W_{v,w}=P_{(v,w)}=X^vZ^w`$, where $`P_{(v,w)}`$ is the notation used in the [model](../science/model.md). If $`v=0`$, the expectation is

```math
\langle\psi|W_{0,w}|\psi\rangle=\frac78+\frac18(-1)^w.
```

It equals one for even $`w`$ and $`3/4`$ for odd $`w`$. A shift by four interchanges the occupied basis vectors, giving

```math
\langle\psi|W_{4,w}|\psi\rangle=\frac{\sqrt 7}{8}[1+(-1)^w];
```

any other nonzero shift has zero overlap with the support. Consequently the exact unsigned subgroup and its ordinary annihilator are

```math
L=\{(0,0),(0,2),(0,4),(0,6)\},\qquad
H=L^{\mathrm{ann}}=\mathbb Z_8\times\{0,4\}.
```

The largest modulus outside $`L`$ is $`3/4`$. This state therefore satisfies the strict gap promise at, for example, $`\varepsilon=1/16`$. It has only four unsigned stabilizer labels, not eight. In fact every label in this subgroup has both coordinates even, so it contains no primitive label. This promised learning input lies outside the free maximal isotropic stabilizer promise in the [companion fresh-extraction problem](../science/primitive_extraction.md). The two five-copy statements consequently concern distinct tasks.

## 2. A commuting five-copy measurement

Choose the coefficient vector

```math
a=(1,1,1,1,2),\qquad \sum_{i=1}^{5}a_i^2=8\equiv 0\pmod 8.
```

The five-copy operators $`U_{v,w}=\bigotimes_{i=1}^5 W_{a_i v,a_i w}`$ form an ordinary unitary representation: their Weyl multiplication phase is one. For this value of $`d`$, five is the minimum length in the [primitive coefficient-vector class](../science/width.md).

On the five input position registers, apply the reversible transformation

```math
y_1=q_1,\qquad y_i=q_i-a_i q_1\pmod 8\quad (i=2,3,4,5).
```

Four controlled modular additions suffice for this transformation. Fourier-measure the first register in the basis

```math
|\widetilde r\rangle=\frac{1}{\sqrt8}\sum_{j=0}^{7}\omega^{-rj}|j\rangle
```

and measure the other four in the computational basis. Combine the classical outcomes as

```math
s=y_2+y_3+y_4+2y_5\pmod 8,\qquad Y=(r,s).
```

A simultaneous shift of the original input registers by $`a_i v`$ becomes a shift by $`v`$ on the first transformed register only. Its phase is $`\omega^{vr}`$ in that Fourier basis. The original $`Z`$ phases become $`\omega^{ws}`$ because the coefficient of $`y_1`$ vanishes modulo eight. This explains why the measurement reports an ordinary character of the label group.

## 3. Exact outcome probabilities

Write $`F(v,w)=\mathbb E[\omega^{vr+ws}]`$ for the characteristic function of the outcome. The product-state input gives

```math
F(v,w)=\langle\psi|W_{v,w}|\psi\rangle^4
       \langle\psi|W_{2v,2w}|\psi\rangle.
```

The only possibly nonzero cases are $`F(0,w)=1`$ for even $`w`$, $`F(0,w)=81/256`$ for odd $`w`$, and $`F(4,w)=49/256`$ for even $`w`$. Therefore Fourier inversion yields zero probability unless $`s=0`$ or $`s=4`$. The sixteen nonzero probabilities can be grouped into four classes:

| Parity of r | s | Probability of each individual outcome |
|---|---:|---:|
| even | 0 | 193/2048 |
| odd | 0 | 9/128 |
| even | 4 | 7/128 |
| odd | 4 | 63/2048 |

Each row represents four values of $`r`$; the probabilities sum to one. The support itself is $`H`$ in this example because the stabilizer eigenvalues are one. For a general input the support can instead be in a coset of $`H`$, and the baseline is essential.

## 4. Recover the subgroup

For illustration, suppose the first three independent shots happened to give

```math
Y_0=(0,0),\qquad Y_1=(1,0),\qquad Y_2=(0,4).
```

These are all positive-probability outcomes in the preceding table. The differences generate exactly

```math
K=\langle (1,0),(0,4)\rangle=\mathbb Z_8\times\{0,4\}=H.
```

An unknown label $`(v,w)`$ annihilates these generators if and only if

```math
v\equiv0\pmod8,\qquad 4w\equiv0\pmod8.
```

The second equation says $`w`$ is even, not necessarily zero. Thus the algorithm returns the four labels in $`L`$ exactly. Treating these data as ordinary vector-space data over a field would lose this torsion constraint.

Three shots here use fifteen total copies, with only five coherent at once. This is an illustrative successful outcome sequence, not a three-shot worst-case guarantee. The general confidence guarantee follows from [the rank-generation upper bound](../science/copy_upper.md), and its dependence on the gap and confidence is matched by [the information-theoretic lower bound](../science/copy_lower.md).
