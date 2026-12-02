"""Reproduce the two-sign residue and first-difference tables for three Salem quartics."""


CASES = ((3, 43), (4, 53), (5, 67))


def quartic(c, x):
    return x**4 - x**3 + (2 - c) * x**2 - x + 1


def lift_and_velocity(c, x, prime):
    derivative = 4 * x**3 - 3 * x**2 + 2 * (2 - c) * x - 1
    correction = -(quartic(c, x) // prime) * pow(derivative, -1, prime)
    lift = x + prime * (correction % prime)
    assert quartic(c, lift) % prime**2 == 0
    quotient = (pow(lift, prime - 1, prime**2) - 1) // prime
    velocity = quotient * pow(prime - 1, -1, prime) % prime
    return lift, velocity


def surviving_branches(prime, x, y, lx, ly, sign):
    a = x**2 - y**2
    b = (x*y)**2 - 1
    branches = []
    for r in range(1, prime - 1, 2):
        x_power, y_power = pow(x, r, prime), pow(y, r, prime)
        if (a * (x_power*y_power - 1) + sign*b * (x_power - y_power)) % prime:
            continue
        references = []
        for twist in (1, -1):
            indices = (0, 3, -3) if sign*twist == 1 else (0, 2, -2)
            for k in indices:
                if pow(x, r-k, prime) == pow(y, r-k, prime) == twist % prime:
                    references.append((k, twist))
        assert len(references) == 1, (prime, sign, r, references)
        delta = (a*x_power*y_power*(lx+ly) + sign*b*(x_power*lx-y_power*ly)) % prime
        assert delta != 0, (prime, sign, r)
        branches.append((r, *references[0], delta))
    return branches


def main():
    for c, prime in CASES:
        roots = [x for x in range(prime) if quartic(c, x) % prime == 0]
        assert len(roots) == 4
        x = roots[0]
        y = next(z for z in roots if z != x and z*x % prime != 1)
        lifted_x, lx = lift_and_velocity(c, x, prime)
        lifted_y, ly = lift_and_velocity(c, y, prime)
        print(f"c={c} p={prime} roots={roots} x,y={x,y} lifts={lifted_x,lifted_y} L={lx,ly}")
        for sign in (1, -1):
            branches = surviving_branches(prime, x, y, lx, ly, sign)
            print(f"  sign={sign:+d} (r,k,s,delta)={branches}")


if __name__ == "__main__":
    main()
