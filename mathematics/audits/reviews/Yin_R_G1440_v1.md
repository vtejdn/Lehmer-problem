---
author: Yin
---

# Review of prime amplification for power-trace discrepancies

<a id="finding"></a>
## The prime bounds hold for every nontorsion algebraic unit

At 2026-12-11T11:18 UTC an agent for Yin independently reviewed the statement and complete argument of G0147 v181.
The reviewer received the candidate and its scope without participating in proof development or consulting development discussion, author explanations or previous findings on this candidate.
The general estimates (5) and (6) hold under the stated pole hypothesis, and the reduction to a smaller irreducible polynomial proves all four prime bounds, including cases of degree loss.

For \(p^a\parallel m\), differencing the two allowed valuations in the divisor sum leaves exactly \(v_p(k)=a+v_p(n)\).
Thus every surviving summand contains a multiple of \(m\), and Möbius inversion gives \(m\mid j e_j\), hence \(m\mid e_j\) at the coprime indices used in the proof.
On \(z^n\) the rotation operator multiplies by \(\prod_{p\mid m}(1-\zeta_p^n)\), so the discarded Euler terms contribute zero at every order.
The truncated function has a squarefree cyclotomic denominator of degree at most \(K(j)\) and is bounded at infinity.
After all rotations the difference retains a nontorsion pole, while its numerator has at least \(N+1\) zeros at the origin counted with multiplicity and degree at most \(L(D+K(j))\).
This yields the strict inequality for \(K(j)\), including the contradiction to having no coprime active index when \(N>LD\).
The Möbius sum at \(j\) then gives the pointwise exponent \((1-\eta)/2\).

For \((h,jm)=1\), divisor inversion on \(sh\) selects precisely the terms \(ja\,e_{ja}\) with \(a\mid h\).
All terms with \(a>1\) have larger coprime indices within the window, and \(\gcd(sh,j)=s\) recovers each sampled group.
The bound \(j>J_{B/m}\) leaves at least \(mj/2\) after the complex target is subtracted on the \(2^{\omega(j)}\) nonzero Möbius terms.
Applying Hölder on those terms gives (6).
For \(X=N/j\), the excluded primes have total logarithmic weight at most \(\log j+r\log X\).
The modulus-one prime estimate therefore supplies the required count when \(X\) exceeds a sufficiently large absolute multiple of \((r+1)\log(2N)\), and \(h=1\) supplies it on the remaining range.
I checked the cited prime-weight interface and its recorded modulus-one input, taking the prime number theorem as established.

The finite-order automorphism argument separates different exponent layers even after rotation by roots of unity.
Within the smallest layer, a collision under a nonidentity rotation would give equal \(m\)-th powers of distinct conjugates, contrary to full degree.
For a prime, invariance of the original root set under rotation would force all exponents of \(P\) to be divisible by \(p\), since its constant term is nonzero.
This proves pole survival for the reduced polynomial \(Q\) in \(P(z)=Q(z^s)\).
Its conjugates lift in complete sets of \(s\)-th roots, so a tested error for \(Q\) with target \(v_{sh}/s\) contributes \(s\) times that error for \(P\).

Writing \(e=d/s\) and \(W=\lfloor N/s\rfloor\) gives \(W\ge6e\), \(D_Q\le2e\) and \(j>\sqrt{W/6}\).
For (1) one can take \(N=6d\) at every degree.
For bounded targets scaled by \(p\), the needed threshold \(W\ge2(D_Q+K(J_{B/s}))\) follows from \(W\ge6e\) when \(s\ge4B\).
For \(s<4B\), it holds uniformly once \(d\) is sufficiently large in terms of \(B\), because \(s\) is bounded and \(e\ge K(J_B)\) then suffices.
The first and \(t\)-th error sums lift with factors \(s\) and \(s^t\), respectively.
In (6) the latter factor combines with the sample count to give \(sW\,(sj/2^{\omega(j)})^{t-1}\), apart from the prime power, logarithm and constants.
Here \(sW\ge N/2\) and \(sj/2^{\omega(j)}\gg_\eta N^{(1-\eta)/2}\), proving the claimed scale in (4).
For the prefix \(l=sj>\sqrt N/4\), division by \(sj\) bounds the relative deficit by \(2B/(s\sqrt j)\), which tends to zero uniformly since \(s\sqrt j\gg N^{1/4}\).
The same expression bounds the absolute deficit when the target is bounded by \(B\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prime discrepancies](../../claims/Yin_C_G0147_v181.md#prime) | The four uniform bounds, degree and window ranges, scaled and unscaled targets and dependence of constants. |
| [Finding](#finding) | [Rotation and divisibility](../../claims/Yin_C_G0147_v181.md#rotation) | Integral Euler exponents, coprime divisibility, removal of other indices by rotation, pole and rational-degree comparison and both bounds in (5). |
| [Finding](#finding) | [Disjoint samples](../../claims/Yin_C_G0147_v181.md#samples) | Detection threshold, sampled Möbius inversion and disjointness, target subtraction, Hölder estimate and admissible sample count. |
| [Finding](#finding) | [Pole survival and dilation](../../claims/Yin_C_G0147_v181.md#coverage) | Separation of exponent layers, full-degree and prime cases, irreducibility and transfer through dilation, uniform threshold and all normalizations. |
| [Finding](#finding) | [Integral Euler index](../../claims/Yin_C_G0147_v180.md#last) | Formal integral factorization and Möbius inversion for reciprocal polynomials and their constant-one rational products. |
| [Finding](#finding) | [Coprime divisor calculation](../../claims/Yin_C_G0147_v180.md#multiples) | Divisor splitting and recovery of sample indices under the additional coprimality condition with \(m\). |
| [Finding](#finding) | [Prime logarithmic weights](../../claims/Yin_C_G0147_v20.md#weight) | Absolute lower bound on \(\sum_{p\le X}\log p\) for sufficiently large \(X\). |
| [Finding](#finding) | [Modulus-one prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | The recorded prime number theorem at \(q=1\) giving the logarithmic prime-weight estimate. |
