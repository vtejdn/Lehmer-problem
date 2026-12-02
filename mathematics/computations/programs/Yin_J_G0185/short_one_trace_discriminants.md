---
author: Yin
---

# Three squarefree trace discriminants at short exponent one

<a id="census"></a>
## Exclusion of every candidate degree on three prime-height rows

For \((q,v)=(3,254),(3,432),(5,430)\), put \(p=q+1\) and \(P(X)=q(1-X^{v+1})-p(X-X^v)\).
All three \(v\) are even, so the endpoint remainder is \(R=P/(1-X)=qX^v-\sum_{j=1}^{v-1}X^j+q\).
In every row \(R(X^g)\) is irreducible over \(\mathbb Q\) for every positive integer \(g\).
The table gives the exact degree window before testing the discriminant and the complete factorization pattern of the absolute trace discriminant \(\Delta\).
Here \(P_j\) denotes a proven prime with \(j\) decimal digits, with each numerical factor specified by the formula below.

| \(q\) | \(v\) | \(\deg Q\) | largest permitted \(h\) | largest primitive degree \(2h\) | \(\Delta\) | largest square divisor |
| ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 3 | 254 | 127 | 29 | 58 | \(P_{454}\) | 1 |
| 3 | 432 | 216 | 50 | 100 | \(P_{824}\) | 1 |
| 5 | 430 | 215 | 23 | 46 | \(599P_{893}\) | 1 |

For each displayed maximum \(h\) the program checks \((pq)^h q^v<p^v\le(pq)^{h+1}q^v\) by integer multiplication.
The [square-divisor bound](../../../claims/Yin_C_G0901_v328.md#statement) requires the square root of the largest square divisor to be at least \(q^{2h}\) for any nontorsion unit factor with trace degree \(h\).
The computed value one excludes every candidate, and the [prime-height factorization criterion](../../../claims/Yin_C_G0901_v315.md#slopes) gives the assertion for all dilations.
The earlier short-exponent-one computation classifies primitive degrees through 44.
At \(q=3\) its polynomial search stopped at \(v=327\), whereas the row \(v=432\) permits every even degree from 46 through 100 above that cutoff before the present test. [Earlier degree range and search limits](short_one.md#finite)

<a id="discriminant"></a>
## Two integer evaluations and proven prime factors

Write \(L=2q+1,\ n=v/2\), and take \(A_0=1,\ A_1=t+1,\ A_j=tA_{j-1}-A_{j-2}\).
The script constructs \(Q=qA_n-pA_{n-1}\) and computes \(|\operatorname{disc}Q|\) with integer polynomial arithmetic.
It independently computes the linear resultant using scalar integers.
Set \(a=v(p^2+q^2)-L,\ b=vpq,\ V_0=1,\ V_1=a+b,\ V_j=aV_{j-1}-b^2V_{j-2}\).
Since \(V_j=b^jA_j(a/b)\), the [trace derivative identity](../../../claims/Yin_C_G0901_v328.md#derivative) gives
\[
   \Delta=\frac{|qV_n-pbV_{n-1}|}{q|Q(2)Q(-2)|}.
\]
The verifier requires exact division and equality with the polynomial discriminant.
In the first two rows it proves \(\Delta\) prime.
In the last row it divides by 599 exactly and proves that 599 and the resulting cofactor are distinct primes.
The verifier calls the FLINT primality proof through `fmpz.is_prime()` for each factor. [FLINT primality specification](https://flintlib.org/doc/fmpz/fmpz_is_prime.html)

The full integers are printed by the program.
These SHA-256 digests identify their ordinary decimal expansions without a newline.

| \(q,v\) | SHA-256 of \(\Delta\) |
| --- | --- |
| \(3,254\) | `84ac9064a915bbef976c31dc24664e6422af59f048bcc86349b2593e4b65c5c1` |
| \(3,432\) | `0649077e8b2a48ced873606fa1b6f7b261d581dc38ef92c354d587eca3bd26ed` |
| \(5,430\) | `4cdd83f371ba7c466de20c7ef3c7975f1e0194de7dc3d841208b693fce10e681` |

<a id="endpoints"></a>
## A simple odd prime divisor at exactly one endpoint

Each listed odd prime \(r\) divides \(Q(2)\) to valuation one, is coprime to \(Q(-2)\), and does not divide \(2q\Delta\).
The signed evaluations and least nonnegative residues are as follows.

| \(q,v\) | \(Q(2)\) | \(Q(-2)\) | \(\lvert Q(-2)\rvert\) | \(r\) | \(Q(2)/r\) | \(\Delta\bmod r\) | \(2q\Delta\bmod r\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| \(3,254\) | \(-247\) | \(-7\) | 7 | 13 | \(-19\) | 6 | 10 |
| \(3,432\) | \(-425\) | \(7\) | 7 | 17 | \(-25\) | 3 | 1 |
| \(5,430\) | \(-419\) | \(-11\) | 11 | 419 | \(-1\) | 240 | 305 |

A separate finite-field check gives irreducible reductions of the original remainder \(R\) modulo the respective primes \(727,2243,3181\).
The reductions retain degrees \(254,432,430\), respectively.
This confirms irreducibility over \(\mathbb Q\) at \(g=1\) directly on the original polynomials.

<a id="reproduction"></a>
## Reproducing the integer and finite-field checks

Run the [native verifier](short_one_trace_discriminants.py) from the repository root with Python and python-flint.
The recorded checks used python-flint 0.9.0 with FLINT 3.6.0.

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/short_one_trace_discriminants.py
~~~

For the smaller prime discriminant alone, append `--row 3 254`.
The same option accepts either other displayed pair.
