---
author: Yin
---

# Eight finite-field degree certificates on the Salem witness tower

<a id="rows"></a>
## Disjoint possible degrees at two and an odd prime

Let \(w=2^a,\ v=1+3w,\ n=(v+1)/2\).
The reciprocal trace of \(2(1+X^{v+1})-3(X+X^v)\) is \(Q(t)=2C_n(t)-3C_{n-1}(t)\), where \(C_0=2,\ C_1=t,\ C_{j+1}=tC_j-C_{j-1}\).
The [dyadic factor degrees](../../../claims/Yin_C_G0901_v351.md#disks) give the candidate trace degrees for a nontorsion algebraic-unit factor as the subset sums of \(2,w,2w-2\), divided by two and restricted to values at least two.
The [degree-two exclusion and finite cutoff](../../../claims/Yin_C_G0901_v352.md#center) justify the lower bound and explain why these eight rows suffice.
In each row the reduction of \(Q\) is squarefree of full degree, and no subset sum of its irreducible degrees belongs to the dyadic candidate set.

| \(a\) | Reduction prime | \(\deg Q\) | Complete list of irreducible degrees over the prime field |
| ---: | ---: | ---: | --- |
| 3 | 11 | 13 | 13 |
| 4 | 29 | 25 | 25 |
| 5 | 83 | 49 | 49 |
| 6 | 11 | 97 | 4, 43, 50 |
| 7 | 41 | 193 | 4, 31, 158 |
| 8 | 59 | 385 | 3, 382 |
| 9 | 11 | 769 | 3, 47, 184, 535 |
| 10 | 13 | 1537 | 15, 45, 71, 87, 228, 247, 844 |

<a id="verify"></a>
## Certification by iterated Frobenius

The [verifier](salem_witness_tower.py) constructs \(Q\) anew from the recurrence in each indicated prime field.
It checks the prime, total degree and \(\gcd(Q,Q')=1\).
For each divisor \(j\) of each listed degree it computes
\[
          \deg\gcd(Q,t^{\ell^j}-t)
                =\sum_{d\text{ in the list},\,d\mid j}d .
\]
The Frobenius powers are computed successively by exponentiation to \(\ell\) modulo \(Q\).
Since \(t^{\ell^j}-t\) contains each irreducible polynomial of degree dividing \(j\) once, induction on the divisors identifies the exact number of factors at every tested degree.
The listed degrees sum to \(\deg Q\), proving that they account for every irreducible factor.
Finally the program forms both finite sets of subset sums by successively adjoining each possible degree once and checks their empty intersection.

The recorded run used 64-bit CPython 3.14.3, python-flint 0.9.0 and FLINT 3.6.0.
It verified all eight rows and printed no surviving degree.
Run the same computation from the repository root with the following command.

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0185/salem_witness_tower.py
~~~
