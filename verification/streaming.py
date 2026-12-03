import numpy as np

from joint import random_isometry, spin_operators


PROBE_STATES = np.eye(2)


def coupled_projectors(j):
    identity = np.eye(int(2 * j + 1) * 2)
    coupling = sum(np.kron(reference, 2 * probe)
                   for reference, probe in zip(spin_operators(j), spin_operators(0.5)))
    plus = (coupling + (j + 1) * identity) / (2 * j + 1)
    minus = identity - plus
    np.testing.assert_allclose(plus @ plus, plus, atol=1e-13)
    np.testing.assert_allclose(minus @ minus, minus, atol=1e-13)
    return np.array([plus, minus])


def classical_step(state, incoming, coefficients, projectors):
    probe = PROBE_STATES[incoming]
    physical_input = np.kron(state, np.outer(probe, probe))
    dimension = len(state)
    for outcome in coefficients:
        reduced = np.zeros_like(state, dtype=complex)
        for branch in outcome:
            mapping = branch[0] * projectors[0] + branch[1] * projectors[1]
            output = mapping @ physical_input @ mapping.conj().T
            reduced += np.trace(output.reshape(dimension, 2, dimension, 2), axis1=1, axis2=3)
        yield reduced


def classical_experiment(top, first, second, projectors):
    first_up, first_down = [list(classical_step(top, incoming, first, projectors))
                            for incoming in range(2)]
    histories_up = [state for y, first_state in enumerate(first_up)
                    for state in classical_step(first_state, 1, second[y], projectors)]
    histories_down = [state for y, first_state in enumerate(first_down)
                      for state in classical_step(first_state, 0, second[y], projectors)]
    probabilities = np.array([[np.trace(state).real for state in histories]
                              for histories in (histories_up, histories_down)])
    np.testing.assert_allclose(probabilities.sum(axis=1), 1, atol=1e-13)
    contrast = np.abs(probabilities[0] - probabilities[1]).sum() / 2
    first_weight = np.array([np.trace(state).real for state in first_up])
    first_flip = np.array([state[1, 1].real for state in first_down])
    second_flip = sum(state[1, 1].real for state in histories_up)
    disturbance = sum(np.trace(state[1:, 1:]).real
                      for state in histories_up + histories_down) / 2
    return contrast, disturbance, first_flip, second_flip, first_weight


def random_scalar_coefficients(rng):
    # Two public outcomes, each with two unobserved Kraus indices.
    amplitudes = rng.normal(size=(2, 2, 2)) + 1j * rng.normal(size=(2, 2, 2))
    return amplitudes / np.sqrt(np.sum(np.abs(amplitudes) ** 2, axis=(0, 1)))


def coherent_step(state, incoming, maps, projectors):
    physical = np.kron(state, PROBE_STATES[incoming][:, None])
    output = sum(projector @ physical @ mapping.T for mapping, projector in zip(maps, projectors))
    # Sum over this discarded spin when forming output probabilities. The
    # resulting branches retain the gyroscope and the scalar memory.
    return output[::2], output[1::2]


def coherent_experiment(top, first, second, projectors):
    first_up, first_down = [coherent_step(top, incoming, first, projectors) for incoming in range(2)]
    histories_up = [branch for state in first_up for branch in coherent_step(state, 1, second, projectors)]
    histories_down = [branch for state in first_down for branch in coherent_step(state, 0, second, projectors)]
    disturbance = sum(np.linalg.norm(state[1:]) ** 2 for state in histories_up + histories_down) / 2
    first_flip = sum(np.linalg.norm(state[1:]) ** 2 for state in first_down)
    second_flip = sum(np.linalg.norm(state[1:]) ** 2 for state in histories_up)
    memory_states = [sum(state.T @ state.conj() for state in histories)
                     for histories in (histories_up, histories_down)]
    np.testing.assert_allclose([np.trace(state) for state in memory_states], 1, atol=1e-13)
    difference = memory_states[0] - memory_states[1]
    contrast = np.abs(np.linalg.eigvalsh(difference)).sum() / 2
    return contrast, disturbance, first_flip, second_flip


