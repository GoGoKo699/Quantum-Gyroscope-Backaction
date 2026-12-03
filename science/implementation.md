# Implementing the joint readout with invariant controls

The [attaining instrument](joint-frontier.md#an-attaining-two-outcome-instrument) operates on the existing spin-$`j`$ reference and two labeled spin-half probes, with a two-state spin-zero pointer. The pointer states transform trivially under spatial rotations. The input order sets the unknown bit. The chosen bias and spin size determine the gate parameters, independently of the unknown axis and bit.

## A conserving dilation

Let $`\mathcal K_+`$ and $`\mathcal K_-`$ be the full-register Kraus maps. They act as the two displayed matrices on the spin-$`j`$ multiplicity and as equal scalars on each other total-spin sector. Prepare a pointer state $`|0\rangle_P`$, and on that subspace implement the isometry

```math
|\psi\rangle\otimes|0\rangle_P\longmapsto
\mathcal K_+|\psi\rangle\otimes|0\rangle_P+
\mathcal K_-|\psi\rangle\otimes|1\rangle_P.
```

Kraus completeness makes this map isometric. Within each total-spin sector, the isometry is the identity on the spin representation tensored with a map on multiplicity and pointer. Completing an orthonormal basis within the latter spaces extends the isometry to an invariant unitary that conserves all components of total spin. On each one-dimensional multiplicity it suffices to apply a Hadamard gate to the pointer. On the spin-$`j`$ multiplicity the extension is a four-dimensional unitary. Measure the pointer in its prepared basis, report the associated sign, discard the probes, and release the same reference register.

The two couplings to total spin $`j`$ must remain coherent through this operation. The scalar pointer amplitude on total spin $`j+1`$ is also coherent with the triplet-coupled component of total spin $`j`$. Both components have amplitudes on the same reference-flipped laboratory state. Their interference is the origin of the small residual $`1-\cos\beta`$ in the proof. An apparatus that first records the value of total spin generally changes this interference and the disturbance.

## Exchange operators that address the multiplicity

Let $`\mathbf J`$ act on the gyroscope and $`\mathbf S_1,\mathbf S_2`$ act on the labeled probes with $`\hbar=1`$. An invariant operator that exchanges the singlet and triplet coupling is

```math
X_{\rm mult}=\frac{\mathbf J\cdot(\mathbf S_1-\mathbf S_2)}{\sqrt{j(j+1)}}.
```

In the notation of the [spin decomposition](joint-frontier.md#the-three-states-in-the-input-magnetic-subspace), the numerator maps $`|s\rangle`$ to $`j|A\rangle-\sqrt j|B\rangle=\sqrt{j(j+1)}|t\rangle`$. The operator is Hermitian and reverses sign under probe SWAP. Since both operators commute with all rotations, $`X_{\rm mult}`$ acts as Pauli $`X`$ throughout the spin-$`j`$ multiplicity and vanishes on the one-dimensional multiplicities. Its square is the spectral projector onto total spin $`j`$. If $`W_{12}`$ swaps the probes, then $`Z_{\rm mult}=-X_{\rm mult}^2W_{12}`$ acts as Pauli $`Z`$ in the ordered multiplicity $`(s,t)`$ and vanishes elsewhere. These operators, their Pauli $`Y`$ combination, and the projector give invariant controls on the multiplicity. The probe SWAP can be expressed as $`W_{12}=2\mathbf S_1\cdot\mathbf S_2+I/2`$.

With coherent access to these invariant operators and to the scalar pointer, their tensor products generate the four-dimensional block control. For example, expand a Hermitian generator of the required block unitary in Pauli products on multiplicity and pointer. Those terms act as scalars on the total-spin representation, and the projector allows the pointer-only terms to act on the target multiplicity. The prepared Hadamard on each other sector can be implemented by using the complementary projector. This is a synthesis in an ideal invariant control model. The exchange terms specify the spin operators, while hardware-specific synthesis of products, pulse strengths, timing, and physical connectivity depend on the apparatus.

## Resource and scope ledger

| Item | Role in the protocol |
| --- | --- |
| One spin-$`j`$ reference | Supplied in the unknown coherent orientation. The output is this same register. |
| Two spin-half probes | Both are used in each attempt. With separated arrivals, the first probe needs a coherent buffer until the second arrives. |
| One two-state spin-zero pointer | Records one of the two guesses on every run. Its states carry no angular momentum. |
| One invariant unitary | Acts on the reference, both probes, and the pointer. Its parameters depend on $`j`$ and the chosen bias. |
| Reference damage | The average infidelity includes either guess for either true label. |

The model allows arbitrary invariant operations on these registers and evaluates a single round with ideal controls. It provides an instrument-level comparison with [streaming access](streaming.md). A repeated-use protocol would need to account for the evolving reference state and for the angular-momentum resources supplied by each round. Allowing ancillary systems that can carry angular momentum expands the class of instruments and changes the scope of the converse.
