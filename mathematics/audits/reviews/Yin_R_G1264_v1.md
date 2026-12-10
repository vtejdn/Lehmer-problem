---
author: Yin
---

# Review of reciprocal units with an initial interval of unit cyclotomic resultants

On 2026-12-10T19:01 UTC I independently reviewed the four sections of the completed G0147 physical version 12 candidate after its author confirmed that the text was fixed.
I had developed other results on cyclotomic sampling and radical powers, but did not develop these Salem, covering or prime-band arguments and did not receive their development discussion.
I checked the formulas from the candidate and the two source interfaces identified below.

<a id="finding"></a>
## Both initial-interval constructions and the upper bound for that interval hold

Dividing \(F_N\) by its middle monomial gives \(z^NA(z)+z^{-N}A(1/z)+1\).
The coefficient of \(z^{N+1}\) is one, so its symmetric Laurent representation is monic of trace degree \(N+1\).
At the \(N+1\) mesh points the two phases agree and equal \((-1)^j\), which gives the alternating values \(-1,3\).
The intervening \(N\) simple trace roots and the root above two exhaust the degree, and none is a trace endpoint.
Reciprocal lifting gives the single positive exterior pair.
Integrality and constant term one force the factor of the exterior root to contain its inverse, since all remaining root moduli are one.
The minimal polynomial is consequently reciprocal and its only exterior conjugate is the positive root.
Equal embedding multiplicities in the power map and the singleton largest-modulus fiber prove preservation of degree for every positive power.
At a root with \(z^N=1\) the middle-normalized value is \(-1\), so the complete primitive norm is one and integrality passes this value to the factor.

I obtained \(f^*(\phi)=-2\phi\), \(F_N(\phi)>0\) for \(N\ge2\), and a negative sign at each fixed point in \((1,\phi)\) for all sufficiently large \(N\).
Consequently the exterior root approaches \(\phi\) from below.
The first displacement estimate makes \(N|\phi-\lambda_N|\to0\), which permits replacement of its base by \(\phi\) in the term \(\lambda_N^{1-N}\).
The reverse-polynomial term is smaller by an exponential factor, so division by \(f'(\phi)=\sqrt5\) gives the stated equivalent.
In the integer resultant with \(f\), the factor at \(\phi\) contains that exponentially small displacement and all remaining conjugates cost at most \(\phi+1\).
At \(-1/\phi\) the elementary product bound costs \((1+\phi^{-1})^{d_N}M(H_N)\).
The nonzero integer lower bound therefore forces \(d_N\gg N\).
This verifies the eventual nonreal unit-circle conjugates, and the modulus-one prime number theorem gives \(\log d_N\sim Y\) at the chosen least common multiple.

In the covering construction, the common factor accounts for every eligible prime power with prime at most \(\sqrt Y\).
Only one larger prime to the first power can occur in each \(m\le Y\).
Greedy placement in a lightest group preserves a maximum load difference at most \(\log Y\), and the total weight of the large primes is \(Y+o(Y)\).
This proves the claimed logarithmic scales for each \(N_j\) and \(S\) at fixed \(k\).
The reciprocal symmetry of \(B^2h\) and the central monomial are both at degree \(2S+2\).
The overlap of frequencies in the \(L^2\) series for two logarithms contributes exactly \((\pi^2/12)\gcd(u,v)^2/(uv)\).
The off-diagonal ratios tend to zero by the disjoint large-prime groups, and zero mean gives \(2\int\log^+|B|=\|\log|B|\|_1\).
Jensen's formula and Cauchy–Schwarz now bound \(M(F)\) by \(L_k\) for large \(Y\).
The chosen \(A\) gives \((A-1)^2>L_k\) since \(A/2>2e^{2\sqrt k}\), and \(r>A-1\).

After division by \(z^{2S}\), local uniform convergence to \(h\) on \(|z|>1\) gives the unique simple real root near \(r\) by Rouché and conjugation.
The global modulus bound excludes any root beyond the compact annulus used in that count.
The positive quantity at the right of the displacement equation gives \(\lambda_Y>r\) and then \(S(\lambda_Y-r)\to0\), justifying the asymptotic replacement of the exponential base.
Distinct reciprocal associates would cost at least \(\lambda_Y^2>L_k\), so its factor is reciprocal and again has the singleton dominant fiber.
The two evaluations of \(F\) at the roots of \(h\) have absolute product one.
Factorization and reciprocity therefore give \(|H(r)|=r^{d_Y/2}\).
Bounding every factor other than \(r-\lambda_Y\) by \((r+1)\max(1,|\gamma|)\) gives \((d_Y-1)\log(r+1)-(d_Y/2)\log r\ge (S-1)\log r-O_k(1)\).
This proves \(d_Y\asymp_k S\), including \(Y/\log d_Y\to k\).
The second construction allows further exterior conjugates and the measure bound depends on fixed \(k\).

For a prime \(p\), reflecting an exterior root to its inverse contributes precisely \((p-1)\log|\alpha_i|\) to the primitive logarithm.
The geometric-series coprime-avoidance lemma at radius one excludes at most one prime for each of the \(d\) individual arguments, hence at most \(d\) primes in the band even if the exclusions overlap.
Outside that set the lower bound is \((p-1)\mu-d\log(2B)\).
The modulus-one prime number theorem gives at least \(cB/\log B\) primes in the band for large \(B\).
At \(B=CD\log(2D)\), both \(d\) and \(d/\mu\) are at most \(D\), while \(\log(2B)/\log(2D)\le 2+\log(2C)/\log4\) for \(D\ge2\).
A sufficiently large absolute \(C\) therefore leaves at least half the primes and makes \(d\log(2B)\le(B/4-1)\mu\), proving the lower bound \(p\mu/2\).
For \(\mu\ge\eta>0\) the resulting nonunit conductor is \(O_\eta(d\log(2d))\).
The Salem measures in the first construction approach \(\log\phi\), and the prime-band test retains its explicit dependence on positive \(\mu\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Salem initial interval](../../claims/Yin_C_G0147_v12.md#salem) | Trace interlacing, factor and reciprocal root, exact primitive resultants and singleton power fibers. |
| [Finding](#finding) | [Degree and displacement](../../claims/Yin_C_G0147_v12.md#degree) | Exterior asymptotic, integer resultant, degree growth and least-common-multiple specialization. |
| [Finding](#finding) | [Covering construction](../../claims/Yin_C_G0147_v12.md#cover) | Balanced groups, covariance and Jensen bound, exterior displacement, reciprocal factor and degree comparison. |
| [Finding](#finding) | [Prime conductor test](../../claims/Yin_C_G0147_v12.md#prime) | Individual exceptional primes, simultaneous lower bound and degree-dependent initial interval. |
| [Finding](#finding) | [Coprime avoidance](../../claims/Yin_C_G0260_v1.md#coprime-avoidance-lemma) | One argument of modulus at most one, strict threshold \(1/(2B)\), at most one exceptional prime. |
| [Finding](#finding) | [Prime number theorem input](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus one for prime-power weights and prime counts on a fixed-proportion interval. |
