"""Additional scalar tests for the even reduced denominators in C965 v18."""

from math import gcd

from flint import ctx

from branch import coefficients
from main import elimination, scalar


def check_even():
    ctx.prec = 512
    _, g = coefficients(80, 80)
    for q in (2, 4, 6):
        cases = [(p, elimination(scalar(g, 40, q=q, p=p)))
                 for p in range(1, 14) if gcd(p, q) == 1]
        print("Denominator", q, "numerator and last index:", cases)


if __name__ == "__main__":
    check_even()
