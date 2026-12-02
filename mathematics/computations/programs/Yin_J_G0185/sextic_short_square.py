"""Check the two split-prime tables for the short-two sextic Salem classification."""
from itertools import combinations


def minimum(a, z):
    return z**6 + a*z**5 - z**4 - (2*a+1)*z**3 - z**2 + a*z + 1


def local_data(a, prime, residue):
    # Direct search at the next precision is small for both primes.
    lift, = [z for z in range(residue, prime**2, prime)
             if minimum(a, z) % prime**2 == 0]
    fermat = (pow(lift, prime - 1, prime**2) - 1) // prime
    velocity = fermat * pow(prime - 1, -1, prime) % prime
    return lift, velocity


def surviving_indices(roots, prime, sign):
    survivors = []
    for k in range(1, prime - 1, 2):
        pairs = [(pow(z, k + 2, prime) + sign, pow(z, k, prime) + sign*z*z)
                 for z in roots]
        if all((a*d - b*c) % prime == 0 for (a, b), (c, d) in combinations(pairs, 2)):
            survivors.append(k)
    return survivors


def main():
    for a, prime, exponent, sign in ((0, 193, 13, -1), (-1, 157, 5, 1)):
        roots = [z for z in range(prime) if minimum(a, z) % prime == 0]
        assert len(roots) == 6
        classes = {s: surviving_indices(roots, prime, s) for s in (-1, 1)}
        assert classes[sign] == [exponent, prime - 1 - exponent] and not classes[-sign]
        (x, lx), (y, ly) = [local_data(a, prime, z) for z in roots[:2]]
        first_differences = []
        for k in (exponent, -exponent):
            value = (x*x - y*y)*pow(x*y, k, prime)*(lx + ly)
            value += sign*((x*y)**2 - 1)*(pow(x, k, prime)*lx - pow(y, k, prime)*ly)
            first_differences.append(value % prime)
        assert all(first_differences)
        print(f"a={a} p={prime} roots={roots} classes={classes}")
        print(f"lifts={x,y} velocities={lx,ly} first_differences={first_differences}")


if __name__ == "__main__":
    main()
