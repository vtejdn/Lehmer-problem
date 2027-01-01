---
author: Yin
---

# Generating a third small-measure pencil line from a single shrinking record

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether a single shrinking strict record supplies a common integral direction making two shorter signed sums have few exterior roots. The original pole and terminal correction tests remain deferred. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Seek one common delay or one central direction under the support and coefficient bounds in C961 v11. Test it against actual irreducible inputs for both signs. |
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
The [test on several grids](../claims/Yin_C_G0979_v11.md#statement) forces growth on the [common odd dilation](../claims/Yin_C_G0979_v11.md#family) of the dense example after all cyclotomic factors are removed from the mean.
The [translated example](../claims/Yin_C_G0979_v11.md#translation) evades that particular inequality, and [C979 v12](../claims/Yin_C_G0979_v12.md#statement) proves growth of order \((\log r)^2\) there by lifting the translation to an independent variable.
For arbitrary offsets the [odd dilations in C996 v1](../claims/Yin_C_G0996_v1.md#statement) settle the supremum question in that lift, leaving the stated relative error in returning to one variable.

For the actual placement exponents, the [grouped derivative bound](../claims/Yin_C_G0979_v13.md#statement) permits arbitrarily large gaps between a fixed number of intervals on which the ratio of the endpoints is at most a fixed power of twice the total multiplicity \(\lambda\).
It bounds \(h-m(C)\) by a constant times \(\mu+\log(2\lambda)\).
On a fixed number of intervals of bounded endpoint ratio [C996 v2](../claims/Yin_C_G0996_v2.md#statement) forces \(m(C)/\log\lambda\to\infty\) along every shrinking record sequence.
This estimate uses interference between odd harmonics of different progressions in one variable, without a specialization error.

I end tests confined to a bounded number of intervals of bounded ratio.
A surviving choice with bounded \(m(C)\) must occupy unboundedly many dyadic intervals as well as many positions in one of them by [C979 v10, (7)](../claims/Yin_C_G0979_v10.md#statement).
For the intermediate range \(M_*/\min M\le\lambda^K\) with \(K>0\) fixed, test the corresponding weighted sum of logarithms of tangents against a bound \(O_K(\log\lambda)\) when the number of occupied intervals grows.
Excluding that bound would suffice by the grouped estimate.
The original objective still requires a construction in a remaining case or a different supply of three small directions.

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
At that least period [C992 v6](../claims/Yin_C_G0992_v6.md#statement) forces \(\gg 5^{d/3}/d^2\) negative weights for the three allowed lifts, with samples in that many distinct primary components.
The [control without the recurrence](../claims/Yin_C_G0992_v6.md#model) has the numerical sparsity property and vanishing total expansion.
It fails the trace congruences needed for integrality, so a lower bound for the number of exterior eigenvalues alone leaves the spectral problem open.
Compare the compulsory points with the total number left by the same lift.
In particular test whether a small total expansion is compatible with many primitive orders which share no grid of comparable size.
[C992 v7](../claims/Yin_C_G0992_v7.md#statement) now excludes concentration on a single order \(q\), even when \(q/\varphi(q)\) is unbounded.
At \(D=5^d\), writing \(x=\log(1/\mu)\), the bound \(m(B_+)=o(x)\) requires every active order to have \(\varphi(q)\ll N/x\) and hence requires \(\gg x\) distinct orders.
Test how many different parts prime to five must occur in the same recurrence and what controls their contributions to the logarithmic mean.
The [orbit argument](../claims/Yin_C_G0992_v7.md#covariance) uses high central moments of the number of reduced residues in one interval.
An extension to arbitrary unions must address simultaneous fluctuations in the counts.
By [C992 v8](../claims/Yin_C_G0992_v8.md#statement), a grid of size \(M\) occupied at a fixed positive density by the active points must have \(M\ll N/x\) if the cost is \(o(x)\).
The [Salem family](../claims/Yin_C_G0992_v8.md#salem) realizes a union of active orders without a dense grid of comparable size.
Its measure is between \(\log5\) and \(\log6\), and the example includes choices with large cost.
For the [repeated denominator](../claims/Yin_C_G0992_v9.md#statement), the centered choice modulo \(5^s\) forces the third measure to grow at least linearly in \(s\) as \(s\to\infty\).
The same lower growth persists with the specified correction \(P H^{s-1}(X+X^{T-1})\), although it changes the first discrepancy to order one.
I end that test and retain [general integral additive corrections](../claims/Yin_C_G0992_v9.md#limits) as the unresolved step.
For an alternative height estimate allowing coefficients over arbitrary fields see [S48](Yin_S_G0048.md#selected-poles).

<a id="full-grid"></a>
## Representatives at every prime above the modulus

On 30 December 2026 UTC I separate the finite construction from its cost on the circle.
Use a prime \(p\ge cd\) for fixed \(c>0\), a period \(T\) of the power sums modulo \(p\) prime to \(p\), and an integral polynomial \(E\) of degree below \(T\) representing those sums modulo the full ideal \((p)\).
For \(G=1-X^T\), let \(H_E\) be the mean over embeddings of the circle integral of \(\log^+|E/(pG)|\).
By [C992 v10](../claims/Yin_C_G0992_v10.md#statement) the minimum normalized logarithmic resultant is attainable over finite extensions on every nonempty permissible support.
This operation leaves \(H_E\) uncontrolled.
Integral Fourier weights on just the compulsory support of size \(K\) force \(H_E\ge(1/4-o(1))\log K\).

The Fourier algebra norm of the periodic coefficient function divided by \(p\) bounds this integral through [C992 v10, (10)](../claims/Yin_C_G0992_v10.md#circle).
A bounded moment of order twice the relative degree over the field of roots of unity, with that degree bounded, would give a [rational representative on the original period](../claims/Yin_C_G0939_v2.md#statement).
For an inversion invariant visible set of size \(r\), a least period at least \(p^{(1/3+\delta)r}\) with fixed \(\delta>0\) excludes a bounded rational Fourier norm as that period tends to infinity by [C992 v11](../claims/Yin_C_G0992_v11.md#statement).
The logarithmic mean in arbitrary fields is outside the descent argument.

On the full grid [C992 v12](../claims/Yin_C_G0992_v12.md#inverse) identifies equality at the finite places with an integral cyclic inverse \(D\) satisfying \(ED=p+GC\).
Its unit sets at the primes over \(p\) are the complements of the visible sets.
The [ordinary product test](../claims/Yin_C_G0992_v13.md#statement) concerns the quotient \(C\) even when no visible unit survives.
It excludes a sparse correction in the indicated multiplier ranges, with the [length input](../claims/Yin_C_G0992_v13.md#length) for the divisible case.
The [comparison of two integrals](../claims/Yin_C_G0992_v13.md#average) does not use this length theorem.
The target is simultaneous control of the positive logarithms of \(D\) and \(C/p\) in the same integral identity.
On the selection in [S48](Yin_S_G0048.md#selected-poles) a bound \(o(\log\log d)\) for both would suffice for the gap.

<a id="partial-primes"></a>
## A modulus supported on some of the primes

The [local modulus comparison](../claims/Yin_C_G0992_v14.md#statement) permits an algebraic integer denominator supported at any nonempty subset of the primes over a common rational prime comparable to or larger than the degree.
When all the selected primes see exactly the same frequencies, the mean log modulus of the denominator is too small to keep the stated cost of the original orbit bounded.
The same proof gives a [rectangular determinant comparison](../claims/Yin_C_G0992_v14.md#rectangle).
The [mean log determinant at twice the support size](../claims/Yin_C_G0992_v16.md#statement) is at least \(c s\log\log s\) for \(s\) distinct roots of unity and \(s\) sufficiently large.
The proof counts [ordered pairs retained under multiplication of their angles](../claims/Yin_C_G0992_v16.md#transport).

The [truncated estimates](../claims/Yin_C_G0992_v15.md#statement) apply directly to the fraction on its actual support.
For integral weights at \(s\) distinct poles with integrated positive logarithm \(o(\log s/\log\log(3s))\), almost every combination of index and embedding has modulus at most \(s^{-1+\epsilon}\) for each fixed \(\epsilon>0\).
The same weights must have a mean positive log contribution of at least \((1-o(1))\log s\) from entries exceeding any fixed power of \(s\).
The test concerns the coefficients in the fractions after normalization, so integrality of a numerator alone does not give the needed lower bound for their mean log modulus.
In the notation of the [trace lift](../claims/Yin_C_G0992_v16.md#lifts), integrality of the weights before division by the modulus leaves a possible loss \(r_0b\) from the sum of log norms.
The [mixed Fourier estimate](../claims/Yin_C_G0992_v17.md#statement) permits an indicator of the whole support against a vector on orders at most \(s^3\).
Use a weighted average of the sets of visible frequencies over the primes dividing the modulus as the second vector.
The [loss on every admissible support](../claims/Yin_C_G0992_v18.md#statement) is \(r_0b=o(\mathcal D_{2s}(S))\).
In particular \(H_E\gg\log\log s\) when the Fourier weights are integral before division by the modulus.
The comparison uses the determinant on the actual support, which may exceed the lower bound of order \(s\log\log s\).

An integral coefficient lift alone can have Fourier weights with negative valuations at primes dividing \(T\).
I select the test of these denominators in the integral inverse identity on the full grid.
It must keep the actual congruences at all places over the modulus and the same archimedean mean.
A choice that satisfies only one of the two conditions cannot provide the proposed low-height partner.

<a id="one-coefficient"></a>
## Imposing the inverse condition by changing one coefficient

On 30 December 2026 UTC I separated the minimum at the finite places from the simultaneous size bound.
For any finite list of nonzero polynomials over a ring of integers, [C992 v20](../claims/Yin_C_G0992_v20.md#statement) gives a single nontorsion unit of arbitrarily small absolute height after a finite extension such that every value generates the corresponding coefficient ideal.
The field degree can grow, so this gives no estimate of small total measure.

Apply this assertion to \(aZ+E(\xi^{-1})\) on the grid, with \(a\) coprime to \(T\).
The [constant coefficient adjustment](../claims/Yin_C_G0992_v21.md#statement) \(E\mapsto E+a\theta\) gives full support and the integral cyclic inverse.
Over arbitrary number fields, imposing these two conditions adds at most \(2\log2\) to the infimum of the circle cost and at most \(\log2\) to that for the Fourier norm in logarithmic form.
After [enlarging the period](../claims/Yin_C_G0992_v21.md#period) sufficiently, both can be small compared with the double logarithm of the new period even when the cost of the initial lift is large.
The new Fourier weights need not be integral.
With the smaller initial period fixed, the [inverse limits](../claims/Yin_C_G0992_v22.md#inverse) contain the sum of the heights of the distinct values \(E(\xi^{-1})/a\).
For a trace lift with \(0<r<T\) visible roots at a prime \(p\) this [cost is at least](../claims/Yin_C_G0992_v22.md#trace) \(\log p\) in both limits.
A small absolute height of the unit alone gives no uniform rate as the input varies.

At \(p\) comparable to the degree and \(T\ge(rp^2)^{1+\delta}\), [C992 v19](../claims/Yin_C_G0992_v19.md#statement) shows that small circle cost forces large grid values even after removing a small multiple of \(r\) fixed grid points or a small multiple of \(\sqrt r\) points chosen separately at each embedding.
The [weighted estimate for shorter periods](../claims/Yin_C_G0992_v19.md#limits) remains conditional.
I now test the original residue classes using matrices of sums of two sets of times.
The [signed relation from graph volumes](../claims/Yin_C_G0939_v3.md#statement) allows arbitrary coefficient fields.
The test must keep the original period classes even if the lift is defined on a larger period.

<a id="moduli"></a>
## Choosing a period and a modulus

The [sampling result for rational phases](../claims/Yin_C_G0939_v4.md#statement) uses only the mean logarithm of the Fourier cost and permits arbitrary field degrees.
Let \(T_0\) be the least trace period modulo \(p\) and \(r\) the number of visible roots.
On the shrinking strict records, for \(p\ge cd\) and \(T_0\ge p^{(1/3+\epsilon)r}\) with fixed \(c,\epsilon>0\), [the cost in logarithmic form](../claims/Yin_C_G0939_v4.md#traces) satisfies \(V_E\gg_{c,\epsilon}\log\log d\) for every lift at every period.
This result needs the hypothesis on the least period.
It supplies no such prime by itself.

Independently of the least period, [C992 v23](../claims/Yin_C_G0992_v23.md#statement) gives a growing lower bound at almost all integer moduli in every interval \([X,2X]\) with \(\log X\ge\exp(Cd^3)\).
For one fixed reciprocal quadratic, the [exceptional moduli from its own traces](../claims/Yin_C_G0992_v23.md#exception) tend to infinity while the Fourier cost remains bounded even with the integral inverse imposed.
This polynomial has fixed positive measure.
I select the test of choosing an exceptional modulus from the original orbit in growing degree.
It must retain enough original poles and account for the numerator after division and every conjugate at infinity.
In particular, at one reciprocal pair test whether using its own trace in the modulus simply restores the same unnormalized derivative after cancellation.
A lower bound for \(V_E\) alone leaves open a smaller integral of the signed sum.

The [centered antiperiodic lift](../claims/Yin_C_G0992_v24.md#statement) gives the actual term \(-v_NK_i\) for pair \(i\) after division by its own trace.
Choosing the periods separately does not keep the cost bounded on growing sets.
Even allowing a common algebraic scalar for the sum and testing only the aggregate divisibility, the [reduced denominator test](../claims/Yin_C_G0992_v24.md#labels) excludes bounded cost on all growing selections, including unions of whole blocks.
The uniform logarithmic growth in the number of selected labels for separate periods is stronger than what is proved for a common scalar on whole blocks.
I end the centered construction test.
For general representatives I now test noncentered trace intervals with the [support restriction from the signed quotient](Yin_S_G0048.md#signed-subsets), keeping the cost after the torsion denominator is cleared.

For the given full period clearing, [C992 v25](../claims/Yin_C_G0992_v25.md#remainder) gives an integral test at fixed interval starts.
The [recurrence estimates](../claims/Yin_C_G0992_v26.md#statement) bound every intervening gap when the trace class is nonzero.
If \(d^{o(1)}\) intervals of length \(d\) cover the numerator, the height of the modulus is at most \(d^{o(1)}\) and the cost \(H\) after clearing the period is \(o(\log\log d)\), then \(T\le d^{1+o(1)}\).
The same bound for such a cover follows from \(b_a+V_E\le d^{o(1)}\) alone.
These tests do not persist automatically when the clearing changes.
I select the arithmetic of the surviving short periods, including the multiplicities and the cost of the signed quotient for the same representative.

For \(p\ge d\) and a period prime to \(p\), [C992 v27](../claims/Yin_C_G0992_v27.md#statement) gives a lower bound for the signed cost using the least trace period, without a support assumption.
The cyclic differences also give an upper estimate using a specific integer lift.
For [periods divisible by the prime](../claims/Yin_C_G0992_v28.md#statement), if all reduced multiplicities are less than \(p-1\), one evaluation suffices at the least period modulo \(p^h\).
For period valuation \(\ell\ge h\), linear recovery independent of the lift requires and permits \(p^{\ell-h}+1\) evaluations.

Let \(A\) generate the contraction of the modulus ideal to the integers.
Count its prime powers in full away from \(T\), and count each prime shared with \(T\) once.
If [the resulting integer](../claims/Yin_C_G0992_v29.md#statement) is at least \(d\), then \(T\le d^{1+o(1)}\) forces the signed cost to diverge.
The [full modulus estimate](../claims/Yin_C_G0992_v30.md#statement) gives this conclusion for \(A\ge d^{1+\delta}\) with fixed \(\delta>0\), even when all its primes divide \(T\).
In the remaining case only the gcd with a controlled divisor of \(T\) enters the excess over the discriminant estimate in the second alternative of (2) there.

<a id="prefix"></a>
## If only the initial interval is lifted

On the [selected records](../claims/Yin_C_G0992_v31.md#statement), for an integer modulus and interval length each comparable to \(d\), the cost of a full-support trace lift already grows at least as a constant times \(\log\log d\) under the depth condition in (5) there.
No trace congruence beyond that interval is required.
The exact [terminal correction](../claims/Yin_C_G0992_v31.md#tail) can restore integrality while canceling all original poles.
To use the pole count one must have an integral corrected numerator and retain enough of the original orbit on the same choice.
For [Salem inputs](../claims/Yin_C_G0992_v31.md#salem) the stronger test for changes at few roots uses the same fixed weights at all embeddings.
It does not require the earlier-degree selection.

On 30 December 2026 UTC I pause this route.
Low cost is still unproved for the simultaneous prefix and terminal data, and the restrictions on small spans, short periods or deep roots give no general arithmetic source.
Resume with a construction supplying both estimates and integrality with surviving poles, or a different operation on actual shrinking records producing three pairwise nonproportional lines with no common nonconstant factor and small positive total cost under the required normalization.

<a id="surviving-factors"></a>
## Which conjugates can survive the common divisor?

For three products of the minors of four rows, [C994 v1](../claims/Yin_C_G0994_v1.md#statement) bounds the discrepancy between the prime valuations of their contents in terms of the measures after common division.
For two paired levels of powers with a shifted column, \(4q^2\) divides the largest coefficient of the primitive relation, with an additional factor of two for even \(q\).
The reduced measures have sum at least \(2\log q-O(\log\log(3q))\).
The [four consecutive powers](../claims/Yin_C_G0994_v1.md#open) do not have this proved discrepancy.

For coefficient fields of bounded degree over the field of roots of unity, [C995 v1](../claims/Yin_C_G0995_v1.md#statement) limits the nontorsion roots coming from radicals of products of conjugates.
A bounded embedding average leaves only a root of unity times a rational power of one conjugate in this class.
The broader statement about solvable extensions has a further exception involving the field of the blocks.
Use the [cost of one line](../claims/Yin_C_G0995_v1.md#cost) to test whether actual additive identities of the remaining factors can survive after introducing arbitrary torsion factors in the third direction.
An identity treating the conjugates as formal variables cannot decide all additive identities on the given algebraic roots.
[C995 v2](../claims/Yin_C_G0995_v2.md#statement) gives a finite list for one fixed record under its relative degree and measure conditions, up to common rotation and substitution.
It requires two entries with nontorsion roots, and two entries with a bounded total number of signed binomial factors for their torsion parts.
The pairs may differ.
The bound may depend on the input record.

<a id="tensor"></a>
## Which new roots occur after pair products cancel?

The [bordered tensor square](../claims/Yin_C_G0994_v2.md#statement) supplies the three normalized polynomials \(V^2,X^qW^2,V^2-s^2X^qW^2\) over a cyclotomic field.
All mixed noninverse products disappear, while the third entry retains the full squared root orbit with measure \(2\mu\).
The endpoint calculation leaves only the listed phases for small cost.
For \(a,b\) distinct noninverse original roots, the [leading pole coefficients](../claims/Yin_C_G0994_v2.md#poles) give \(2sW((ab)^{-1})=(a^q+b^q)V((ab)^{-1})\).
The common division preserves this ratio and \(\deg V\le d^2\) by the adjugate representation.
Thus [C994 v3](../claims/Yin_C_G0994_v3.md#statement) tests the new classes up to torsion using one large order in characteristic two.

With repeated reduction the [inertia comparison](../claims/Yin_C_G0994_v4.md#statement) also uses the valuation at the odd order lift.
The sextic and its [cyclotomic replacement](../claims/Yin_C_G0994_v4.md#substitute) give identical reduced data and different behavior on the original roots.
I defer further counts based solely on the reduction.
To use the three-line gap one still needs simultaneous control of the new factors at the same embeddings.

<a id="kernel-outputs"></a>
## Two real reciprocal kernels on the same line

I close the test of producing two more directions by Szegő composition after [C999 v10](../claims/Yin_C_G0999_v10.md#statement).
The nontrivial case with an occupied even coefficient uses [the mean of the local parameters](../claims/Yin_C_G0999_v7.md#statement) and [interpolation at the actual occupied positions](../claims/Yin_C_G0999_v9.md#statement).
At a point on the innermost circle with maximal multiplicity, [the exact formula](../claims/Yin_C_G0999_v10.md#boundary) ensures a pole at every embedding.
The independent proof for only odd interior exponents uses a rational three-line relation.
For a fixed irreducible input meeting the power condition, [C1000 v1](../claims/Yin_C_G1000_v1.md#statement) decides whether cyclotomic padding can produce that odd support.
This gives no supply of such padding for shrinking sequences.

For one output, [strict contraction](../claims/Yin_C_G0999_v6.md#statement) on the unpadded strict record forces every rational integer output other than the two pure power cases to have measure zero.
The [unit parameter example](../claims/Yin_C_G0999_v8.md#units) gives two further directions at small measures but requires growing denominators in that construction.
A single output without a nonzero interior coefficient is always available from the kernel \(1+X^d\).
By [C999 v11](../claims/Yin_C_G0999_v11.md#statement), a nontrivial integer output with a nonzero interior coefficient requires the first positive occupied input index to be at least a constant times \(\log d/\log\log d\).
When almost all positions are occupied, a single pair of integer polynomials of degree \(O(\sqrt d)\) relates all input and oriented output coefficients.
The resulting [prime congruences](../claims/Yin_C_G0999_v11.md#primes) still need an opposing constraint using the same two polynomials.
A new supply test must identify the coefficient changes that could give an additional line by another operation.

<a id="evidence"></a>
## Evidence Pointers

- Unrestricted rational three-line Mahler-gap theorem after scalar content removal: [C345v1036](../claims/Yin_C_G0345_v1036.md#statement).
- Three-line Mahler-gap theorem over bounded-degree extensions of \(\mathbb Q(\mu_\infty)\) and unit counterexample at unbounded degree: [C978v8](../claims/Yin_C_G0978_v8.md#statement), [C978v8 scope](../claims/Yin_C_G0978_v8.md#scope).
- Two-line sufficiency on shrinking records and tower-degree ceiling for shrinking multiples: [C976v2](../claims/Yin_C_G0976_v2.md#records), [C976v12](../claims/Yin_C_G0976_v12.md#statement).
- Failure modes of cyclotomic power identities, type IV Salem interlacings and low-rank rotation padding: [C968v1](../claims/Yin_C_G0968_v1.md#powers), [C968v2](../claims/Yin_C_G0968_v2.md#statement), [C968v3](../claims/Yin_C_G0968_v3.md#statement), [C979v3](../claims/Yin_C_G0979_v3.md#rotations), [C979v5](../claims/Yin_C_G0979_v5.md#statement).

<a id="two-signs"></a>
## A common delay for the two shorter sums

On 1 January 2027 UTC a fresh comparison through S104 found no eligible proposed root left without a test.
It suggested revisiting the three-line question by counting the exterior roots of two integer perturbations.
I resume this construction because the [new count theorem](../claims/Yin_C_G0961_v11.md#statement) gives a separate way to certify the measures of both lines.
For a shrinking record \(P\) of degree \(d=2g\), split \((z^2-1)P=z^{g+2}B-B^\#\) at the middle as in the [exact identity](../claims/Yin_C_G0961_v11.md#delays).
A common \(k\) between \(g/3\) and \(2g/3\) with both \(z^k B\pm B^\#\) having \(o(\sqrt d/\log d)\) exterior roots would contradict the theorem.
The same conclusion holds for an admissible central perturbation satisfying this count at both signs.
The [ramification estimate](../claims/Yin_C_G0961_v11.md#growth) supplies a second test on the components meeting the unit circle for reciprocal perturbations.
The [plastic number example](../claims/Yin_C_G0961_v11.md#directions) has positive limiting measure and distinguishes the central monomial from a direction involving the fifth cyclotomic polynomial.
It makes testing a flexible choice essential.

I assigned a bounded search for control of both signed counts through the crossings, components and choice of a shorter sum.
I also compare the available central coefficients and possible extra cyclotomic factors under the same support restriction.
The existence of a suitable direction on hypothetical shrinking inputs is open.
If the counts cannot be made small and the only information is an additional necessary condition with no construction, reconsider this allocation.
The earlier correction at prescribed poles remains paused.
