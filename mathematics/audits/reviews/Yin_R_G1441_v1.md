---
author: Yin
---

# Review of the original-orbit discriminant bound

<a id="finding"></a>
## Every fixed positive exponent gives a uniform bound

At 2026-12-11T11:35 UTC an agent for Yin independently reviewed the statement and complete proof of G0219 v3.
The reviewer received the frozen candidate and the scope of the review, took no part in developing the proof and received no development discussion, author explanation or prior finding on this candidate.
The claimed lower bound holds for all nonzero nontorsion algebraic integers, with the discriminant taken in the power basis of the original algebraic integer.

After the reduction to units, the prime-fibre identity gives \(\Delta=|\operatorname{disc}Q_p|^{h_p}p^{d\gamma_p}/|I_p|\).
The complementary product \(I_p\) is a nonzero integer, so its denominator gives the direction of both discriminant inequalities in (3).
The identity \(h_p\mu_p=p\mu\) follows by summing \(\log^+|z|\) with the common multiplicity over the powered roots.
In particular the heights of the distinct exponent blocks are distinct positive multiples of \(\mu/d\), which excludes common roots.
Reduction of the monic polynomial on the entire powered multiset gives \(Q_p^{h_p}\equiv P\bmod p\).
Taking the norm of \(Q_p(\alpha)^{h_p}\in p\mathbb Z[\alpha]\) thus gives \(h_p\log|\operatorname{Res}(P,Q_p)|\ge d\log p\).

The number of rows in the confluent determinant is \(kd+\sum_p d/h_p\).
Confluence after division by each internal Vandermonde gives the divided derivatives with coefficient \(\binom{i}{j}\).
The squared determinant has original discriminant exponent \(k^2\), powered discriminant exponent one, and resultant exponents \(2k\) and \(2\) for original–powered and powered–powered pairs, respectively.
The exponent of \(N\) in the squared row bound is \(d\sum_{j=0}^{k-1}(2j+1)+\sum_p d/h_p=d(k^2+t)\).
The logarithmic measure contribution is \(2(N-1)(k\mu+\sum_p\mu_p)=2(N-1)(k+g)\mu\).
Each powered block contributes at least \(\Delta^{1/h_p}p^{d(2k-\gamma_p)/h_p}\) through its discriminant and its resultant with \(P\).
Dividing the logarithmic comparison by \(d\) gives the coefficient \(2(k+t-1/d)(k+g)\) and the term \(-(k^2+t)\log((k+t)D)\) in (2).
The cited Matveev unit records the finite arithmetic formula with every selected power of full degree.
The candidate supplies the unequal-degree arithmetic factors and row counts used here.

For \(p^c\le h\le p-1\), the logarithm used in (4) has second derivative \((1+\epsilon)/h^2>0\).
At the left endpoint its leading coefficient of \(\log p\) is \(1-(1+\epsilon)c=-\epsilon/2\), and at the right it is bounded above by \(((1+\epsilon)-\epsilon\log p)/(p-1)\).
Both endpoint tests are uniform for sufficiently large \(p\) at the fixed \(\epsilon\).
Combining the measure identity with the discriminant bound in (3) then bounds \(\mu_pD_p^\epsilon/(\mu D^\epsilon)\) by \(p^{1+\epsilon\gamma_p}/h_p^{1+\epsilon}\le1\).
At \(h_p=p\) the complementary product is one and both parameters are preserved exactly.

In the remaining case the prime number theorem gives \(\gg X/\log X\) primes in the dyadic interval, each contributing at least \((2X)^{-c}\) to \(t\).
Since \(c<1\), one can reach the fixed target \(T\), with overshoot at most one.
The lower bound on the right of (2) follows by inserting \(\log p\ge b\log D\) and \(\gamma_p\le1\), which leaves coefficient \((b(2k-1)-1)t-k^2\ge2\) on \(\log D\).
The remaining logarithmic term is bounded uniformly because \(k,T\) depend only on \(\epsilon\).
The left coefficient is positive for units in this case and is \(O_\epsilon(D^b)\) since \(g\le2D^bt\).
As \(\epsilon>b\), these bounds exclude \(\mu D^\epsilon<1\) for all sufficiently large \(D\).
I used the recorded prime number theorem at modulus one at statement scope.

The prior bounded-\(D\) result applies to every powered unit as well as to the original one, since taking a positive integral power preserves nontorsion.
I checked its interface and the earlier independent review of that input.
For \(D\le D_0\), monotonicity in \(B\) gives the common positive lower bound \(u\), uniformly in the degree.
At a partial drop from a counterexample, \(\mu_p<2a_\epsilon D^{b-\epsilon}<u\), so \(D_p>D_0\) and \(B_p=D_p\).
Thus the product inequality at the partial drop gives a counterexample of strictly smaller degree, as does the equality at a full drop.
The choice \(a_\epsilon<\log 2\) covers every nonunit by \(M(P)\ge|P(0)|\ge2\).
On any sequence with \(\mu\to0\), a bounded subsequence of \(D\) would contradict (1).
Applying (1) with \(\epsilon=s/2\) therefore gives divergence of \(\mu D^s\) along the whole sequence for each fixed \(s>0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Original-orbit gap](../../claims/Yin_C_G0219_v3.md#gap) | Power-basis convention, all nonzero nontorsion algebraic integers, fixed positive exponent, uniform constant and full-sequence divergence. |
| [Finding](#finding) | [Finite determinant](../../claims/Yin_C_G0219_v3.md#determinant) | Unit hypothesis, fibre arithmetic, disjoint root sets, Frobenius norm, confluent determinant and both estimates for arbitrary selected primes. |
| [Finding](#finding) | [Large fibres](../../claims/Yin_C_G0219_v3.md#descent) | Convex endpoint comparison, powered parameter and measure, full drops and strict degree reduction. |
| [Finding](#finding) | [Small fibres](../../claims/Yin_C_G0219_v3.md#choice) | Dyadic prime counts, attainable weight and overshoot, choices of constants, determinant gain and uniform threshold. |
| [Finding](#finding) | [Least-degree argument](../../claims/Yin_C_G0219_v3.md#induction) | Base case, transfer from the powered measure to the powered discriminant range, and all branches of the descent. |
| [Finding](#finding) | [Exact prime-fibre charge](../../claims/Yin_C_G0219_v2.md#partial) | Unit identity for all primes, exponent of the complementary integer and equality for full fibres. |
| [Finding](#finding) | [Bounded parameter](../../claims/Yin_C_G0219_v2.md#gap) | Explicit positive bound uniform in the degree for \(D\le D_0\). |
| [Finding](#finding) | [Earlier review of the unit bounds](Yin_R_G1438_v1.md#finding) | Existing independent verification of the prime-fibre formula and bounded-\(D\) base estimate. |
| [Finding](#finding) | [Matveev's finite formula](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Comparison with the source's determinant at full degree for every selected prime. |
| [Finding](#finding) | [Modulus-one prime counts](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Dyadic count obtained from the recorded prime number theorem. |
