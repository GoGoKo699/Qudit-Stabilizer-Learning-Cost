"""Finite diagnostics for the companion fresh five-copy primitive sampler.

The four-copy converse and exact witness checks belong to the
Stabilizer-Generator-Copy-Threshold companion repository. This file verifies
coefficient lifts and the learner-side product-moment/annihilator connection.
"""
import numpy as np
from check_science import weyl_moments, TOL


def coefficient_tuple(e):
    assert e >= 3
    a = [1, 1, 1, 3, -6]
    for t in range(3, e):
        if sum(x * x for x in a) % (1 << (t + 2)):
            a[1] += 1 << t
            a[4] -= 1 << t
        assert sum(x * x for x in a) % (1 << (t + 2)) == 0
    assert a[0] == 1 and sum(a) == 0
    assert sum(x * x for x in a) % (1 << (e + 1)) == 0
    return tuple(a)


def cases(d):
    omega = np.exp(2j * np.pi / d)
    # Nonzero eigenphases: a computational basis vector and a Fourier vector.
    psi = np.eye(d, dtype=complex)[3]
    pred = lambda x: x[0] == 0
    yield psi, pred, "computational"
    psi = omega ** (3 * np.arange(d)) / np.sqrt(d)
    pred = lambda x: x[1] == 0
    yield psi, pred, "Fourier"
    # The Bell-pair common eigenspace has primitive generators (X X), (Z Z^-1).
    if d == 8:
        psi = np.diag(omega ** (3 * np.arange(d)) / np.sqrt(d))
        pred = lambda x: x[0] == x[1] and (x[2] + x[3]) % d == 0
        yield psi, pred, "entangled Bell"


def check_direct_sampler():
    for d in (8, 16):
        a = coefficient_tuple(d.bit_length() - 1)
        for psi, member, name in cases(d):
            n = psi.ndim
            assert abs(np.linalg.norm(psi) - 1) < TOL
            source = weyl_moments(psi)
            grid = np.indices(source.shape)
            expected = np.zeros(source.shape, dtype=float)
            for x in np.ndindex(source.shape):
                expected[x] = float(member(x))
            result = np.ones_like(source)
            for c in a:
                result *= source[tuple((c * grid) % d)]
            assert np.allclose(result, expected, atol=TOL, rtol=0), name
            # Character labels Y=(r,s) map to stabilizer labels (s,-r).
            probs = np.fft.fftn(result) / (d ** (2 * n))
            uniform = np.zeros_like(expected)
            primitive = 0.
            for y in np.ndindex(probs.shape):
                z = y[n:] + tuple((-r) % d for r in y[:n])
                if member(z):
                    uniform[y] = d ** (-n)
                    if any(c % 2 for c in z):
                        primitive += probs[y].real
            assert np.allclose(probs, uniform, atol=TOL, rtol=0), name
            assert abs(primitive - (1 - 2 ** (-n))) < TOL, name
            print(f"d={d}, n={n}, {name}: indicator/uniformity and primitive probability {primitive:.6f}")


if __name__ == "__main__":
    for e in range(3, 65):
        coefficient_tuple(e)
    print("fresh sampler coefficient lifts: e=3..64 (exact integers)")
    check_direct_sampler()
