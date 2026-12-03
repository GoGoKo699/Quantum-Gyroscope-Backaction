# Reproduce the finite checks

From the repository root, run with Python 3.10 or later.

```sh
python -m pip install -r verification/requirements.txt
python verification/checks.py
```

The joint check constructs the total-spin Casimir in the physical product basis and computes input outcome probabilities and final gyroscope infidelity. It checks seven spin representations, 56 attaining instruments, and 2,800 seeded instruments drawn from complex isometries. It also checks the full-information endpoint and the small-contrast coefficient. [Joint frontier](../science/joint-frontier.md)

The streaming check constructs the two total-spin projectors for each incoming signal and discards that signal in the simulation. It tests 35 total-spin instruments at different strengths, 400 seeded classical-record instruments with hidden Kraus indices, and 160 seeded instruments retaining spin-zero quantum memory. Seven additional points check the explicit spin-half memory protocol, including its readout contrast and reference infidelity. [Streaming bounds](../science/streaming.md)

The finite checks test both cost and contrast in physical coordinates. The analytic proofs establish the bounds for all allowed instruments.
