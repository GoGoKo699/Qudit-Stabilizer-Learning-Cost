"""Deterministic finite checks; not a substitute for the analytic proofs."""
from itertools import product
from math import comb, gcd, log
import numpy as np

TOL = 2e-10
RNG = np.random.default_rng(81037)


def factor_powers(d):
    result = []
    p = 2
    while p * p <= d:
        if d % p == 0:
            q = 1
            while d % p == 0:
                d //= p
                q *= p
            result.append((p, q))
        p += 1
    if d > 1:
        result.append((d, d))
    return result


def width_formula(d):
    if d % 8 == 0:
        return 5
    if d % 4 == 0:
        return 4
    if any(p % 4 == 3 for p, _ in factor_powers(d)):
        return 3
    return 2


def anchored_vector(d):
    squares = {a * a % d: a for a in range(d)}
    level = {1 % d: (1,)}
    for _ in range(4):
        level = {(r + s) % d: path + (a,)
                 for r, path in level.items() for s, a in squares.items()}
        if 0 in level:
            return level[0]
    raise AssertionError(f"no four-square witness for d={d}")


def primitive_width(d):
    terms = set((a * a % d, gcd(a, d)) for a in range(d))
    level = {(0, d)}
    for k in range(1, 6):
        level = {((r + s) % d, gcd(g, h)) for r, g in level for s, h in terms}
        if (0, 1) in level:
            return k
    raise AssertionError(f"no primitive witness for d={d}")


def check_width():
    for d in range(2, 101):
        a = anchored_vector(d)
        assert a[0] == 1 and sum(x * x for x in a) % d == 0
        assert len(a) == width_formula(d) == primitive_width(d), d
    print("scalar width: anchored and primitive minima agree for d=2..100")


def weyl_moments(psi):
    """All <psi|X^v Z^w|psi>, with positive-exponent convention."""
    n = psi.ndim
    d = psi.shape[0]
    axes = tuple(range(n))
    assert psi.shape == (d,) * n
    result = np.empty((d,) * (2 * n), dtype=complex)
    for v in np.ndindex(psi.shape):
        f = np.roll(psi.conj(), tuple(-a for a in v), axis=axes) * psi
        result[v] = np.fft.ifftn(f) * d**n
    return result


def direct_sampler(psi, a):
    """Apply actual copywise shears, Fourier measurement and aggregation."""
    n = psi.ndim
    d = psi.shape[0]
    k = len(a)
    assert a[0] == 1 and sum(c * c for c in a) % d == 0
    st = psi
    for _ in range(k - 1):
        st = np.multiply.outer(st, psi)
    ys = np.indices(st.shape)
    qs = ys.copy()
    for i in range(1, k):
        for j in range(n):
            qs[i * n + j] = (ys[i * n + j] + a[i] * ys[j]) % d
    out = np.fft.ifftn(st[tuple(qs)], axes=tuple(range(n)), norm="ortho")
    ss = tuple(sum(a[i] * ys[i * n + j] for i in range(1, k)) % d
               for j in range(n))
    pr = np.zeros((d,) * (2 * n))
    labels = tuple(ys[j].ravel() for j in range(n)) + tuple(z.ravel() for z in ss)
    np.add.at(pr, labels, np.abs(out.ravel()) ** 2)
    assert abs(pr.sum() - 1) < TOL
    return pr


def check_moment_circuit():
    cases = [(d, 1) for d in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15)]
    cases += [(2, 2), (3, 2), (4, 2), (5, 2)]
    max_error = 0.
    for d, n in cases:
        a = anchored_vector(d)
        psi = RNG.normal(size=(d,) * n) + 1j * RNG.normal(size=(d,) * n)
        psi /= np.linalg.norm(psi)
        pr = direct_sampler(psi, a)
        actual = np.fft.ifftn(pr) * d**(2 * n)
        source = weyl_moments(psi)
        grid = np.indices(source.shape)
        expected = np.ones_like(actual)
        for c in a:
            expected *= source[tuple((c * grid) % d)]
        err = np.max(np.abs(actual - expected))
        max_error = max(max_error, err)
        assert err < TOL, (d, n, a, err)
    print(f"shear/moment identity: {len(cases)} random complex states, including "
          f"two-qudit entangled states; max error={max_error:.3e}")


