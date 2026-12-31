# Thirty milestones

The project requires fourteen background milestones and sixteen innovation milestones. The first phase connects the Weyl calculus, finite-module arithmetic and quantum information bounds. The second follows the complete scientific argument: a measurement, exact classical recovery, arithmetic width, matching lower bounds, and their joint interpretation. Later milestones use the earlier milestones as conceptual dependencies, not as prerequisites expressing any particular reader's assessment history.

The single [educational anchor](ANCHOR.md) is Watrous, *The Theory of Quantum Information* (2018), abbreviated **TQI**. Section numbers refer to that edition. Project-specific algebra and proofs are cited separately.

## Phase I — Background and preliminaries (M01–M14)

### M01 — Quantum registers and supply of copies

- **Central question:** What does access to repeated preparations of an unknown qudit state mean?
- **Understanding target:** Distinguish a dimension-$`d`$ physical register, an $`n`$-qudit state, and multiple independently supplied identical copies.
- **Dependencies and story role:** Entry point; identifies the physical input and the resource to be counted.
- **Conceptual connection:** A collection of copies forms a tensor product, while the availability of a large tensor product does not prescribe how many copies the algorithm must jointly measure.
- **Source pointers:** TQI §2.1.2; [Model](../science/model.md).

### M02 — Shift and phase operators

- **Central question:** What do the discrete shift and phase operators do to a basis state?
- **Understanding target:** Explain the actions of $`X`$, $`Z`$ and their ordered products at general $`d`$, including even and composite dimensions.
- **Dependencies and story role:** M01; identifies the operators whose exact eigenvector symmetries we seek.
- **Conceptual connection:** Computation basis positions and phases are complementary data, joined by the discrete Fourier transform.
- **Source pointers:** TQI §4.1.2; [Model](../science/model.md), [Worked example](WORKED_EXAMPLE.md).

### M03 — The projective Weyl multiplication law

- **Central question:** Why do Weyl labels add even though their operators need not commute?
- **Understanding target:** Derive the scalar multiplication phase and the alternating commutation relation, and distinguish these two expressions.
- **Dependencies and story role:** M02; explains the obstruction that the measurement must cancel.
- **Conceptual connection:** A projective representation differs from an ordinary additive-group representation by a phase; not all Weyl measurements admit a common eigenbasis on one copy.
- **Source pointers:** TQI §4.1.2; [Model](../science/model.md), [Measurement](../science/measurement.md).

### M04 — Exact eigenvector symmetries and the unsigned subgroup

- **Central question:** Why does a Weyl expectation of modulus one identify an exact symmetry of a pure state?
- **Understanding target:** Relate equality in Cauchy–Schwarz to the eigenvector property, explain closure under Weyl labels, and distinguish unsigned labels from eigenvalue signs or phases.
- **Dependencies and story role:** M02–M03; turns individual operators into a subgroup to be learned.
- **Conceptual connection:** The project targets the state-specific isotropic submodule of all exact Weyl eigenvector symmetries, which need not be maximal.
- **Source pointers:** TQI §1.1.2–1.1.3; [Model](../science/model.md).

### M05 — The separation promise

- **Central question:** Why is a gap needed to identify an exact subgroup from finitely many copies?
- **Understanding target:** Distinguish exact membership from a promise excluding all near-unit-modulus expectations outside the subgroup.
- **Dependencies and story role:** M04; identifies the statistical difficulty parameter.
- **Conceptual connection:** The gap permits a finite resource bound; silently replacing the promise by approximate stabilizer membership would change the task.
- **Source pointers:** [Model](../science/model.md), [Worked example](WORKED_EXAMPLE.md).

### M06 — Prime powers and the Chinese remainder theorem

- **Central question:** Why is arithmetic over a composite-dimensional qudit not ordinary linear algebra over one finite field?
- **Understanding target:** Explain prime-power decomposition, zero divisors and torsion, and recognize $`\mathbb Z_d`$ as a ring.
- **Dependencies and story role:** M02, M04; sets up the decomposition used in both statistical recovery and the converse.
- **Conceptual connection:** Prime factors supply independent layers of algebraic structure without requiring every prime-power exponent to increase the copy budget.
- **Source pointers:** TQI §4.1.2 for modular Weyl notation; [Model](../science/model.md), [Upper bound](../science/copy_upper.md), [Width](../science/width.md).

