---
author: Yin
---

# Frobenius orbits and endpoint products at the long primes 911 and 9901

<a id="orbits"></a>
## Factor degrees and values at one

For \((q,r)=(3,911),(5,9901)\), put \(L=2q+1\) and \(C(Z)=Z^{(r-1)/2}(Z+1)-2/L\) over \(\mathbb F_r\).
The [verifier](prime_long_endpoints.py) constructs \(C\) from \(q,r\), checks primality and squarefreeness, and factors it in the prime field.
It checks each orbit polynomial for monicity, multiplicity one and irreducibility, multiplies all factors back to \(C\), and compares the following endpoint data.
Each pair is \((\deg G,G(1)\bmod r)\) for one monic irreducible factor \(G\).

| \(q,r\) | Complete orbit data |
| --- | --- |
| \(3,911\) | \((1,262),(3,221),(4,498),(6,764),(8,753),(22,655),(30,614),(87,540),(295,379)\) |
| \(5,9901\) | \((1,1802),(1,8103),(3,6035),(8,4119),(8,5791),(11,4548),(217,4274),(447,1762),(513,8667),(981,2548),(2761,5027)\) |

At \(9901\), multiplying the values at one for the two linear factors gives \(7532\bmod9901\), and the corresponding product for the two degree-eight factors is \(1620\bmod9901\).
The degree-\(2761\) entry verifies the remaining factor beyond the degree cutoff in the [original certificate](../../../claims/Yin_C_G0901_v370.md#certificate).

<a id="products"></a>
## Testing every degree-compatible product

The program computes the orders of \(2\bmod L^2\) and \(-L\bmod r\) by successive multiplication and takes their least common multiple.
For each factor it enumerates both choices, retaining one state per subset even when degrees agree.
A state records the degree \(h\) and the product of the selected \(G(1)/4^{\deg G}\) in \(\mathbb F_r\); the required [endpoint identity](../../../claims/Yin_C_G0901_v370.md#cayley) gives value one.

At \(911\), exactly 23 nonempty subsets have degree divisible by \(21\), counting all degrees through \(456\).
Their normalized products, in increasing order, are
\[
 29,39,58,84,128,149,208,212,240,248,375,414,507,615,660,664,665,716,718,761,807,838,863 .
\]
At \(9901\), the proven bound \(h<r/4\) and divisibility by \(1650\) leave one possible positive degree.
Its unique orbit selection has degrees \(1,1,3,217,447,981\) and normalized product \(7070\bmod9901\).
Thus zero subsets satisfy the required endpoint in either case.

Run both certificates from the repository root with a Python interpreter containing python-flint.

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0185/prime_long_endpoints.py
~~~

The recorded 64-bit Windows run used CPython 3.14.3, python-flint 0.9.0 and FLINT 3.6.0.
The verifier reported 6.54 seconds for the two rows together, including the irreducibility checks and subset enumeration.