def check_classical_examples(j, top, projectors):
    c2 = 1 / (2 * j + 1)
    d2 = 1 - c2
    idle = np.ones((1, 1, 2))
    for strength in [0.005, 0.01, 0.05, 0.1, 0.3, 0.7, 1]:
        weak = np.sqrt(np.array([[1 + strength, 1 - strength], [1 - strength, 1 + strength]]) / 2)
        contrast, cost, *_ = classical_experiment(top, weak[:, None, :], [idle, idle], projectors)
        expected_cost = c2 * d2 * strength ** 2 / (1 + np.sqrt(1 - strength ** 2))
        np.testing.assert_allclose(contrast, d2 * strength, atol=1e-13)
        np.testing.assert_allclose(cost, expected_cost, atol=1e-13)
        if strength == 0.005:
            np.testing.assert_allclose(cost, contrast ** 2 / (4 * j), rtol=1e-5)


def check_classical_converses(j, top, projectors, rng):
    c2 = 1 / (2 * j + 1)
    d2 = 1 - c2
    for _ in range(80):
        first = random_scalar_coefficients(rng)
        second = [random_scalar_coefficients(rng) for _ in range(len(first))]
        contrast, cost, flips, second_flip, first_weight = classical_experiment(top, first, second, projectors)
        first_flip = flips.sum()
        assert 2 * cost >= (1 - 4 * c2 * d2) * first_flip + second_flip - 1e-13
        assert contrast <= np.sqrt(d2 / c2) * (np.sqrt(first_flip) + np.sqrt(second_flip)) + first_flip + 1e-13
        if j == 0.5:
            assert 2 * cost >= np.minimum(first_weight, flips).sum() - 1e-13


def check_coherent_converses(j, top_vector, projectors, rng):
    c2 = 1 / (2 * j + 1)
    d2 = 1 - c2
    for _ in range(40):
        first = [random_isometry(rng, 3, 1) for _ in range(2)]
        second = [random_isometry(rng, 4, 3) for _ in range(2)]
        contrast, cost, first_flip, second_flip = coherent_experiment(top_vector, first, second, projectors)
        assert 2 * cost >= (1 - 4 * c2 * d2) * first_flip + second_flip - 1e-13
        rhs = np.sqrt(d2 / c2) * (np.sqrt(first_flip) + np.sqrt(second_flip)) + (first_flip + second_flip) / 2
        assert contrast <= rhs + 1e-13


def check_spin_half_memory():
    j = 0.5
    projectors = coupled_projectors(j)
    top_vector = np.eye(2)[:, :1]
    second = [np.eye(2), np.diag([1, -1])]
    for angle in [0.005, 0.01, 0.05, 0.1, 0.3, 0.7, np.pi / 2]:
        sine, cosine = np.sin(angle), np.cos(angle)
        first = [np.array([[1], [0]]), np.array([[cosine], [sine]])]
        contrast, cost, *_ = coherent_experiment(top_vector, first, second, projectors)
        expected_contrast = abs(sine) * np.sqrt(4 * sine ** 2 + (1 + cosine) ** 2) / 4
        expected_cost = (1 - cosine) ** 2 / 8
        np.testing.assert_allclose(contrast, expected_contrast, atol=1e-13)
        np.testing.assert_allclose(cost, expected_cost, rtol=1e-9, atol=1e-20)
        if angle == 0.005:
            np.testing.assert_allclose(cost / contrast ** 4, 0.5, rtol=1e-4)


def run():
    rng = np.random.default_rng(20261203)
    for j in [0.5, 1, 1.5, 3, 5]:
        dimension = int(2 * j + 1)
        top_vector = np.eye(dimension)[:, :1]
        top = top_vector @ top_vector.T
        projectors = coupled_projectors(j)
        check_classical_examples(j, top, projectors)
        check_classical_converses(j, top, projectors, rng)
        if j >= 1:
            check_coherent_converses(j, top_vector, projectors, rng)
    check_spin_half_memory()
    print("Streaming: 35 total-spin instrument checks, 400 classical and 160 coherent seeded instruments,")
    print("and 7 spin-half coherent-memory points.")
