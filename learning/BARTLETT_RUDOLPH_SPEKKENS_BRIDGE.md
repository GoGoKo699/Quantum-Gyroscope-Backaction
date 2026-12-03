# From quantum reference frames to the gyroscope tradeoff

Stephen D. Bartlett, Terry Rudolph, and Robert W. Spekkens, *Reference frames, superselection rules, and quantum information*, **Rev. Mod. Phys. 79**, 555–609 (2007), is the educational anchor. Page numbers below use the open v3 copy of 10 April 2007. [Journal article](https://doi.org/10.1103/RevModPhys.79.555) · [Open full text](https://arxiv.org/pdf/quant-ph/0610030)

| Anchor sections | What to read for | Project route |
| --- | --- | --- |
| II.C, pp. 6–9 | A common rotation, the uniform group average, and the resulting decomposition into irreducible and multiplicity spaces. The paragraph following Eq. (2.19) distinguishes group-invariant Kraus operators from covariance of the map. | [Model](../science/model.md) · [Joint proof](../science/joint-frontier.md) |
| III.A.2, pp. 11–13 | Collective rotations of spin systems and the freely accessible multiplicities at fixed total spin. | [Joint proof](../science/joint-frontier.md) |
| VI.A.1–2, pp. 43–45 | A spin-coherent direction, the two total-spin sectors for a reference and one probe, and the interpretation of an invariant measurement as a comparison. Use the sector decomposition and the Born rule in Eq. (6.1). | [Model](../science/model.md) · [Streaming proof](../science/streaming.md) |
| VI.B.2, pp. 46–47 | A finite directional reference evolves during repeated measurements. Tracing out a used spin gives an update on the gyroscope. | [Streaming proof](../science/streaming.md) |
| V.A, pp. 28–30 | Two antiparallel spins in the task of reporting a spatial direction. Useful when comparing objectives. | [Model](../science/model.md) |

## Translate the reference and readout

The review's directional state $`|jz\rangle`$ is the project gyroscope $`|j,j\rangle`$ in coordinates chosen along its supplied direction. A single signal spin is $`|\uparrow\rangle`$ or $`|\downarrow\rangle`$ in those coordinates. The apparatus has access to the physical reference and to the slot order. Its Hamiltonians and readout can be chosen independent of orientation. Coordinatizing the reference along $`z`$ lets us calculate the result for any common rotation.

An invariant binary effect determines probabilities for the final decision. The optimization also needs an instrument, which specifies the output state of every branch. The project uses angular-momentum-conserving implementations with a pointer on which rotations act trivially. A scalar pointer can store a record or a coherent pointer state in the models that permit it. It carries zero spin. This is the physical condition behind using Kraus operators that individually commute with total angular momentum. [Model](../science/model.md) · [Implementation](../science/implementation.md)

## Move from one signal to the pair

For a gyroscope and one spin, adding angular momentum yields one copy each of $`J=j+1/2`$ and $`J=j-1/2`$. A scalar operation can apply separate amplitudes in those two sectors. The amplitudes set both the outcome contrast and how much of a down input is transferred to a flipped gyroscope after the signal is discarded.

For a gyroscope and two spins, the probe singlet and the probe triplet each contribute a copy of total $`J=j`$. The input sign is encoded in the relative amplitude of those copies. A joint instrument can mix them while keeping the spin representation fixed. Another part of the input occupies $`J=j+1`$. Preserving its interference with the $`J=j`$ triplet path helps to cancel the amplitude that flips the gyroscope. Arbitrarily measuring total $`J`$ would interrupt that interference. [Joint proof](../science/joint-frontier.md) · [Worked example](WORKED_EXAMPLE.md)

## Read the new tradeoff

The review's repeated-use example evaluates how well the output reference can compare directions on later trials. The project measures the infidelity of the returned gyroscope in one round and holds the current binary guessing bias $`\delta=2P_{\mathrm{correct}}-1`$ fixed. Averaging over every outcome weights errors by their actual frequency.

The jointly attainable frontier and the streaming converse are derived in the linked science. The simultaneous instrument can put the leading decision signal into the relative singlet and triplet amplitudes while leaving disturbance of order $`\delta^4/j`$. The streaming proof compares how much the first and second signal can contribute to the classical decision with the probability of flipping and restoring the reference. At small $`\delta`$ it forces order $`\delta^2/j`$ with the classical record. [Joint proof](../science/joint-frontier.md) · [Streaming proof](../science/streaming.md)
