---
author: Yin
---

# Review of primitive moments of the plastic Salem units

On 2026-12-10 at 20:58 UTC I independently checked the completed four-section G0147 version 37 candidate.
I did not participate in its development.
I consulted the fixed source interfaces and checked four finite instances with exact integer polynomial arithmetic in addition to verifying the proofs.

<a id="finding"></a>
## The large ordinary moments and the exact unit values coexist with bounded logarithmic means

For \(n\equiv7\bmod8\) the factors of even-delay type in the complete plastic table are absent, and \(5\mid n\) rules out the class \(21\bmod30\).
This leaves precisely one copy of \(\Phi_8\), with remaining degree \(n+3-4=n-1\).
The positive plastic construction identifies that remaining factor as the actual Salem minimum for all sufficiently large delays and gives the positive limiting logarithmic measure.
The unique largest-modulus conjugate and transitivity give degree retention for every positive power.
Away from order eight the mean log modulus of \(\Phi_8\) is nonnegative by its nonzero integral norm, so its mean log negative part is at most \(\log2\).
The six unit coefficients bound the numerator by six, giving the upper bound \(\log12\).
In the full power product the preimages of a primitive \(m\)-th root of unity, collected over its orbit, form complete primitive orbits of total size \(a\varphi(m)\).
Any primitive eighth root would map to order \(8/(8,a)\).
The stated exclusion therefore removes all problematic preimages, and the positive part of a sum is bounded by the sum of the positive parts.
The nontorsion resultant gives the reverse-sign comparison at all the claimed conductors.

On an odd prime grid the fourth powers run through the same primitive points.
The root distances to \(-1\) are bounded below by \(1/(2q)\) and each annulus of width \(1/q\) contains at most a constant number of points.
Summing the reciprocal distances gives an upper bound \(O(\log q)\) for the first moment and \(O_b(q^{b-1})\) for each fixed higher moment \(b>1\).
In the eighth-order identity take \(z^8=e(r/q)\) with \(r\) odd between one and \(q-1\).
Its fourth power is \(-e(r/(2q))\) by oddness of both \(r,q\).
The denominator has modulus at most \(\pi r/q\), and the minimum of \(|f|\) is strictly positive since the plastic cubic has no unit-circle root.
The reverse triangle inequality, followed by \(|\sin x|\ge\sin^2x\), gives the lower sum including its bounded additive error.
For \(q\nmid k\) the infinite odd harmonic cosine sum equals \(\tfrac12\log|\cot(\pi k/q)|\) by subtracting the even Fourier series.
Summation by parts gives the omitted tail \(O(1/(q|\sin(2\pi k/q)|))=O(1)\), even if \(k/q\) is close to a half-integer, since \(q\) is odd.
The squared-sine sum is consequently at least \(\tfrac14\log b_q-O(1)\).
The single sample with \(r=1\) also gives the maximum lower estimate by \(|\sin(\pi k/q)|\ge2b_q/q\).
For \(E\le T\), the at most \(2\lfloor E\rfloor+1\) positive integers \(k+e<T^2\) contain every exceptional band prime with \(b_q\le E\), each integer containing at most one of them.
Here \(k\asymp_L T^2/\log T\) eventually ensures both strict endpoint inequalities.
Substitution of the two separate values of \(E\) gives the asserted exceptional counts.
The maximum sample contributes its \(b\)-th power divided by \(q-1\) to the normalized moment, with no \(b\)-dependence in the exceptional set.
The prime number theorem gives \(\asymp T/\log T\) band primes, so both exceptional counts are indeed relatively negligible.

For odd \(a,m\) with \(am\mid n\), every \(w^a=z\) has order dividing \(am\), and \(P_n(w)=-w(1+w)/(1+w^4)\).
Monicity and even degree give the claimed sign in the power factorization.
The product of the \(w\) is \(z\), the product of \(1+w\) is \(1+z\), and \(w\mapsto w^4\) permutes the two relevant preimage sets bijectively.
Thus the remaining minus sign in (5) occurs once, and fourth powering on the primitive orbit proves the exact absolute norm one.
The numerator and denominator have circle supremum at most two after omitting the unit monomial, and the denominator has nonzero integral norm.
This gives the bound \(\log4\) for both equal logarithmic means.