### M07 — Finite characters and annihilators

- **Central question:** How can character outcomes determine a subgroup of Weyl labels?
- **Understanding target:** Define character evaluation through the ordinary modular dot product, explain the annihilator and double-annihilator identities, and distinguish this pairing from the Weyl commutation form.
- **Dependencies and story role:** M03–M04, M06; introduces the bridge from quantum observations to classical generators.
- **Conceptual connection:** Learning the annihilator from dual data is equivalent to learning the original subgroup exactly.
- **Source pointers:** [Model](../science/model.md), [Upper bound](../science/copy_upper.md).

### M08 — Spectral measurements and classical outputs

- **Central question:** What can be measured in one experiment on a finite quantum register?
- **Understanding target:** Distinguish a general measurement from a projective measurement in a joint eigenbasis and express eigenvalue expectations as averages over outcomes.
- **Dependencies and story role:** M01, M03; supplies the measurement language used to build a classical distribution.
- **Conceptual connection:** The upper bound deliberately uses a special commuting measurement, whereas the lower bound permits every collective measurement.
- **Source pointers:** TQI §2.3.1–2.3.3; [Measurement](../science/measurement.md), [Lower bound](../science/copy_lower.md).

### M09 — Fourier measurement and reversible modular arithmetic

- **Central question:** How can a desired character measurement be implemented rather than merely defined abstractly?
- **Understanding target:** Explain the eigenbasis of the modular shift, and why modular additions with unit diagonal define invertible permutations of computational basis labels.
- **Dependencies and story role:** M02, M08; prepares the concrete circuit for the multi-copy measurement.
- **Conceptual connection:** A reversible change of coordinates isolates a shift on one register and phase observables on others.
- **Source pointers:** TQI §4.1.2; [Measurement](../science/measurement.md), [Worked example](WORKED_EXAMPLE.md).

### M10 — Generating a finite abelian group

- **Central question:** How can a finite subgroup be generated using field-level rank tests?
- **Understanding target:** Distinguish a finite primary group, its quotient modulo multiplication by its prime, and its subgroup of prime-torsion elements.
- **Dependencies and story role:** M06–M07; prepares the dimension bound and lifting argument.
- **Conceptual connection:** For generation purposes, the quotient detects missing directions even when ring elements have different additive orders.
- **Source pointers:** [Upper bound](../science/copy_upper.md).

### M11 — Progress probabilities and confidence

- **Central question:** How does a lower bound on the conditional probability of rank progress yield a fixed-sample guarantee?
- **Understanding target:** Reason about trials whose success probabilities are bounded conditionally on previous results, and use binomial domination, concentration and a union bound.
- **Dependencies and story role:** M05, M10; provides the probabilistic mechanism of the upper bound.
- **Conceptual connection:** The number of useful independent generators is bounded; the gap controls the expected waiting time and confidence controls the tail.
- **Source pointers:** TQI §1.2.2 for probability concepts; [Upper bound](../science/copy_upper.md) for the project-specific argument.

### M12 — Quantum state discrimination with multiple copies

- **Central question:** How much information can any measurement extract about a hidden state label?
- **Understanding target:** Apply the Holevo–Helstrom theorem to two pure-state tensor powers and understand the primal and dual optimization for general state discrimination.
- **Dependencies and story role:** M01, M08; establishes the tools for confidence and independent-factor lower bounds.
- **Conceptual connection:** Overlaps of distinct states multiply on tensor powers, but their optimal discrimination is still a joint-measurement problem.
- **Source pointers:** TQI §3.1.1 (Theorem 3.4), §3.1.2; [Lower bound](../science/copy_lower.md).

### M13 — Information, entropy and symmetric excitation sectors

- **Central question:** How can a large family of hidden labels require many copies even under joint measurement?
- **Understanding target:** Explain the Holevo information bound, Fano-type inference from reliable label recovery, and why coherent placements in a tensor-power excitation sector do not supply independent hidden information.
- **Dependencies and story role:** M01, M08, M12; completes the information-theoretic toolkit for the dimension-dependent converse.
- **Conceptual connection:** Bounding the dimension of the information-bearing sector limits the extractable information more sharply than treating every supplied copy as fully informative.
- **Source pointers:** TQI §5.1, §5.2.1–5.2.2, §5.3.3 (Theorem 5.49), §7.1.1; [Lower bound](../science/copy_lower.md).

