# Exact return with an angular-momentum reservoir

The quantitative frontiers use scalar pointers, so the gyroscope and whichever probes are available account for the complete angular momentum of the interaction. A covariant apparatus can instead exchange angular momentum with an ancillary system prepared in a rotation-invariant state. That enlarged operation class still has a strict zero-disturbance boundary.

**Exact-return proposition.** For the two signal orders and common unknown axis in the [model](model.md), any instrument with rotation-invariant guess probabilities has chance-level success if it returns the gyroscope exactly in every run. It may use rotation-covariant interactions and discard spinful ancillary systems. Exact return in average fidelity already implies the required pure return separately for each order and every positive-probability outcome.

To see this, dilate the full instrument to an isometry $`V`$. Include the guess record, the original signals and all discarded systems in its environment. Fixed initial ancillas can be included in the isometry by purification. Exact purity implies

```math
V\big(\lvert R_{\mathbf n}\rangle\otimes\lvert\chi_s(\mathbf n)\rangle\big)
=\lvert R_{\mathbf n}\rangle\otimes\lvert e_s(\mathbf n)\rangle
```

for unit environment vectors. When $`\mathbf m`$ and $`\mathbf n`$ are nonantipodal, the two spin coherent reference vectors have nonzero overlap. Isometry preserves the full overlap, so canceling the reference factor gives

```math
\big\lvert\langle e_s(\mathbf n)\mid e_t(\mathbf m)\rangle\big\rvert
=\big\lvert\langle\chi_s(\mathbf n)\mid\chi_t(\mathbf m)\rangle\big\rvert .
```

The equality extends to antipodal axes by continuity of the environment density matrices, which are partial traces of a fixed isometry applied to continuous input density matrices. For $`\mathbf m=-\mathbf n`$, the two pure signals $`\chi_+(\mathbf n)`$ and $`\chi_-(-\mathbf n)`$ are the same ray. Their environment density matrices are then equal, so the readout record has the same distribution. Orientation invariance makes the record distribution for order $`-`$ agree at $`\mathbf n`$ and $`-\mathbf n`$. The distributions at fixed orientation therefore coincide.

The endpoint proof allows the discarded systems to change their spin representation. The weak-bias exponents concern the more tightly specified [joint](joint-frontier.md) and [streaming](streaming.md) receivers. Determining the optimal positive-disturbance laws with an ancillary angular-momentum reservoir requires the corresponding dynamical or resource constraints.
