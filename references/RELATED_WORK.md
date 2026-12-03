# Related work

## Directional references and their degradation

Bartlett, Rudolph, Spekkens, and Turner analyze finite spin gyroscopes used for repeated relative measurements. Their directional example adds a spin-half probe to the reference and measures the two available total-spin sectors. For the modeled stream, the number of uses at a specified accuracy can grow quadratically with the reference size. They distinguish the induced state update from the quality of the next measurement and invite a quantitative information–degradation tradeoff. [New Journal of Physics 8, 58 (2006)](https://doi.org/10.1088/1367-2630/8/4/058)

The one-probe representation decomposition in the [streaming proof](../science/streaming.md) is shared with that model. Here each round supplies one up and one down spin, gives a binary order score at tunable bias, and assigns unconditional infidelity to the same gyroscope. The joint mechanism uses multiplicity within a single total-spin sector. A comparison against any streaming classical feedback instrument, including weak measurements, then gives the disturbance exponent separation.

Ahmadi, Jennings, and Rudolph follow selective reference dynamics and allow an extra stream of polarized particles to compensate mean rotational drift. Their analysis establishes that conditioning and supplied polarization can change reference degradation. In the present model only the two offered signal spins can exchange angular momentum with the gyroscope, and the cost measures return of a pure reference in one round. [Physical Review A 82, 032320 (2010)](https://doi.org/10.1103/PhysRevA.82.032320)

Bartlett, Rudolph, and Spekkens show how to read relative information with invariant joint measurements. The standard twirl turns the unknown frame into a restriction to the invariant algebra, which resolves total spin and acts on multiplicity. Here that reduction is used to optimize an instrument, including its returned reference state and the interference that survives between total-spin sectors. [Physical Review A 70, 032321 (2004)](https://doi.org/10.1103/PhysRevA.70.032321)

## Antiparallel directional signals

Gisin and Popescu compare antiparallel and parallel spin encodings of an unknown direction. Sacchi gives the optimal information–disturbance frontier for the antiparallel direction-estimation task with fidelity of the full two-spin signal as the return score. Sacchi also explains how the tradeoff changes when an earlier analysis tests the marginal fidelity of one signal. Here the outcome is a rotation-invariant order bit relative to a supplied gyroscope. The probes are consumed, and the fidelity target is the separate reference. The matched streaming bound uses the causal time at which the first probe is discarded. [Physical Review Letters 83, 432 (1999)](https://doi.org/10.1103/PhysRevLett.83.432) · [Physical Review A 114, 022466 (2026)](https://doi.org/10.1103/bgxx-s3qj)

## Exact return

Marvian and Spekkens give a general no-broadcasting theorem for asymmetry. It constrains using a bounded quantum reference to implement a nonsymmetric operation while leaving the reference unchanged. The [exact-return argument](../science/exact-return.md) here uses preservation of overlaps for the orbit of two already direction-dependent signals. Its conclusion concerns an invariant classical record and holds for the prescribed pair even when spinful environments are allowed. The positive-disturbance laws use the more restrictive scalar-environment model. [Physical Review Letters 123, 020404 (2019)](https://doi.org/10.1103/PhysRevLett.123.020404)

The [educational bridge](../learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) identifies the representation and reference-frame results used throughout. Bibliographic entries are available in [references.bib](references.bib).
