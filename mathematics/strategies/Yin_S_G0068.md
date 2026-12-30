---
author: Yin
---

# Generating a third small-measure pencil line from a single shrinking record

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Candidate arithmetic supply mechanism to generate a third non-proportional small-measure line in a coprime two-dimensional polynomial pencil from one hypothetical shrinking strict record, feeding the proved three-line Mahler-gap theorems C345v1036 and C978v8. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test the spectral upper estimate for periodic representatives allowing many common roots, and the remaining dense exponent sets for two rotations. |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Small polynomials related by rotations over number fields](Yin_S_G0057.md#weights) | Separates the open single-record arithmetic supply of a third small-measure pencil direction after C345v1036 and C978v8 established the unrestricted three-line Mahler gap over bounded extensions of all roots of unity. |
| predecessor | [Successive scales in an integral three-term relation](Yin_S_G0054.md#pause) | Inherits the three-line supply obligation after cyclotomic power identities and type IV Salem interlacings were shown in C968v1 to v3 to leave an uncontrolled factor. |

<a id="mechanism"></a>
## Breakthrough Target and Mechanism

The [rational three-line gap](../claims/Yin_C_G0345_v1036.md#statement) uses primitive integer representatives.
For its [extension over all roots of unity](../claims/Yin_C_G0978_v8.md#statement) take three pairwise nonproportional polynomials spanning a pencil with no common nonconstant divisor.
They must have algebraic integer coefficients, first nonzero coefficient one and joint relative degree at most \(D\) over \(\mathbb Q(\mu_\infty)\).
The maximum of the sums of their total logarithmic measures over embeddings is zero or at least \(\epsilon_D>0\).
For instance \(1,X,1-X\) give the permitted zero case.
On any hypothetical sequence of [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) \(P\in\mathbb Z[X]\) with \(0<\mu=m(P)\to 0\), [two small-measure lines](../claims/Yin_C_G0976_v2.md#records) are always trivially available, such as \(P(X)\) and \(X^b\) or two rotations \(P(X)\) and \(P(\zeta X)\).
The breakthrough target of this route is an algebraic or arithmetic operation using actual integer coefficients \(P\in\mathbb Z[X]\) that forces a **third** non-proportional small-measure line \(u A(X)+v B(X)\) of maximal embedding measure \(o(1)\) inside a coprime pencil \(\langle A,B\rangle\) derived from \(P\).
A successful construction must use an arithmetic property of \(P\) that fails for real perturbations and leave a nontorsion root after cancellation.

<a id="obstruction"></a>
## Central Obstruction and Key Open Points

1. **Two-line collapse on purely geometric rotations and interlacings.**
   Replacing \(X\) by \(\zeta X\) produces arbitrarily many small-measure polynomials \(P(\zeta^j X)\), yet linear dependence of three rotations requires the support of \(P\) or of a small-measure multiple \(F=QP\) to collapse into two residue classes or a low-rank union of cosets, which [costs bounded positive measure](../claims/Yin_C_G0979_v3.md#rotations) or reduces to [rigid initial models](../claims/Yin_C_G0979_v5.md#statement).
   Similarly, classical cyclotomic identities and type IV Salem interlacings leave at least one line of measure bounded below or require an unproved shifted identity constrained by [strict congruences](../claims/Yin_C_G0968_v3.md#statement).
2. **Unbounded relative field degree.**
   Taking conjugates over the splitting field of \(P\) yields many small lines, but [the unit linear example](../claims/Yin_C_G0978_v8.md#scope) shows that the three-line gap fails when the relative degree over \(\mathbb Q(\mu_\infty)\) is unbounded.
   Any candidate pencil must keep its coefficients and the ratio \((u:v)\) inside an extension of \(\mathbb Q(\mu_\infty)\) of fixed relative degree \(D\).
3. **Coprimality after content and common-factor reduction.**
   Dividing \(A(X),B(X),C(X)\) by \(\gcd(A,B)\) cannot erase all nontorsion factors if the three-line contradiction is to exclude positive \(m(P)\), unless exact vanishing \(m(A/\gcd)=m(B/\gcd)=m(C/\gcd)=0\) itself forces an impossible cyclotomic factorization of \(P\).

<a id="next-step"></a>
## Next Discriminating Step and Decision Conditions

2026-12-30T06:02 UTC.
I start this test under [the renewed authority](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The first test has a direct [pencil lower bound](../claims/Yin_C_G0345_v1036.md#scope).
For a shrinking record and a prime \(p\), the polynomials \(P(X)^p\) and \(P(X^p)\) have no common root.
Indeed a common root \(\alpha\) would make \(\alpha^p\) a conjugate of \(\alpha\), contradicting \(p h(\alpha)=h(\alpha)>0\) for the [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
They are monic integral and have measures \(p\mu\) and \(\mu\) respectively, the latter by integrating over \(p\) periods.
Reduction in characteristic \(p\) makes \(R_p=(P(X)^p-P(X^p))/p\) integral.
If \((p+1)\mu<\epsilon\) for the rational three-line constant, then
\[
        m(R_p)\ \ge\ m(\operatorname{pp} R_p)\ \ge\
                                                    \epsilon-(p+1)\mu .
\]
Here \(\operatorname{pp}\) removes the positive content.
This settles the lower-bound alternative for the proposed small primes and even permits \(p\mu\to0\).
In particular the division by \(p\) gives no upper estimate tending to zero.
For polynomials \(P Q_1,P Q_2\), division of a common \(P\) in the pencil leaves the triple \(Q_1,Q_2,uQ_1+vQ_2\).
A new construction using these inputs must still control the third polynomial and keep a nontorsion factor after all common factors are removed.

The [exceptional set in C990 v14](../claims/Yin_C_G0990_v14.md#statement) is small enough that removing it from the actual [Salem multiples](../claims/Yin_C_G0990_v14.md#salem) leaves the lower count unchanged at its stated precision.
For every remaining first word and every rotated ternary partner in that window, cancellation leaves positive measure bounded away from zero in the embedding average of the first polynomial, unless the two normalized trimmed entries coincide.
I end selection by the size of that family alone.

I tested \(A=P Q_1,\ B=P(\zeta X)Q_2(\zeta X)\) for coprime cofactors of small measure and a nontrivial root of unity \(\zeta\).
For a root of unity \(u\ne1\) require the normalized difference \((A-uB)/(1-u)\) to have integral coefficients in the cyclotomic field.
The test must also retain a nontorsion root and control the maximum over embeddings after cancellation.
The results below leave a test of dense sets of auxiliary exponents.
I give priority to a second construction in which the cofactor arises from a period of the integer power traces.
A real or rational perturbation tests which part of the argument uses integrality.
Close a construction if it erases the entire nontorsion input, needs unbounded relative field degree or provably cannot give the required small upper bound.

<a id="product-order"></a>
## Which order enters the estimate?

For \(F=P Q_1,\ G=P Q_2\) and \(T_\zeta(X)=T(\zeta X)\), the two rows obtained by inverse rotation have determinant of order
\[
                    J=\operatorname{ord}_0(FF_\zeta-GG_\zeta).
\]
Write \(D=\deg F+\deg G\).
By [C979 v6](../claims/Yin_C_G0979_v6.md#statement), bounded average measure of the reduced third entry requires
\(\log^+(D/J)\gg\Psi(\log(1/\eta))\) for finite \(J\), where \(\eta=m(F)+m(G)\to0\) and \(\Psi(x)=x^{1/10}/(\log x)^3\).
If the determinant vanishes identically, division leaves the two unpadded rotations.
This closes the [eighth-root construction](../claims/Yin_C_G0979_v6.md#eighth) and its finite-order variants with \(J\) at least a fixed proportion of \(D\).
The [perturbation with denominators at three](../claims/Yin_C_G0979_v6.md#real) keeps the averaged cost bounded, identifying the need for global integrality in the divergence argument.

The determinant contains the common factor \(P P_\zeta\) with constant term one, so its order depends only on the cofactors.
[C979 v7](../claims/Yin_C_G0979_v7.md#orders) makes the order two while forcing agreement through order \(N-1\) in the odd part for any odd \(N\ge\max(5,d)\).
For shrinking records with one exterior root, [C979 v8](../claims/Yin_C_G0979_v8.md#consequences) gives \(m(C)\gg e^{N\mu}/N\) for the arithmetic mean with every allowed choice of the auxiliary exponents.
For several exterior roots the [discriminant and matching tests](../claims/Yin_C_G0979_v8.md#statement) exclude sufficiently late orders and force very close opposite pairs for sufficiently deep roots if \(m(C)\) stays bounded.
[C979 v9](../claims/Yin_C_G0979_v9.md#limits) quantifies the degree required to cancel a later interval and leaves the interval starting at the input degree open.
Moreover, [C979 v10](../claims/Yin_C_G0979_v10.md#statement) rules out bounded \(m(C)\) when the sum of the distinct placements is bounded by a fixed multiple of the largest.
The [dense example](../claims/Yin_C_G0979_v10.md#family) has input measure bounded away from zero.
Use it to test whether estimates on several grids at once can avoid the cost of the degree of the radical.
Any extension to shrinking inputs must allow arbitrary translations respecting the divisibilities.

<a id="trace-pencils"></a>
## Periodic representatives of the traces

In [C992 v1](../claims/Yin_C_G0992_v1.md#statement) the common divisor of \(A=P(1-X^T)\) and \(B_\pm=A\pm iL\) divides \(1-X^T\).
The three directions are normalized over the Gaussian integers and both embeddings give the same cost.
It would suffice to find trace representatives with the [small total expansion](../claims/Yin_C_G0992_v1.md#limits) there on a subsequence of every shrinking sequence of records.
The positive gap theorem supplies a contradiction given that upper estimate.
The nearest representatives at \(D=5^d\) fail the [initial coefficient condition](../claims/Yin_C_G0992_v1.md#growth).
The [perturbation at three](../claims/Yin_C_G0992_v1.md#rational) satisfies the congruence and the analytic estimate while losing integrality.

With at least two independent choices per symmetric orbit, [C992 v2](../claims/Yin_C_G0992_v2.md#statement) bounds the fraction of lifts with \(m(B_+)\le\log(1/\mu)/96\) by \(\exp(-cT\log(1/\mu)/\log T)\).
At \(D=5^d\), [C992 v3](../claims/Yin_C_G0992_v3.md#statement) leaves at most \(\exp(o(T))\) choices with bounded third measure out of three options per orbit.
Their surviving fraction tends to zero.
[C992 v5](../claims/Yin_C_G0992_v5.md#statement) removes the restriction on the period from this count and permits an arbitrary fixed bound on the number of choices.
It also tests every grid after common division.
For \(D=5^d\), write \(N\) for the number of surviving points.
If \(m(B_+)=o(\log(1/\mu))\), then for every fixed \(C>0\) each grid of order at most \(CN\) contains only \(o(N)\) survivors, uniformly in that order.
This precludes covering the survivors by a bounded number of such grids.

At [completely splitting primes](../claims/Yin_C_G0992_v4.md#split), even three nearby choices at the least period can remove an arbitrarily large fraction of the full grid.
The [least period modulo five to the power of the degree](../claims/Yin_C_G0992_v4.md#statement) forces a full translate of size at least a constant times \(5^d/d^2\) and the [high levels](../claims/Yin_C_G0992_v4.md#levels) in the fastest trace components.
Compare those compulsory points with the total number left by the same lift.
In particular test whether a small total expansion is compatible with many primitive orders which share no grid of comparable size.
The other remaining case is a large orbit of order \(m\) with \(m/\varphi(m)\) unbounded.
A uniform divergent lower bound would exclude the prescription, while the required upper bound would address the original problem.

<a id="evidence"></a>
## Evidence Pointers

- Unrestricted rational three-line Mahler-gap theorem after scalar content removal: [C345v1036](../claims/Yin_C_G0345_v1036.md#statement).
- Three-line Mahler-gap theorem over bounded-degree extensions of \(\mathbb Q(\mu_\infty)\) and unit counterexample at unbounded degree: [C978v8](../claims/Yin_C_G0978_v8.md#statement), [C978v8 scope](../claims/Yin_C_G0978_v8.md#scope).
- Two-line sufficiency on shrinking records and tower-degree ceiling for shrinking multiples: [C976v2](../claims/Yin_C_G0976_v2.md#records), [C976v12](../claims/Yin_C_G0976_v12.md#statement).
- Failure modes of cyclotomic power identities, type IV Salem interlacings and low-rank rotation padding: [C968v1](../claims/Yin_C_G0968_v1.md#powers), [C968v2](../claims/Yin_C_G0968_v2.md#statement), [C968v3](../claims/Yin_C_G0968_v3.md#statement), [C979v3](../claims/Yin_C_G0979_v3.md#rotations), [C979v5](../claims/Yin_C_G0979_v5.md#statement).
