# Project understanding map

The 12 background milestones build up from individual spin states to the access and return contract. The 18 narrative milestones follow the two proofs from their local amplitude constraints to the matched physical comparison. The [educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) maps the review sections to the scientific pages. The [worked example](WORKED_EXAMPLE.md) gives a calculation to follow alongside the map.

## Background and preliminaries

### M01 The physical direction

**Central question.** What makes the axis a resource in this experiment?

**Understanding target.** Interpret a polarized spin as the system supplying an axis and the up arrow as defined relative to that spin.

**Depends on.** This milestone starts the map.

**Conceptual connection.** A change of coordinate axes rotates every input together. The transmitter can define a shared direction physically even when the receiver lacks an independent axis.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), VI.A.1 · [Model](../science/model.md)

### M02 Adding one spin

**Central question.** What is the total angular momentum of a gyroscope and one signal?

**Understanding target.** Identify the two irreducible sectors of a spin $`j`$ combined with spin $`1/2`$ and interpret their different total-spin labels.

**Depends on.** [M01](#m01-the-physical-direction).

**Conceptual connection.** The two sector probabilities set the readout information available from a single spin.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), VI.A.1 · [Streaming proof](../science/streaming.md)

### M03 Adding the probe pair

**Central question.** How do two spin-half signals assemble into total spin?

**Understanding target.** Identify the singlet and triplet states and express the two orders of opposite spins as opposite relative signs in that basis.

**Depends on.** [M02](#m02-adding-one-spin).

**Conceptual connection.** The singlet and zero-magnetization triplet enter with a sign that depends on the probe order.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), V.A · [Joint frontier](../science/joint-frontier.md)

### M04 Common rotation

**Central question.** What comparison survives simultaneous rotation of all the inputs?

**Understanding target.** Explain why a common unknown rotation leaves the question of which slot is aligned well defined.

**Depends on.** [M01](#m01-the-physical-direction), [M03](#m03-adding-the-probe-pair).

**Conceptual connection.** A common group average preserves information stored in relative states. This underlies the use of rotation-invariant operations.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), II.C and VI.A.2 · [Model](../science/model.md)

### M05 Representation and multiplicity

**Central question.** What can vary at fixed total spin?

**Understanding target.** Distinguish the spin space, which transforms under a common rotation, from the multiplicity space, which labels different ways to obtain the same total spin.

**Depends on.** [M02](#m02-adding-one-spin), [M03](#m03-adding-the-probe-pair), [M04](#m04-common-rotation).

**Conceptual connection.** Operators can mix copies of one irrep while commuting with all rotation generators.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), II.C and III.A.2 · [Joint frontier](../science/joint-frontier.md)

### M06 The scalar pointer

**Central question.** What can an apparatus with zero spin record?

**Understanding target.** Explain how a pointer can record a label while contributing zero angular momentum, and relate this to each Kraus operator commuting with the generators.

**Depends on.** [M04](#m04-common-rotation), [M05](#m05-representation-and-multiplicity).

**Conceptual connection.** An allowed pointer can report or, when supplied as a resource, retain coherence across internal states. Its storage role is distinct from supplying angular momentum.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), II.C · [Implementation](../science/implementation.md)

### M07 Effects and instruments

**Central question.** What does an effect reveal about the retained reference?

**Understanding target.** Connect an effect to outcome probability and the full outcome maps to the postmeasurement state.

**Depends on.** [M06](#m06-the-scalar-pointer).

**Conceptual connection.** Instruments with the same effects may disturb the reference by different amounts.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), II.C · [Model](../science/model.md)

### M08 Tracing out signals

**Central question.** Where is the returned gyroscope in the final state?

**Understanding target.** Explain how discarding a probe leaves the reduced reference state, with branch weights determined by the complete instrument.

**Depends on.** [M02](#m02-adding-one-spin), [M07](#m07-effects-and-instruments).

**Conceptual connection.** Orthogonal discarded spin states can make a coherent joint output into a mixture on the reference.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), VI.B.2 · [Streaming proof](../science/streaming.md)

### M09 Binary contrast

**Central question.** How do the record distributions determine guessing probability?

**Understanding target.** Relate the total variation between the two record laws to the optimal equal-prior guessing bias $`\delta=2P_{\mathrm{correct}}-1`$.