def lower_state(p, q, basis, epsilon, theta=0.):
    """Strict-gap family on embedded F_p^n within a q=p^a register."""
    r, n = len(basis), len(basis[0])
    assert (p, q) in factor_powers(q)
    basis = np.asarray(basis, dtype=int)
    vset = {tuple((np.asarray(c) @ basis) % p) for c in product(range(p), repeat=r)}
    assert len(vset) == p**r
    alpha = 2 * epsilon
    psi = np.zeros((q,) * n, dtype=complex)
    for v in vset:
        if any(v):
            psi[tuple((q // p) * x for x in v)] = np.exp(1j * theta) * np.sqrt(
                alpha / (len(vset) - 1))
    psi[(0,) * n] = np.sqrt(1 - alpha)
    assert abs(np.linalg.norm(psi) - 1) < TOL
    return psi


def local_lower_mask(p, q, basis):
    n = len(basis[0])
    result = np.zeros((q,) * (2 * n), dtype=bool)
    for w in product(range(q), repeat=n):
        if all(sum(x * y for x, y in zip(b, w)) % p == 0 for b in basis):
            result[(0,) * n + w] = True
    return result


def assert_strict_mask(moments, mask, epsilon):
    assert np.max(np.abs(np.abs(moments[mask]) - 1)) < TOL
    off = np.abs(moments[~mask])
    assert np.max(off) < 1 - epsilon, (np.max(off), epsilon)
    assert np.array_equal(np.isclose(np.abs(moments), 1, atol=TOL, rtol=0), mask)
    return (1 - epsilon) - np.max(off)


def check_physical_lower_family():
    cases = [
        (2, 2, [[1, 0], [0, 1]]),
        (2, 4, [[1, 1]]),
        (2, 8, [[1, 1, 0], [0, 1, 1]]),
        (3, 3, [[1, 2]]),
        (3, 9, [[1, 2]]),
        (5, 5, [[1, 3]]),
        (5, 25, [[1, 3]]),
    ]
    margin = 1
    for p, q, basis in cases:
        for epsilon in (1 / 16, 1 / 128):
            psi = lower_state(p, q, basis, epsilon, theta=0.71)
            margin = min(margin, assert_strict_mask(
                weyl_moments(psi), local_lower_mask(p, q, basis), epsilon))
    print(f"physical lower family: {2 * len(cases)} prime-power instances; "
          f"minimum strict-gap margin={margin:.3e}")


def binary_factor_state(p, q, bit, epsilon):
    if bit == 0:
        psi = np.zeros(q, dtype=complex)
        psi[0] = 1
        return psi
    return lower_state(p, q, [[1]], epsilon)


def check_crt():
    count = 0
    maxerr = 0.
    for d in (6, 12, 30, 60):
        factors = factor_powers(d)
        eps = 1 / 16
        for bits in product((0, 1), repeat=len(factors)):
            states = [binary_factor_state(p, q, bit, eps)
                      for (p, q), bit in zip(factors, bits)]
            psi = np.ones(d, dtype=complex)
            expected = np.ones((d, d), dtype=complex)
            target_mask = np.ones((d, d), dtype=bool)
            v, w = np.indices((d, d))
            for (p, q), bit, local in zip(factors, bits, states):
                psi *= local[np.arange(d) % q]
                inv = pow(d // q, -1, q)
                expected *= weyl_moments(local)[v % q, (w * inv) % q]
                target_mask &= (v % q == 0)
                if bit:
                    target_mask &= (w % p == 0)
            moments = weyl_moments(psi)
            err = np.max(np.abs(moments - expected))
            maxerr = max(maxerr, err)
            assert err < TOL
            assert_strict_mask(moments, target_mask, eps)
            count += 1
    print(f"CRT binary family: {count} states, d=6,12,30,60; "
          f"max Weyl factorization error={maxerr:.3e}")


def add(x, y, d):
    return tuple((a + b) % d for a, b in zip(x, y))


def mul(c, x, d):
    return tuple(c * a % d for a in x)


def generated(xs, d, m):
    result = {(0,) * m}
    for x in xs:
        result = {add(y, mul(c, x, d), d) for y in result for c in range(d)}
    return frozenset(result)


def subgroups(H, d, m):
    zero = frozenset({(0,) * m})
    cyclic = {x: generated([x], d, m) for x in H}
    groups = {zero}
    stack = [zero]
    while stack:
        K = stack.pop()
        for x in H - K:
            Kplus = frozenset(add(a, b, d) for a in K for b in cyclic[x])
            if Kplus not in groups:
                groups.add(Kplus)
                stack.append(Kplus)
    return groups


def check_frattini_and_baseline():
    # An explicitly non-free composite example checks quotient generation.
    d = 12
    H = generated([(2, 0), (0, 3)], d, 2)
    groups = subgroups(H, d, 2)
    for K in groups:
        good = True
        for p, q in factor_powers(d):
            e = (d // q) * pow(d // q, -1, q)
            Hp = {mul(e, h, d) for h in H}
            Kp = {mul(e, k, d) for k in K}
            pHp = {mul(p, h, d) for h in Hp}
            assert len(Hp) // len(pHp) <= p**2
            good &= {add(x, y, d) for x in Kp for y in pHp} == Hp
        assert bool(good) == (K == H)

    # Physical sampler distributions: condition on every supported baseline.
    total_subgroups = 0
    total_baselines = 0
    margin = 1.
    for d, p in ((4, 2), (6, 2), (8, 2), (9, 3)):
        eps = 1 / 16
        if d == 6:
            left = binary_factor_state(2, 2, 1, eps)
            right = binary_factor_state(3, 3, 0, eps)
            psi = left[np.arange(d) % 2] * right[np.arange(d) % 3]
        else:
            psi = lower_state(p, d, [[1]], eps, theta=0.3)
        L = [tuple(x) for x in np.argwhere(
            np.isclose(np.abs(weyl_moments(psi)), 1, atol=TOL, rtol=0))]
        full = set(product(range(d), repeat=2))
        H = frozenset(y for y in full if all(
            sum(a*b for a, b in zip(x, y)) % d == 0 for x in L))
        proper = [K for K in subgroups(H, d, 2) if K != H]
        total_subgroups += len(proper)
        pr = direct_sampler(psi, anchored_vector(d))
        support = [tuple(y) for y in np.argwhere(pr > TOL)]
        for y0 in support:
            total_baselines += 1
            shifted = {y: pr[add(y, y0, d)] for y in H}
            assert abs(sum(shifted.values()) - 1) < TOL
            for K in proper:
                mass = sum(shifted[y] for y in K)
                margin = min(margin, 1 - eps / 2 - mass)
                assert mass <= 1 - eps / 2 + TOL
    print(f"Frattini check: {len(groups)} subgroups of non-free Z_12 module; "
          f"subgroup growth: {total_subgroups} proper-subgroup sets, "
          f"{total_baselines} supported baseline outcomes, min margin={margin:.3e}")


def entropy(eigenvalues):
    e = np.asarray(eigenvalues)
    assert np.min(e) >= -TOL
    e = e[e > 1e-14]
    return float(-np.sum(e * np.log(e)))


def kron_power(v, t):
    out = np.ones(1, dtype=complex)
    for _ in range(t):
        out = np.kron(out, v)
    return out


def check_holevo_sector():
    p, n = 2, 2
    eps = 1 / 16
    alpha = 2 * eps
    bases = [[[1, 0]], [[0, 1]], [[1, 1]]]
    max_chi = 0.
    for t in range(1, 5):
        states = np.array([kron_power(lower_state(p, p, b, eps).ravel(), t)
                           for b in bases])
        excitations = np.count_nonzero(np.array(
            list(product(range(p**n), repeat=t))), axis=1)
        chi = 0.
        dephased = np.zeros((p**(n*t), p**(n*t)), dtype=complex)
        for k in range(t + 1):
            pk = comb(t, k) * alpha**k * (1-alpha)**(t-k)
            mask = excitations == k
            sector = states[:, mask] / np.sqrt(pk)
            gram = sector @ sector.conj().T / len(bases)
            eig = np.linalg.eigvalsh(gram)
            assert np.max(np.abs(np.diag(gram) - 1/len(bases))) < TOL
            assert np.count_nonzero(eig > TOL) <= (p**n-1)**k
            chi += pk * entropy(eig)
            dephased[np.ix_(mask, mask)] = pk * sector.T @ sector.conj() / len(bases)
        assert chi <= t * alpha * n * log(p) + TOL
        # Exact roots-of-unity phase averaging is the same sector dephasing.
        phase_avg = np.zeros_like(dephased)
        for b, j in product(bases, range(t+1)):
            v = kron_power(lower_state(p, p, b, eps, theta=2*np.pi*j/(t+1)).ravel(), t)
            phase_avg += np.outer(v, v.conj()) / (len(bases) * (t+1))
        assert np.max(np.abs(phase_avg - dephased)) < TOL
        max_chi = max(max_chi, chi)
    print(f"Holevo sectors: 3 subspaces, t=1..4; max observed chi={max_chi:.6f} nats")


def check_product_helstrom():
    alpha = 1 / 8
    maxerr = 0.
    for t in range(1, 5):
        overlap = (1-alpha)**(t/2)
        a = np.array([1., 0.])
        b = np.array([overlap, np.sqrt(1-overlap**2)])
        A = np.outer(a, a) / 2
        B = np.outer(b, b) / 2
        eig, U = np.linalg.eigh(A-B)
        absdiff = (U * abs(eig)) @ U.T
        Y = (A+B+absdiff) / 2
        assert np.min(np.linalg.eigvalsh(Y-A)) > -TOL
        assert np.min(np.linalg.eigvalsh(Y-B)) > -TOL
        s = (1 + np.sqrt(1-overlap**2))/2
        assert abs(np.trace(Y) - s) < TOL
        P0 = (U * (eig > 0)) @ U.T
        local_success = np.trace(P0 @ A + (np.eye(2)-P0) @ B)
        for ell in (2, 3):
            dual = np.ones((1, 1))
            for _ in range(ell):
                dual = np.kron(dual, Y)
            for bits in product((0, 1), repeat=ell):
                weighted = np.ones((1, 1))
                for bit in bits:
                    weighted = np.kron(weighted, A if bit == 0 else B)
                assert np.min(np.linalg.eigvalsh(dual-weighted)) > -TOL
            err = abs(np.trace(dual) - local_success**ell)
            maxerr = max(err, maxerr)
            assert err < TOL
            assert 1-s >= (1-alpha)**t/4 - TOL
    print(f"Helstrom product: t=1..4, ell=2,3; max primal/dual gap={maxerr:.3e}")


def main():
    check_width()
    check_moment_circuit()
    check_physical_lower_family()
    check_crt()
    check_frattini_and_baseline()
    check_holevo_sector()
    check_product_helstrom()
    print("All finite diagnostic checks passed.")


if __name__ == "__main__":
    main()
