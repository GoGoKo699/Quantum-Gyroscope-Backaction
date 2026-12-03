# Gyroscope readout and disturbance

An angular-momentum-conserving apparatus can read spin order relative to a finite reference. The information comes from interference between the two copies of the total-spin-$`j`$ representation. A joint instrument can preserve the amplitudes that determine the leading reference flip while retaining a nonzero readout contrast. In a streaming measurement, discarding the first spin turns its flip into a mixture. The second spin can repair some of that loss, subject to its angular-momentum coupling.

1. [Model](model.md) defines the input, both schedules, the guessing bias and the retained-reference cost.
2. [Exact joint frontier](joint-frontier.md) derives the one-variable optimum, constructs the attaining instrument and expands its weak-bias limit.
3. [Streaming frontier](streaming.md) proves matching quadratic bounds for a classical record and analyzes scalar coherent memory.
4. [Implementation](implementation.md) connects the block matrices to invariant controls and pointer requirements.
5. [Exact return and scope](exact-return.md) tests the zero-disturbance endpoint with spinful environments and states the limits of the quantitative law.

[Related work](../references/RELATED_WORK.md) identifies inherited ingredients. [Learning](../learning/README.md) and [verification](../verification/README.md) provide independent routes through the account.