In the prime cyclotomic quotient a signed monomial and a Galois automorphism preserve the minimum coefficient length.
Writing either relevant quotient in the form \((1+y^l)/(1+y)\) for the designated odd \(l\) gives the alternating vector with \(l\) nonzero entries.
Residue grouping uses \(y^q=1\), and its kernel among vectors of length \(q\) is exactly the line generated integrally by the all-ones vector.
Zero is a median because the positive and negative counts are \((l+1)/2\) and \((l-1)/2\) with \(l\le q-2\).
The minimum lengths in (6) follow, including the endpoint \(q=5\).
The complete grid sums the squares to \(ql\) by orthogonality, and the missing value at one is of modulus one.
These observations give (7) and all four residue classes by solving \(4u\equiv1\bmod q\) and choosing the odd sign representative.
As finite checks, I formed \(P_n\) by exact division, powered it by taking the resultant in \(w\) against \(w^a-y\), reduced modulo \(\Phi_q(y)\), and found a zero remainder after multiplication by \(1+y^4\) and addition of \(y(1+y)\).
For \((n,a,q)=(15,3,5),(175,5,7),(55,1,11),(255,3,17)\) the absolute norms were one and the optimized coefficient lengths for each value and inverse were respectively \((1,1),(5,3),(3,7),(13,13)\).
The general estimates for the conjugate moments follow from the simple poles of the displayed rational function and its reciprocal.
All these poles have angles of denominator two or eight, so the nearest \(q\)-grid distance lies between \(1/(8q)\) and \(1/(2q)\).
The one-sided sequence of neighboring grid points up to a fixed distance gives both the harmonic lower sum and the single-point lower bound for \(b>1\).
Upper bounds follow by summing over all such pole neighborhoods and the bounded complement.

In the first window, deleting the two-part of the full least common multiple costs \(O(\log Y)\) in its logarithm, and the prime number theorem gives \(\log d\sim2Y\).
Squaring the odd least common multiple provides divisibility by \(am\) even when \(a,m\) share factors.
In the second window \(D=q^{c+o(1)}\), and solving the odd divisibility condition together with \(n\equiv7\bmod8\) gives spacing \(8qD=o(q^2/\log q)\).
Thus \(d\sim9q^2/(8L^2\log q)\) and \(\log(2d)\sim2\log q\), so the critical endpoint is asymptotic to \(3q/2\).
All the specified powers divide \(n/q\), including composite odd ones, and \(5\mid n\) eventually.
The final positive normalized resultant comparison for almost all band primes applies to a parent of length six at exponent one, with parent degree \(d+4\) and \(2T/\log(d+4)\to\infty\).
This conclusion permits the separately constructed unit-resultant prime among the exceptional primes.
I found no gap in the four sections or the stated asymptotic qualifications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform logarithmic means](../../claims/Yin_C_G0147_v37.md#means) | Complete factor deletion, exceptional image order, power folding and the two signs. |
| [Finding](#finding) | [Prime-band moments](../../claims/Yin_C_G0147_v37.md#moments) | Harmonic sums, uniform tail remainder, exceptional counts and ordinary moments. |
| [Finding](#finding) | [Exact unit evaluations](../../claims/Yin_C_G0147_v37.md#units) | Exact signs and norms, minimum lengths, second moments and pole sums. |
| [Finding](#finding) | [Window constructions](../../claims/Yin_C_G0147_v37.md#windows) | Simultaneous divisibility and the critical scale of a prescribed prime. |
| [Finding](#finding) | [Complete plastic factor table](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) | Exactly the single eighth-order cofactor on the specified delays. |
| [Finding](#finding) | [Positive plastic construction](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Irreducibility of the residual factor and limiting Salem measure. |
| [Finding](#finding) | [Power fibers](../../claims/Yin_C_G0147_v15.md#powers) | Complete preimage orders and their total cardinality. |
| [Finding](#finding) | [Eighth-order identity](../../claims/Yin_C_G0147_v26.md#plastic) | Exact expression for the true minimum on the circle. |
| [Finding](#finding) | [Prime number theorem with modulus one](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Least common multiple asymptotics and number of band primes. |
| [Finding](#finding) | [Sparse prime sampling](../../claims/Yin_C_G0147_v29.md#primes) | Normalized resultants on the remaining band primes after full cyclotomic extraction. |