### M14 — The complete learning question and resource ledger

- **Central question:** What would constitute an optimal solution of this exact subgroup-learning problem?
- **Understanding target:** Integrate the unsigned target, uniform gap, failure probability, dimensions, distinct prime factors, total state copies and peak coherent input-copy count.
- **Dependencies and story role:** M01–M13; synthesizes the background and makes the intended upper and lower bounds comparable.
- **Conceptual connection:** A matching unconditional copy lower bound can coexist with an upper bound using a bounded number of coherent copies plus classical postprocessing.
- **Source pointers:** [Model](../science/model.md), [Upper bound](../science/copy_upper.md), [Lower bound](../science/copy_lower.md).

## Phase II — Narrative and innovation (M15–M30)

### M15 — Cancelling the Weyl multiplication phase

- **Central question:** How can several copies turn a projective Weyl representation into an ordinary one?
- **Understanding target:** Explain why a coefficient vector with first coordinate one and sum of squares zero modulo the dimension gives an exactly commuting tensor-product representation.
- **Dependencies and story role:** M03, M06, M08; introduces the central measurement mechanism.
- **Conceptual connection:** The four-square theorem supplies a vector of length at most five, and the first coordinate preserves the original off-subgroup signal.
- **Source pointers:** [Measurement](../science/measurement.md), [Width](../science/width.md).

### M16 — The explicit measurement circuit

- **Central question:** How is the commuting family diagonalized with a short modular circuit?
- **Understanding target:** Trace the reversible shear, the Fourier basis of the first coordinate, the computational basis on the remaining registers, and the weighted classical sum.
- **Dependencies and story role:** M09, M15; converts the abstract representation into an implementable measurement.
- **Conceptual connection:** The same cancelling coefficient relation that removes the projective phase also removes the unwanted coordinate-dependent phase after the shear.
- **Source pointers:** [Measurement](../science/measurement.md), [Worked example](WORKED_EXAMPLE.md).

### M17 — The product characteristic function

- **Central question:** Which statistics of the hidden state are encoded in the measurement output?
- **Understanding target:** Derive the product of Weyl expectations as the characteristic function, and explain why all subgroup members have modulus one while every nonmember retains the gap.
- **Dependencies and story role:** M04–M05, M07, M15–M16; proves the measurement has the intended statistical signal.
- **Conceptual connection:** The first coefficient is one so the single-copy nonmembership gap cannot disappear in the product; the remaining factors have magnitude at most one.
- **Source pointers:** [Measurement](../science/measurement.md).

### M18 — Baseline subtraction

- **Central question:** Why are differences of outcomes, rather than the outcomes themselves, the right samples for exact learning?
- **Understanding target:** Explain how an unknown common character phase restricts the output to a coset and why subtracting one independent baseline moves every subsequent outcome to the annihilator.
- **Dependencies and story role:** M07, M17; prepares the samples on the correct classical group.
- **Conceptual connection:** Conditioning on the baseline preserves independence of the later outcomes and preserves the modulus bounds on the relevant characters.
- **Source pointers:** [Upper bound](../science/copy_upper.md), [Worked example](WORKED_EXAMPLE.md).

### M19 — Escape from any proper subgroup

- **Central question:** Why cannot the difference distribution be trapped with high probability in a smaller subgroup?
- **Understanding target:** Explain reduction to a maximal proper subgroup of prime index and averaging its quotient characters to bound its probability mass.
- **Dependencies and story role:** M05, M07, M18; establishes a uniform one-step rank-progress bound.
- **Conceptual connection:** Off-target character bias excludes concentration on any subgroup that would obstruct complete generation.
- **Source pointers:** [Upper bound](../science/copy_upper.md).

### M20 — Spanning a prime-level quotient

