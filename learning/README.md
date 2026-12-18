# Learning route

This route explains how a joint measurement on a few copies, followed by arithmetic on a module over a finite ring, can determine an unknown state's exact unsigned stabilizer subgroup. The same question also has information-theoretic limits that apply even to collective measurements on all supplied copies.

Start with the following sequence:

1. [Educational anchor and bridge](ANCHOR.md): a single textbook, with specific sections mapped to the notation and tools needed here.
2. [Thirty milestones](MILESTONES.md): the conceptual dependencies from single-qudit operators to the optimal copy-complexity theorem.
3. [Worked example](WORKED_EXAMPLE.md): one eight-level qudit, five simultaneous copies, and an explicit subgroup recovered from possible measurement outcomes.

For a direct mathematical route, see [the model](../science/model.md), [the measurement](../science/measurement.md), [the upper bound](../science/copy_upper.md), [the lower bound](../science/copy_lower.md), and [the restricted measurement-width result](../science/width.md).

Read the [companion-model comparison](../science/primitive_extraction.md) after milestones M23 and M30. It contrasts full subgroup learning with unambiguous one-packet primitive-label extraction, and follows the direct five-copy construction back to the Weyl multiplication law.

The central distinction is between the number of state copies consumed and the number that must participate in one coherent measurement. The lower bound concerns the first resource even without a restriction on the second. The arithmetic width classification concerns a specified class of measurements, not all possible quantum measurements.