**Depends on.** [M04](#m04-common-rotation), [M07](#m07-effects-and-instruments).

**Conceptual connection.** The full record can carry information across several steps, so the streaming comparison allows all earlier classical outcomes.

**Sources.** [Model](../science/model.md) · [Streaming proof](../science/streaming.md)

### M10 Reference infidelity

**Central question.** How is a reference change charged when one must always guess?

**Understanding target.** Interpret $`D`$ as one minus the overlap of the output reference with its initial pure state, averaged over both input orders and all records.

**Depends on.** [M07](#m07-effects-and-instruments), [M08](#m08-tracing-out-signals).

**Conceptual connection.** When only the top and adjacent magnetic levels can occur, infidelity is the total probability of leaving the top level.

**Sources.** [Model](../science/model.md) · [Worked example](WORKED_EXAMPLE.md)

### M11 Access to the first signal

**Central question.** Which resource does simultaneous readout add?

**Understanding target.** Identify the first signal as the system that is buffered for joint access and discarded before the second arrival in the classical streaming model.

**Depends on.** [M06](#m06-the-scalar-pointer), [M08](#m08-tracing-out-signals), [M09](#m09-binary-contrast).

**Conceptual connection.** Both access models use the same initial reference, signals, prior and guessing score. Their permitted intermediate quantum systems differ.

**Sources.** [Model](../science/model.md) · [Implementation](../science/implementation.md)

### M12 The complete comparison

**Central question.** What has to match for a claim about gentle readout?

**Understanding target.** State the two access models, the pointer constraint, the guaranteed output, the fixed bias and the average infidelity used to compare them.

**Depends on.** [M09](#m09-binary-contrast), [M10](#m10-reference-infidelity), [M11](#m11-access-to-the-first-signal).

**Conceptual connection.** The optimization asks for the least physical disturbance at a fixed observation quality. It makes sense even if the strong-readout endpoints differ.

**Sources.** [Model](../science/model.md) · [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md)

## Narrative and innovation

### M13 The three input amplitudes

**Central question.** Where do the two orders differ in a coupled basis?

**Understanding target.** Resolve the inputs into the singlet and triplet copies of $`J=j`$ and the branch of $`J=j+1`$ in the $`M=j`$ subspace.

**Depends on.** [M03](#m03-adding-the-probe-pair), [M05](#m05-representation-and-multiplicity), [M12](#m12-the-complete-comparison).

**Conceptual connection.** The label changes the relative singlet sign. The higher-spin branch has the same amplitude for both inputs.

**Sources.** [Joint frontier](../science/joint-frontier.md) · [Worked example](WORKED_EXAMPLE.md)

### M14 The maximum joint bias

**Central question.** How large a contrast can invariant joint readout have?

**Understanding target.** Use the off-diagonal effect in the two-copy sector to obtain the largest allowed bias $`\sqrt{j/(j+1)}`$.

**Depends on.** [M09](#m09-binary-contrast), [M13](#m13-the-three-input-amplitudes).

**Conceptual connection.** The common higher-spin component dilutes the decision even though the two original input vectors are orthogonal.

**Sources.** [Joint frontier](../science/joint-frontier.md) · [Worked example](WORKED_EXAMPLE.md)

### M15 The output flip paths

**Central question.** Which paths leave the gyroscope one magnetic step lower?

**Understanding target.** Trace the $`J=j`$ triplet and $`J=j+1`$ amplitudes that share the same pair of outgoing probe spins.

**Depends on.** [M08](#m08-tracing-out-signals), [M10](#m10-reference-infidelity), [M13](#m13-the-three-input-amplitudes).

**Conceptual connection.** These paths interfere before tracing the probes. Recording the total spin can alter backaction even when the observed sign statistics need only the multiplicity.

**Sources.** [Joint frontier](../science/joint-frontier.md) · [Worked example](WORKED_EXAMPLE.md)

### M16 Signed outcomes and completeness

**Central question.** How can the joint bound cover every assignment of outcomes to guesses?

**Understanding target.** Assign a sign to each Kraus outcome and express the bias as a sum of signed cross terms. Use trace preservation to fix the combined column norms.

**Depends on.** [M07](#m07-effects-and-instruments), [M13](#m13-the-three-input-amplitudes), [M15](#m15-the-output-flip-paths).

**Conceptual connection.** The norm bounds work for arbitrary numbers of outcomes. The probe swap supplies a symmetric pair of maps in the attaining construction.

**Sources.** [Joint frontier](../science/joint-frontier.md)

### M17 A constraint on readout amplitudes

**Central question.** How does Kraus completeness constrain contrast?

**Understanding target.** Use the column norms of the two-copy instrument to bound the off-diagonal effect by Cauchy–Schwarz.

**Depends on.** [M07](#m07-effects-and-instruments), [M14](#m14-the-maximum-joint-bias), [M16](#m16-signed-outcomes-and-completeness).

**Conceptual connection.** The triplet-output row carries both decision signal and potential leakage. Its column norms are the variables shared by the two sides of the proof.

**Sources.** [Joint frontier](../science/joint-frontier.md)

### M18 A disturbance lower bound

**Central question.** What flip amplitude must remain for a given allowed effect?

**Understanding target.** Use the triangle inequality on the amplitudes of the two flip paths and average over the input signs.

**Depends on.** [M10](#m10-reference-infidelity), [M15](#m15-the-output-flip-paths), [M17](#m17-a-constraint-on-readout-amplitudes).

**Conceptual connection.** The disturbance lower bound involves the same two norms as the effect bound. This produces a scalar frontier.

**Sources.** [Joint frontier](../science/joint-frontier.md)

### M19 An attaining instrument

**Central question.** How can a physical pointer attain both bounds together?

**Understanding target.** Check that two explicit Kraus matrices and identical scalar amplitudes on the higher-spin branch satisfy completeness and reach the overlap required by the disturbance proof.

**Depends on.** [M06](#m06-the-scalar-pointer), [M17](#m17-a-constraint-on-readout-amplitudes), [M18](#m18-a-disturbance-lower-bound).

**Conceptual connection.** These maps produce the decision and preserve the required interference. A spin-zero pointer realizes the corresponding isometry.

**Sources.** [Joint frontier](../science/joint-frontier.md) · [Implementation](../science/implementation.md)

### M20 The joint endpoint and weak limit

**Central question.** What is gained by turning the measurement strength down?

**Understanding target.** Read the maximum-bias endpoint and derive the leading weak-bias law $`D=\delta^4/(8j)+O(\delta^6/j)`$ from the scalar minimization.

**Depends on.** [M14](#m14-the-maximum-joint-bias), [M18](#m18-a-disturbance-lower-bound), [M19](#m19-an-attaining-instrument).

**Conceptual connection.** The leading disturbance is the square of a second-order residual amplitude. A few strong measurements mixed with idle trials would give a different scaling.

**Sources.** [Joint frontier](../science/joint-frontier.md) · [Worked example](WORKED_EXAMPLE.md)

### M21 The first streaming instrument

**Central question.** What is left after the first signal has gone?

**Understanding target.** Describe the gyroscope state and classical record after a one-probe instrument. Identify the two sector amplitudes and the induced flip probability.

**Depends on.** [M02](#m02-adding-one-spin), [M08](#m08-tracing-out-signals), [M11](#m11-access-to-the-first-signal).

**Conceptual connection.** At the intermediate time, the surviving quantum system can itself carry information. The lower bound has to track its state as well as the saved record.

**Sources.** [Streaming proof](../science/streaming.md) · [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md), VI.A.1

### M22 Restoration by the second spin

**Central question.** Can the second signal repair a flipped reference?

**Understanding target.** Relate the maximal restoration probability to the two Clebsch–Gordan coefficients of the reference and one spin.

**Depends on.** [M15](#m15-the-output-flip-paths), [M21](#m21-the-first-streaming-instrument).

**Conceptual connection.** Any converse must charge only the disturbance at the end of the round while allowing restoration carried out by the second instrument.

**Sources.** [Streaming proof](../science/streaming.md)

### M23 Bounding adaptive record information

**Central question.** How much can the complete record depend on the order?

**Understanding target.** Compare the real second-stage statistics with a hypothetical top-reference branch, then bound the part due to the first flip and the separate contrasts.

**Depends on.** [M09](#m09-binary-contrast), [M21](#m21-the-first-streaming-instrument), [M22](#m22-restoration-by-the-second-spin).

**Conceptual connection.** This argument permits outcome-dependent second measurements and arbitrary classical storage.

**Sources.** [Streaming proof](../science/streaming.md)

### M24 The spin-half boundary

**Central question.** Why does the smallest gyroscope need its own argument?

**Understanding target.** Identify why the generic restoration bound becomes degenerate at $`j=1/2`$ and explain how the conditional record weights restore a bound for classical streaming.

**Depends on.** [M22](#m22-restoration-by-the-second-spin), [M23](#m23-bounding-adaptive-record-information).

**Conceptual connection.** The extra argument distinguishes a possible perfect restoration on one branch from restoring all branches at small average cost.

**Sources.** [Streaming proof](../science/streaming.md) · [Worked example](WORKED_EXAMPLE.md)

### M25 A weak streaming receiver

**Central question.** How little disturbance can a concrete streaming strategy attain?

**Understanding target.** Use a weak measurement of the first reference-plus-probe total spin, make the guess from its classical record, and discard the second probe.

**Depends on.** [M21](#m21-the-first-streaming-instrument), [M23](#m23-bounding-adaptive-record-information), [M24](#m24-the-spin-half-boundary).

**Conceptual connection.** It achieves order $`\delta^2/j`$ and supplies the matching weak-bias upper bound. Its formula is one achievable curve.

**Sources.** [Streaming proof](../science/streaming.md) · [Worked example](WORKED_EXAMPLE.md)

### M26 A matched separation

**Central question.** What changes when the first signal remains coherent until the second arrives?

**Understanding target.** Compare the proved weak-bias orders at the same $`j`$ and $`\delta`$, and explain which quantum system has to remain available to implement the joint receiver.

**Depends on.** [M12](#m12-the-complete-comparison), [M20](#m20-the-joint-endpoint-and-weak-limit), [M25](#m25-a-weak-streaming-receiver).

**Conceptual connection.** The exponent distinguishes the return cost of the two access models even though both produce a single binary guess.

**Sources.** [Joint frontier](../science/joint-frontier.md) · [Streaming proof](../science/streaming.md) · [Implementation](../science/implementation.md)

### M27 Intermediate quantum storage

**Central question.** What changes if the intermediate memory can remain coherent?

**Understanding target.** Explain what a coherent spin-zero register can store after the first signal leaves. Compare the unchanged quadratic law for $`j\ge1`$ with the quartic spin-half example.

**Depends on.** [M06](#m06-the-scalar-pointer), [M24](#m24-the-spin-half-boundary), [M26](#m26-a-matched-separation).

**Conceptual connection.** The restoration probability bounds remain below one for larger spins. A spin-half gyroscope can be perfectly restored on a particular branch, allowing the retained pointer to change the weak-bias law.

**Sources.** [Model](../science/model.md) · [Streaming proof](../science/streaming.md)

### M28 Exchange controls and readout

**Central question.** How could an invariant apparatus realize the required operations?

**Understanding target.** Explain how exchange couplings resolve or mix the two-copy representation, and how the pointer converts those operations into a mandatory guess.

**Depends on.** [M05](#m05-representation-and-multiplicity), [M19](#m19-an-attaining-instrument), [M26](#m26-a-matched-separation).

**Conceptual connection.** The resource account specifies the spin systems, buffer, pointer response and the relevant symmetry of the controls.

**Sources.** [Implementation](../science/implementation.md) · [Worked example](WORKED_EXAMPLE.md)

### M29 Evidence and prior work

**Central question.** Which ingredients come from the reference and which claims need the project proofs?

**Understanding target.** Trace spin addition and invariant operations to the review, and trace the optimized frontier and streaming separation to their proof files.

**Depends on.** [M12](#m12-the-complete-comparison), [M26](#m26-a-matched-separation), [M28](#m28-exchange-controls-and-readout).

**Conceptual connection.** A numerical check can validate implementations and endpoint examples. Analytic bounds cover the allowed instrument classes over the stated range.

**Sources.** [Educational bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) · [Joint frontier](../science/joint-frontier.md) · [Streaming proof](../science/streaming.md)

### M30 The operational conclusion

**Central question.** What can a receiver designer infer from the complete result?

**Understanding target.** Say when buffering a signal lowers damage, what the disturbance measure charges, and how changing the intermediate system or conservation assumptions changes the comparison. Relate the zero-disturbance limit to the exact-return bound for generalized covariant instruments.

**Depends on.** [M26](#m26-a-matched-separation), [M27](#m27-intermediate-quantum-storage), [M28](#m28-exchange-controls-and-readout), [M29](#m29-evidence-and-prior-work).

**Conceptual connection.** Connect the physical resource, the interference mechanism, the all-instrument bounds and the domain of application in one account.

**Sources.** [Model](../science/model.md) · [Joint frontier](../science/joint-frontier.md) · [Streaming proof](../science/streaming.md) · [Implementation](../science/implementation.md) · [Exact return](../science/exact-return.md)