- **Central question:** How many successful escape steps are sufficient for each prime direction?
- **Understanding target:** Explain why the primary quotient has vector-space dimension at most twice the number of qudits and why rank increases with the escape probability until reaching that dimension.
- **Dependencies and story role:** M10–M11, M19; quantifies how many discoveries can be required.
- **Conceptual connection:** The dimension bound depends on the number of ambient generators, not on the size of the prime or its exponent.
- **Source pointers:** [Upper bound](../science/copy_upper.md).

### M21 — Lifting generators from the quotient

- **Central question:** Why does spanning modulo the prime certify generation of the whole primary subgroup?
- **Understanding target:** Reason through repeated substitution of a putative generating submodule plus the prime multiple and the eventual vanishing of high prime powers.
- **Dependencies and story role:** M06, M10, M20; proves that a rank condition suffices for exact recovery even over a ring.
- **Conceptual connection:** One quotient per prime controls generation of every layer of its primary group; no copy cost proportional to the exponent is needed.
- **Source pointers:** [Upper bound](../science/copy_upper.md).

### M22 — The total upper-bound protocol

- **Central question:** How are the measurement and finite-module arguments assembled into one success guarantee?
- **Understanding target:** Track a baseline, independent later shots, concentration at each prime, the union bound over distinct primes, and double annihilation of the recovered subgroup.
- **Dependencies and story role:** M15–M21; completes the constructive proof.
- **Conceptual connection:** The number of required copies is proportional to the sum of the site count and logarithmic confidence term, divided by the gap. Classical arithmetic, dimension-dependent preprocessing and peak coherent width have separate costs.
- **Source pointers:** [Measurement](../science/measurement.md), [Upper bound](../science/copy_upper.md).

### M23 — Minimum width within the coefficient-vector class

- **Central question:** Which arithmetic features determine whether two, three, four or five copy coefficients are necessary in this construction?
- **Understanding target:** Explain the odd-prime square criterion, the parity obstruction modulo four and eight, lifting to prime powers, and combining local solutions by the Chinese remainder theorem.
- **Dependencies and story role:** M06, M15; makes the separate coherent-width statement precise.
- **Conceptual connection:** Divisibility properties of the qudit dimension affect the shortest primitive phase-cancelling vector, without changing the order of the total-copy complexity. The one- and two-qudit fresh four-copy witnesses at dimension eight demonstrate why the moment-class minimum cannot be transferred to every POVM; their single-label task has a different promise and output.
- **Source pointers:** [Width](../science/width.md), [Worked example](WORKED_EXAMPLE.md), [Companion comparison](../science/primitive_extraction.md).

### M24 — A hidden-subspace family of promised states

- **Central question:** Can many different exact stabilizer subgroups be encoded in states that are nearly indistinguishable?
- **Understanding target:** Explain the dominant basis component, the smaller component distributed over an embedded prime-field subspace, and the exact subgroup that reveals that subspace.
- **Dependencies and story role:** M04–M06, M12; constructs the family for the first lower bound.
- **Conceptual connection:** The hidden labels carry a large amount of classical information, yet only a small-amplitude part of one state can reveal them.
- **Source pointers:** [Lower bound](../science/copy_lower.md).

### M25 — Maintaining the strict gap and averaging the hidden phase

