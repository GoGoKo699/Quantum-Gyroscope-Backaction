import numpy as np
from scipy.optimize import brentq


def spin_operators(j):
    m = j - np.arange(int(2 * j + 1))
    raising = np.diag(np.sqrt((j - m[1:]) * (j + m[1:] + 1)), 1)
    return (raising + raising.T) / 2, (raising - raising.T) / (2j), np.diag(m)


def embed_three(a, b, c):
    return np.kron(np.kron(a, b), c)


def laboratory_coordinates(j):
    dimension = int(2 * j + 1)
    identity = np.eye(dimension)
    half_identity = np.eye(2)
    casimir = np.zeros((4 * dimension, 4 * dimension), complex)
    for reference_spin, probe_spin in zip(spin_operators(j), spin_operators(0.5)):
        total = (embed_three(reference_spin, half_identity, half_identity)
                 + embed_three(identity, probe_spin, half_identity)
                 + embed_three(identity, half_identity, probe_spin))
        casimir += total @ total

    # The input and both invariant outcome maps stay in the M=j subspace.
    mslice = [1, 2, 4]
    restricted = casimir[np.ix_(mslice, mslice)].real
    a = np.sqrt(j / (j + 1))
    b = 1 / np.sqrt(j + 1)
    s = np.array([1, -1, 0]) / np.sqrt(2)
    t = a * np.array([1, 1, 0]) / np.sqrt(2) - b * np.array([0, 0, 1])
    h = b * np.array([1, 1, 0]) / np.sqrt(2) + a * np.array([0, 0, 1])
    coordinates = np.column_stack((s, t, h))
    np.testing.assert_allclose(coordinates.T @ restricted @ coordinates,
                               np.diag([j * (j + 1)] * 2 + [(j + 1) * (j + 2)]), atol=1e-11)
    return coordinates


def metrics(maps):
    outputs = np.array([operator[:, :2] for operator in maps])
    conditional = np.sum(np.abs(outputs) ** 2, axis=1)
    delta = np.sum(np.abs(conditional[:, 0] - conditional[:, 1])) / 2
    disturbance = np.sum(np.abs(outputs[:, 2, :]) ** 2) / 2
    return delta, disturbance


def frontier(j, x):
    a2 = j / (j + 1)
    b2 = 1 / (j + 1)
    angle = np.arcsin(x)

    if x == 0:
        return 0.0, 0.0

    def derivative(beta):
        return -np.sin(2 * (angle - beta)) + 4 * a2 * np.sin(beta / 2) ** 2 * np.sin(beta)

    # Before this bracket the derivative is negative in the interior. Within
    # it both terms in the loss are convex, so the root gives the minimum.
    lower = max(0, angle - np.pi / 4)
    beta = brentq(derivative, lower, angle, xtol=5e-15)
    loss = np.sin(angle - beta) ** 2 + 4 * a2 * np.sin(beta / 2) ** 4
    return b2 * loss / 2, beta


def random_isometry(rng, rows, columns):
    matrix = rng.normal(size=(rows, columns)) + 1j * rng.normal(size=(rows, columns))
    return np.linalg.qr(matrix)[0]


def run():
    rng = np.random.default_rng(20261203)
    for j in [0.5, 1, 1.5, 2, 4, 8, 16]:
        coordinates = laboratory_coordinates(j)
        a = np.sqrt(j / (j + 1))
        weak_delta = a * 0.005
        weak_cost = frontier(j, 0.005)[0]
        np.testing.assert_allclose(weak_cost, weak_delta ** 4 / (8 * j), rtol=1e-4)
        for x in [0.005, 0.02, 0.1, 0.25, 0.5, 0.75, 0.95, 1]:
            expected, beta = frontier(j, x)
            alpha = np.arcsin(x) - beta
            plus = np.array([[np.cos(alpha), np.sin(beta), 0],
                             [np.sin(alpha), np.cos(beta), 0],
                             [0, 0, 1]]) / np.sqrt(2)
            swap = np.diag([-1, 1, 1])
            minus = swap @ plus @ swap
            np.testing.assert_allclose(plus.T @ plus + minus.T @ minus, np.eye(3), atol=1e-12)
            delta, cost = metrics([coordinates @ operator @ coordinates.T for operator in (plus, minus)])
            np.testing.assert_allclose((delta, cost), (a * x, expected), rtol=1e-8, atol=1e-13)
            if x == 1:
                np.testing.assert_allclose(cost, j / (2 * (j + 1) * (2 * j + 1)))
        for _ in range(400):
            isometry = random_isometry(rng, 6, 2)
            scalars = random_isometry(rng, 3, 1)
            operators = np.zeros((3, 3, 3), complex)
            operators[:, :2, :2] = isometry.reshape((3, 2, 2))
            operators[:, 2, 2] = scalars[:, 0]
            delta, cost = metrics([coordinates @ operator @ coordinates.T for operator in operators])
            assert delta <= a + 1e-12
            assert cost >= frontier(j, min(delta / a, 1))[0] - 1e-11
    print("Joint: 7 spin representations, 56 attaining instruments, 2,800 seeded instruments.")


if __name__ == "__main__":
    run()
