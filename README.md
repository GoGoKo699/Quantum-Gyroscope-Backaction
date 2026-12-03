# Quantum Gyroscope Backaction

**How much does a directional reference change when it reads a pair of spins?** A spin-$`j`$ gyroscope identifies which of two antiparallel spin-half signals points along its axis. Reading both signals together can make the reference disturbance fourth order in the guessing bias. A receiver that discards the first signal and retains a classical record incurs second-order disturbance at the same bias.

Write $`\delta=2P_{\rm correct}-1`$ for the bias and $`D`$ for the final infidelity of the gyroscope, averaged over both input orders and every outcome. For weak readout,

| Access to the signals | Minimum gyroscope infidelity |
| --- | --- |
| Joint rotation-invariant operation | $`\displaystyle D_{\rm joint}=\frac{\delta^4}{8j}+O(\delta^6/j)`$ |
| First signal discarded before the second, every classical result retained | $`\displaystyle D_{\rm stream}=\Theta(\delta^2/j)`$ |

The joint frontier is exact at every attainable bias. At maximum bias $`\delta=\sqrt{j/(j+1)}`$, the minimum infidelity is $`j/[2(j+1)(2j+1)]`$. The two readouts use the same gyroscope and two input spins. The joint instrument needs coherent access to both spins and a two-state pointer that carries zero angular momentum.

## Read the science

| Question | Account |
| --- | --- |
| Which reference, signal and loss are prescribed? | [Model](science/model.md) |
| Why does joint access give a fourth-order law? | [Exact joint frontier](science/joint-frontier.md) |
| What can earlier measurement records or a scalar quantum memory recover? | [Streaming frontier](science/streaming.md) |
| Which rotation-invariant controls implement the receiver? | [Implementation](science/implementation.md) |
| What changes when angular momentum can leave the three spins? | [Exact return and scope](science/exact-return.md) |
| What does earlier work establish? | [Related work](references/RELATED_WORK.md) |

The [science index](science/README.md) gives a connected reading route. The [learning guide](learning/README.md) links Bartlett, Rudolph, and Spekkens's review of quantum reference frames to the proof and its [30 milestones](learning/MILESTONES.md). The [worked example](learning/WORKED_EXAMPLE.md) follows both instruments at one bias. The [LLM guide](llms.txt) locates the definitions, derivations and checks.

## Reproduce

From the repository root, run:

```sh
python -m pip install -r verification/requirements.txt
python verification/checks.py
```

The [verification notes](verification/README.md) describe the finite checks. The written proofs establish the general frontiers.

## Scope

The reference and supplied signals share an unknown axis. Each round consumes two spins and produces a mandatory binary guess. Ancillary systems in the tradeoff carry only spin zero, and each signal can be discarded only after its allowed interaction. The initial gyroscope is a pure spin coherent state. The result gives a single-round return cost. A sequence of rounds would require an account of the changed reference state and the angular information supplied by later pairs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