- **Central question:** Why do the lower-bound instances remain valid under the same promised gap, including when the relative phase is varied?
- **Understanding target:** Explain the uniform expectation bound for phases, diagonal Weyls and shifted Weyls, and how a shared uniformly randomized relative phase removes cross-sector coherence in the ensemble average.
- **Dependencies and story role:** M05, M24; ensures the converse uses instances inside the actual problem and prepares the entropy calculation.
- **Conceptual connection:** A lower bound may give the learner a uniformly chosen valid state with an unknown phase rather than assume noise or a promise violation. The hidden-phase technique is credited in the scientific proof.
- **Source pointers:** [Lower bound](../science/copy_lower.md); Liu et al., [arXiv:2609.35656v1](https://arxiv.org/abs/2609.35656v1), §5.

### M26 — The site-count lower bound

- **Central question:** Why does hiding a vector subspace enforce a number of copies linear in the number of sites and inverse in the gap?
- **Understanding target:** Relate the count of possible subspaces to label information, the excitation count to the informative-sector dimension, and the Holevo and Fano inequalities to the required number of copies.
- **Dependencies and story role:** M13, M24–M25; proves the dimension-dependent converse rather than merely comparing to the upper algorithm.
- **Conceptual connection:** Information per rare excitation is bounded by its state-space dimension; a large hypothesis family forces a proportionate supply of excitations.
- **Source pointers:** TQI §5.3.3, §7.1.1; [Lower bound](../science/copy_lower.md).

### M27 — The small-error lower bound

- **Central question:** Why must the copy budget grow logarithmically with inverse failure probability?
- **Understanding target:** Reduce subgroup recovery to discrimination of two promised pure states whose squared overlap is close to one, and use tensor powers and the exact binary success formula.
- **Dependencies and story role:** M12, M24–M25; establishes the confidence-dependent converse, including small site counts.
- **Conceptual connection:** Even one hidden binary label cannot be learned with arbitrarily high reliability at fixed copy cost.
- **Source pointers:** TQI §3.1.1; [Lower bound](../science/copy_lower.md).

### M28 — The cost of learning every prime-factor label

- **Central question:** Why does the number of distinct prime factors also appear logarithmically in the optimal copy cost?
- **Understanding target:** Explain how independent binary hidden labels in distinct CRT factors produce a product ensemble and why optimal all-label decoding success is a product of the one-label optima, even with a joint measurement.
- **Dependencies and story role:** M06, M12, M27; establishes the remaining logarithmic term in the converse.
- **Conceptual connection:** Correctly identifying the entire subgroup requires simultaneous correct recovery of all encoded bits, not a high average success across factors.
- **Source pointers:** TQI §3.1.2; [Lower bound](../science/copy_lower.md).

### M29 — Matching upper and lower bounds

- **Central question:** Why does combining the three necessary resources close the asymptotic copy-complexity question?
- **Understanding target:** Explain why a maximum of the three lower bounds is within a universal factor of their sum, compare it with the constructive bound, and retain the precise gap and confidence regime.
- **Dependencies and story role:** M14, M22, M26–M28; integrates the complete resource theorem.
- **Conceptual connection:** In the stated regime the optimal copy count scales as $`\Theta\left(\frac{n+\ln(\ell/\delta)}{\varepsilon}\right)`$. Here $`\ell`$ is the number of distinct prime factors and $`\delta`$ is the maximum failure probability. The lower bound allows arbitrary joint measurements, not just the constructive measurement.
- **Source pointers:** [Model](../science/model.md), [Upper bound](../science/copy_upper.md), [Lower bound](../science/copy_lower.md).

### M30 — What the theorem does, and does not, establish

- **Central question:** How should the result be used and compared with other quantum learning results?
- **Understanding target:** Distinguish the optimal total-copy theorem from peak coherent input-copy width and its restricted arithmetic classification; explain exact unsigned subgroup learning under a pure-state gap versus tomography, noisy-input recovery, eigenvalue-phase reconstruction, and gate-level accounting. State the unique fresh-packet promise, primitive output, and no-error condition of the companion result, and contrast its five-copy lower and upper bounds with this learning architecture.
- **Dependencies and story role:** M14–M29; final synthesis, joining the measurement, arithmetic recovery and information limits into one bounded contribution.
- **Conceptual connection:** The construction reduces the unknown-state copy task to finite-group generation without requiring a coherent measurement over all copies. The converse proves optimal copy scaling but not a globally minimum coherent width. The companion's arbitrary-POVM obstruction uses exact wrong-label tensor spans without any earlier data; a subgroup learner can use a baseline and need not emit individual certified labels. Known dimension data and arithmetic preprocessing remain separate from state-copy costs.
- **Source pointers:** TQI §2.3.1, §4.1.2, §7.1.1; [Model](../science/model.md), [Measurement](../science/measurement.md), [Upper bound](../science/copy_upper.md), [Lower bound](../science/copy_lower.md), [Width](../science/width.md), [Worked example](WORKED_EXAMPLE.md), [Companion comparison](../science/primitive_extraction.md).

## Applying the final milestone to [learning prime symmetries with shared erasures](../science/shared-erasures.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (Cambridge, 2018) for the relation between channels, measurement effects and outcome probabilities. Check phase cancellation at dimension six. Condition on the common count of complete reports before combining the prime error probabilities. Compare your calculation with the [finite check](../verification/check_shared_erasures.py).
