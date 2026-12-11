---
author: Yin
---

# Review of the uniformly bounded cyclotomic multiple from one delay

<a id="finding"></a>
## The exceptional root accounts for the entire winding deficit

At 2026-12-11T06:36 an agent for Yin independently reviewed the complete statement and proof of G0147 v142.
The reviewer received the fixed claim and review assignment, took no part in developing the proof, and received no development discussion, author explanations or earlier finding about this claim.
The argument establishes the coefficient length bound as a function of \(w\) and the uniform Mahler gap for both signs at all positive delays.

Reversal at degree \(d=\deg G\) removes the extra zero powers of \(G\) from \(G^*\).
The exterior Pisot root contributes the single interior pole of \(zG/G^*\), while \(zG\) contributes \(d\) interior zeros, including its zeros at the origin.
Irreducibility and nonreciprocity prevent cancellation.
Every zero of \(F=zG-G^*\) corresponds to a preimage of one with the same order.
The sum of the local signed degrees is \(d-1\), also at a critical value by displacement to a nearby regular value, and the sum of the orders is \(d+1\).
At \(1\) the order is odd by conjugation.
In the simple case \(C(1)>0\) and \(G(1)<0\) force the negative crossing.
An odd order of at least three can use at most the available deficit of two only at order three with positive crossing.
Thus every other root is simple with strictly positive angular derivative.

At such a root \(\zeta\), differentiating \(F=G^*(R-1)\) and \(F=(z-1)C\) gives \(-G(\zeta)/C'(\zeta)=(1-\zeta)/\omega_\zeta\).
In the triple case \(A=C/(z-1)^2\) is a product of cyclotomic factors positive at \(1\), so \(a=-G(1)/A(1)>0\).
With \(y=1-z\), reciprocal substitution sends \(y\) to \(-y/(1-y)\).
Comparison of the \(y^{-1}\) coefficients in \(S(1/z)=zS(z)\) gives \(-2a-b=b-a\), as needed for the stated polar part.
Its Taylor coefficients are \(a(j+1/2)\).
The contributions from the other poles are \(u_j-u_{j+1}\), with \(u_{-j}=u_j\).
Consequently the difference \(s_j-s_{j-1}\) for \(j\ge1\) and the endpoint \(2s_0\) give exactly the indicated moments, including the atom of mass \(a\).
Since \(C\) has positive degree and every actual pole supplies positive mass, \(2w\) is positive.
On the cyclic group of period the least common multiple of the root orders, discrete orthogonality recovers the masses at the corresponding characters, giving Fourier algebra norm \(2w\).

Sanders's Theorem 1.1 applies to this integer-valued function with the normalized finite-group transform.
Each coset is one residue class modulo a divisor of the period, and repeating a term realizes its integer multiplicity.
The constant coefficient of \((1-z)S+w\) is \(2w\), so its generating series has the same zeroth term as the coset sum.
Multiplication by \(B\) clears each denominator, even for repeated moduli, and each summand then has coefficient length at most \(2^{l-1}\).
The resulting polynomial identity and coprimality give \(C\mid(1-z)B\) over the integers, with multiplicities.
Normalizing the quotient by its leading sign and removing the monomial from \(G\) preserve its coefficient length bound.
For positive \(n\), the degree \(n+\deg f\) ensures that each parent is nonzero.
Reversal of the cyclotomic multiple contributes only a sign, and multiplication by this multiple preserves Mahler measure.
Dobrowolski and Smyth's Theorem 2 isolates zero for logarithmic measures at the resulting fixed support bound, yielding a multiplicative gap depending only on the bound for \(w\).
For \(h\ge2\) one has \(w=1\), and for \(h=1\) the norm bound controls \(|f(0)|\).
The external results were checked at statement and application depth.
Their original proofs were outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single-delay hypothesis and uniform gap](../../claims/Yin_C_G0147_v142.md#return) | Whole statement, bounded norm at delay one, reversal and fixed support at each positive delay and sign. |
| [Finding](#finding) | [Exceptional point](../../claims/Yin_C_G0147_v142.md#sign) | Reversal, coprimality, root counts with multiplicities, winding degree and signed crossings. |
| [Finding](#finding) | [Positive integral moments](../../claims/Yin_C_G0147_v142.md#moments) | Simple residues, double pole at one, Taylor coefficients, total mass, periodicity and exact Fourier norm. |
| [Finding](#finding) | [Cyclotomic multiple](../../claims/Yin_C_G0147_v142.md#multiple) | Signed cosets, generating function, length of the cleared numerator and integral divisibility. |
| [Finding](#finding) | [Integer-valued Fourier algebra theorem](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 and the finite abelian normalization, checked against the retained preprint. |
| [Finding](#finding) | [Bounded-support measure gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for nonzero integer polynomials with bounded support, checked against the retained source. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | Positive-degree monic integral polynomial with unit-circle roots, allowing repeated cyclotomic factors. |
| [Finding](#finding) | [Integral signed arms](../../claims/Yin_C_G0147_v139.md#weights) | Scope of the comparison with the earlier integral-weight model. |
