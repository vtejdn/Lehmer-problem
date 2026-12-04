"""Exact joint evaluations of the height-seven trace orbits in two sections."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import prod

import numpy as np
from flint import nmod_mat, nmod_poly
from sympy import divisors, factorint, n_order, totient


PRIME = 7
NODES = (-2, -1, 0, 1, 2, -3, 3)
ROWS = ((509253, 32760), (1018443, 65520))


def degree_layers(v, p):
    """Original root orbits under Frobenius and inversion, with multiplicities."""
    period = {2: v + 1, 3: v, 5: v, 7: v - 1}[p]
    repeat = 1
    while period % p == 0:
        period //= p
        repeat *= p
    layers = []
    for t in divisors(period):
        multiplicity = repeat - int(t == 1) + int(p in (3, 5) and t == 2)
        if not multiplicity:
            continue
        f = 1
        if t > 2:
            order = int(n_order(p, t))
            contains_inverse = order % 2 == 0 and pow(p, order // 2, t) == t - 1
            f = order if contains_inverse else 2 * order
        layers.append((t, f, int(totient(t)) // f, multiplicity))
    return layers


def possible_degree(layers, d):
    bits = 1
    mask = (1 << (d + 1)) - 1
    for _, f, count, multiplicity in layers:
        quantity = min(count * multiplicity, d // f)
        chunk = 1
        while quantity:
            take = min(chunk, quantity)
            bits = (bits | (bits << (f * take))) & mask
            quantity -= take
            chunk *= 2
    return bool((bits >> d) & 1)


def degree_patterns(layers, remaining):
    if remaining == 0:
        yield ()
        return
    if not layers:
        return
    (order, size, count, multiplicity), *tail = layers
    assert multiplicity == 1
    for j in range(min(remaining // size, count) + 1):
        for pattern in degree_patterns(tail, remaining - j * size):
            yield ((order, j),) + pattern if j else pattern


def cyclic_product(left, right):
    modulus = len(left)
    raw = nmod_poly(left.tolist(), PRIME) * nmod_poly(right.tolist(), PRIME)
    coefficients = np.fromiter((int(c) for c in raw), dtype=np.int64)
    result = np.zeros(modulus, dtype=np.int64)
    length = min(modulus, len(coefficients))
    result[:length] = coefficients[:length]
    overflow = len(coefficients) - modulus
    if overflow > 0:
        result[:overflow] += coefficients[modulus:]
    return result % PRIME


def orbit_norm(order, length, node):
    """Product of the first length Frobenius translates of node - X - X^-1."""
    indices = np.arange(order, dtype=np.int64)
    part = np.zeros(order, dtype=np.int64)
    part[0], part[1], part[-1] = node % PRIME, PRIME - 1, PRIME - 1
    result = np.zeros(order, dtype=np.int64)
    result[0] = 1
    accumulated, step = 0, 1
    while length:
        if length & 1:
            translated = part[indices * pow(PRIME, -accumulated, order) % order]
            result = cyclic_product(result, translated)
            accumulated += step
        length //= 2
        if length:
            translated = part[indices * pow(PRIME, -step, order) % order]
            part = cyclic_product(part, translated)
            step *= 2
    return result


def kernel(matrix):
    basis, dim = nmod_mat(matrix.tolist(), PRIME).nullspace()
    return np.array(basis.tolist(), dtype=np.int64)[:, :dim]


@cache
def orbit_values(order):
    """Return one evaluation vector per primitive reciprocal orbit of this order."""
    labels = np.full(order, -1, dtype=np.int64)
    reps = []
    for exponent in range(order):
        if labels[exponent] >= 0:
            continue
        orbit = len(reps)
        reps.append(exponent)
        power = exponent
        while labels[power] < 0:
            labels[power] = labels[-power % order] = orbit
            power = power * PRIME % order
    dimension = len(reps)
    indices = np.arange(order, dtype=np.int64)

    def multiplication(coefficients):
        assert np.array_equal(coefficients, coefficients[reps][labels])
        matrix = np.zeros((dimension, dimension), dtype=np.int64)
        for row, exponent in enumerate(reps):
            # One coefficient per orbit sum, evaluated at this representative.
            np.add.at(matrix[row], labels, coefficients[(exponent - indices) % order])
        return matrix % PRIME

    primitive = np.eye(dimension, dtype=np.int64)
    for prime_divisor in factorint(order):
        indicator = np.zeros(order, dtype=np.int64)
        indicator[::order // prime_divisor] = 1
        primitive = primitive @ kernel(multiplication(indicator) @ primitive % PRIME) % PRIME
    count = primitive.shape[1]
    length = int(totient(order)) // (2 * count)
    assert 2 * count * length == int(totient(order))
    blocks = {(): primitive}
    for node in NODES:
        matrix = multiplication(orbit_norm(order, length, node))
        refined = {}
        for prefix, basis in blocks.items():
            product = matrix @ basis
            for value in range(PRIME):
                subspace = kernel((product - value * basis) % PRIME)
                if subspace.shape[1]:
                    refined[prefix + (value,)] = basis @ subspace % PRIME
        assert sum(b.shape[1] for b in refined.values()) == count
        blocks = refined
    return tuple(key for key, basis in blocks.items() for _ in range(basis.shape[1]))


def multiply(left, right):
    return tuple(a * b % PRIME for a, b in zip(left, right))


@cache
def selections(order, size):
    values = orbit_values(order)
    counts = Counter()
    for selection in combinations(values, size):
        counts[tuple(prod(column) % PRIME for column in zip(*selection))] += 1
    return counts


def verify(n, d):
    v = n + 15
    layers = {p: degree_layers(v, p) for p in (2, 3, 5, 7)}
    assert all(possible_degree(row, d) for row in layers.values())
    patterns = list(degree_patterns(sorted(layers[7], key=lambda a: -a[1]), d))
    totals = Counter()
    for pattern in patterns:
        partial = {tuple([1] * len(NODES)): 1}
        for order, size in pattern:
            updated = Counter()
            for old, times in partial.items():
                for vector, count in selections(order, size).items():
                    updated[multiply(old, vector)] += times * count
            partial = updated
        totals.update(partial)
    print(f"n={n} degree={d} patterns={len(patterns)} selections={totals.total()}")
    print("layer patterns:", patterns)
    counts = []
    for h in divisors(n):
        if h % 24 != 23:
            continue
        old = (1, 1, 1, 1, -h % PRIME)
        sign = pow(-1, (h + 1) // 24, PRIME)
        passing = Counter({key[5:]: count for key, count in totals.items() if key[:5] == old})
        negative_node = sum(count for (neg, _), count in passing.items() if neg == sign)
        print(f"h={h} old={passing.total()} pairs={dict(passing)} minus={negative_node}")
        counts.append((h, passing.total(), negative_node))
    expected = {
        509253: (3, 5280, [(169751, 2, 0)]),
        1018443: (2, 156, [(47, 0, 0), (7223, 0, 0)]),
    }
    assert (len(patterns), totals.total(), counts) == expected[n]


if __name__ == "__main__":
    for displacement, degree in ROWS:
        verify(displacement, degree)
