---
author: Yin
---

# Independent review of strict exterior motion and factor recurrence in C345 v945

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T14:05 UTC I found all four parts of the [statement](../../claims/Yin_C_G0345_v945.md#statement) and both directions of the [measure limit](../../claims/Yin_C_G0345_v945.md#limits) supported.
In particular, strict motion and the assertion about the minimum degree hold for each fixed input under the basic hypotheses alone.
Only the failure of division by the specified shifted factor uses the additional construction in part 3.
I read the shifts as nonnegative integers, the source polynomials \(Q\) as real and the irreducible factors in part 4 as monic over \(\mathbb Q\), hence integral.
I found no outstanding mathematical or source objection to this use.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the assigned questions and fixed path and verified the 18,528-byte working input before inspection against SHA-256 `3E892A04AFD5098F0DDE7A479E642AC05324EE524EE77849C34A03B8BEA269FF`.
The finding covers that revision before any assessment append.
I read the applicable rules and Task context, the candidate, the needed v938 mathematics and the source passages.
The candidate itself attributes the reflected-pair observation to R1886 and identifies the earlier citation issue.
I checked the arguments and compared the source diagnostics before consulting prior project verdicts.
After forming my first findings I examined the v938 selection and R1881, compared v943 and R1886 for provenance and checked the limited rank comparison against R1668.
The v938 body through byte 25,976 matches the digest in R1881.
I used that review only for the unchanged inputs bound below and checked their application here.
R1886 covers the earlier conditional alternatives and supplies no verdict on the strengthened version.
There was no local mathematics erratum file.

### The two transforms and the exact count

The power sums of \(s,q\) start at \(2,X-3\) and satisfy \(S_{j+2}=(X-3)S_{j+1}-2S_j\).
Each positive-degree sum is monic integral, and the transform doubles constants.
The resulting triangular map determines the full input uniquely.
The sum and product of \(w,w'\) are \(X-1,X\).
Ked26 (4.3) at \((n-k+j,j)=(m+j,j)\) therefore has summands \(w^m s^j,(w')^m q^j\), including \(j=0\).
For \(y=w/w'\), one has \(y+y^{-1}=(X-1)^2/X-2\), \(Xy=w^2\) and \(w^2+1=s(X-1)\).
The reflected identities give \(m=2n\) in Ked24 (2.4).
These are rational identities before summation, and the resulting polynomial identity includes \(X=1\).
The shift in Ked26 Remark 5.6 omits exactly the first term.

For \(J\) real and nonzero on the circle, each interior linear factor adds one full turn and each exterior factor adds zero.
Conjugation reverses the argument while reversing traversal, so the upper semicircle contributes \(h\pi\) for \(h\) interior factors counted with multiplicity.
Starting at argument \(j_0\pi\), it reaches each level \((j_0+j-1/2)\pi\), \(1\le j\le h\), by continuity.
These give distinct real-part zeros in the trace variable because \(X\) is strictly decreasing.
For an open-disk input this accounts for degrees \(2n+k\) in Ked24 and \(k+m\) in Ked26, with twice as many crossings on the full circle.
Positive degree is exhausted by distinct roots, and degree zero gives the constant two.
For the closed disk, scaling the roots by \(0<t<1\) preserves the leading coefficient.
As \(t\uparrow1\) compactness gives a convergent subsequence of ordered root tuples whose product polynomial is the coefficientwise limit, allowing both collisions and endpoints.

Once the interior count is exact, continuity forces those levels in order, even without monotonicity of the argument.
At crossing \(j\), the sign of \(\Re((1+s)J(s))\) is \((-1)^{j_0+j}\) since \(\Im s>0\).
The two endpoint multipliers \(1+r,1-r\) give the ratios in (5.3) and signs \((-1)^{j_0},(-1)^{j_0+h+1}\) in angular order.
When the next count is \(h+1\), every gap therefore contains exactly one root, including the end gaps and the single gap for \(h=0\).
Reversing the list preserves the new first and last entries.

### Nonvanishing, signs and strict motion

The reflected polynomial has constant \(2^N\), even if \(H(0)=0\).
At any nonzero \(u\) the gcd multiplicity is the minimum of the multiplicities of \(u,2/u\) in \(H\), the same at both points.
The circle is free of roots, so each pair contains a distinct simple exterior root and occurs only once.
The monic rational gcd divides \(H\) and is integral by Mil22, Proposition 1.14.
For one pair the absolute value of its sum lies strictly between \(2r\) and \(17/6\) by strict increase of \(v+2/v\) for \(r<v<3/2\).
For two pairs the sums \(\tau_+,\tau_-\) have opposite signs, so the quadratic coefficient \(4+\tau_+\tau_-\) lies in
\[
  \big(4-(17/6)^2,\,4-(2r)^2\big)=(-145/36,-4).
\]
Neither case permits integral coefficients.
This excludes simultaneous vanishing independently of any prescribed divisor.

Removing all copies of \(1+s\) preserves the absolute value at \(-2\) and leaves a nonzero integer at \(-1\).
The difference \(|2+z|^2-2|1+z|^2=2-|z|^2\) gives a factor greater than \(r\) at each of the \(c-2\) remaining interior roots.
Both exterior ratios exceed one, using \(2+z>-1-z>0\) for the negative root.
Even degree and the root locations give \(H(-2)>r^{c-2}\ge1\).
At \(m=0\), either \(H(-1)=0\) or \(c=N\ge4\) and \(|H(-1)|<H(-2)/2\) with \(H(-2)>2\).
Thus \(P_0(0)>1\), while \(P_m(0)=(-1)^mH(-2)\) for every \(m>0\).
This verifies (2) and the strict bound at every index.
Bounded \(c\) on a subsequence would bound all coefficients after removal by the root radius \(3/2\), leaving only finitely many integral polynomials with strictly positive exterior parameters.
Hence shrinking forces \(c\to\infty\).

Now \(h=N+m-2\), including the added roots at \(-1\).
Both \(H(\pm r)\) are negative by even degree and one simple root beyond each endpoint.
The signs at \(0,a,b\) and near positive infinity are \((-1)^m,(-1)^{m+1},-1,+1\).
The two exterior intervals each supply one more root, exhausting the degree and establishing simplicity and the counts used for interlacing.
For a retained unit factor the complementary roots are all interior, so \(b^{\deg T_m}\ge |T_m(0)|=|P_m(0)|\).
Taking logs gives (3) and the two divergence conclusions.

On the negative branch \(0<t<\log r\) since \(X(-r e^{\log r})=0\).
At either exterior root of the transform, \(ww'=x>0\) implies \(s\ne-1\) and \(q\ne-1\).
Since \(H_m(s)=-H_m(q)\), the absence of a reflected pair in \(H\) makes both evaluations nonzero.
The squared-distance difference \((e^{2t}-1)(2-|z|^2)\) makes every interior ratio exceed \(e^t\).
The opposite exterior ratio exceeds one.
The remaining ratio is therefore at most \(e^{-ht}\).
For \(t\ge\eta\), division by \(e^\eta\) gives \(t-\eta\le e^{-ht}(1-e^{-t-\eta})\le2t e^{-ht}\).
For \(t<\eta\), collecting the \(e^\eta-e^t\) terms gives \(\eta-t\le(1-e^{-2t})/(e^{ht}-1)\).
Both bounds are at most \(2/h\), uniformly down to arbitrarily small \(ht>0\).

On either branch the sign of \(P_m(X(s))\) is \(\sigma^m\operatorname{sgn}(t-t_{m,\sigma})\) by the unique simple crossing.
At \(t=\eta_\sigma\), \(1+q\) has sign \(\sigma\) since \(|q|>4/3\), and \(H(q)\ne0\).
This fixes a strict side of the limit for all \(m\).
At \(t=t_{m,\sigma}\), \(P_{m+1}(X(s))=(s-q)(1+s)^mH(s)\) has sign \(\sigma^{m+1}\operatorname{sgn}(t_{m,\sigma}-\eta_\sigma)\), since \(H\) is positive beyond either exterior root and negative between it and the circle.
Consequently \(t_{m,\sigma}-t_{m+1,\sigma}\) has the sign of \(t_{m,\sigma}-\eta_\sigma\).
Estimate (1) gives convergence for fixed \(H\).

### Division, repetition and the two different limits

Part 3 retains the full v938 conditions, including even \(d\ge20\), all signs of \(B\), exact divisibility and equality at zero.
On the circle \(|B|\le(r^d-1)/(r-1)<2^d\), so the strict comparison with \(s^{2d}\) applies to the entire polynomials and gives all roots of \(A\) inside.
The bound \(|B(-1)+B(-2)|\le d+2^d-1\) gives \(R_0(0)>0\).
Monic division then yields \(U\) integral with \(U(0)=1\).
In v938 (7) the negative Laurent coefficient \(p_{d-j}\) of \(BU(X)\) is divisible by \(2^j\) since every contributing term uses at least \(j\) copies of \(2/s\).
The correction replaces \(s^{-j}\) by \(2^{-j}s^j\) without changing the trace.
The divided differences of \(s,q\) are monic in degree \(j-1\), giving leading coefficient \(p_0/2^d=b_0\) in degree \(d-1\) for \(V\).
After reflection the two correction terms have opposite signs.
Their shifted sum is \((s-q)(w^m-(w')^m)V\), with \((s-q)^2=X^2-6X+1\).
The divided difference of \(w,w'\) starts at \(1,X-1\) and its recurrence with coefficients \(X-1,-X\) preserves monicity in degree \(m-1\).
Thus the remainder has degree \(d+m<2d+m\) and nonzero leading coefficient \(b_0\) for every \(m\ge1\), including the first shift.

For part 4 the only input is the basic \(H\).
At an occurring \(x\), positivity and exclusion of \(a,b\) ensure distinct nonzero multipliers.
A zero amplitude would force both to vanish, already excluded.
Dividing by \((w')^j H(s)\) shows that \(P_j(x)=0\) is equivalent to \(y^j=-H(q)/H(s)=y^m\), including earlier indices.
Changing the preimage inverts \(y\).
A second occurrence is equivalent to finite order \(l>1\), and all nonnegative indices in that residue class occur, including \(m+l\).
At \(x=1\) the multipliers are opposite, so this test also works there.

The recurrence gives \(C_l(y+y^{-1})=y^l+y^{-l}=2\).
Only the leading monomial of \(C_l\) contributes at either exponent \(\pm l\) after substituting \(X+X^{-1}-4\), with coefficient one at each.
Multiplication by \(X^l\) after subtracting two thus gives a monic integral annihilator of degree \(2l\) and constant one.
The minimal polynomial and its monic cofactor are integral by Mil22, Proposition 1.14, so both constants have absolute value one.
For the alternative argument I checked The26b, Commutative Algebra, revision ed88ff78, printed and PDF p. 77, Lemma 36.6, also [Tag 00GN](https://stacks.math.columbia.edu/tag/00GN).
It concerns composition of integral ring maps.
Both \(y^{\pm1}\) satisfy \(Z^l-1=0\) and both \(x^{\pm1}\) satisfy \(Z^2-(4+y+y^{-1})Z+1=0\).
Lemma 36.5, [Tag 02JJ](https://stacks.math.columbia.edu/tag/02JJ), gives integrality of each finitely generated extension from these generators, so transitivity applies to the indicated tower.
The direct polynomial settles the unit assertion independently.

An irreducible monic factor occurring twice would be the minimal polynomial of such a unit.
At every index \(|P_m(0)|>1\), so at least one irreducible monic factor has constant term of absolute value greater than one.
For fixed \(H\), (1) bounds all roots by a common constant \(M\).
For a monic factor of degree \(e\), the coefficient of \(X^{e-j}\) has absolute value at most \(\binom{e}{j}M^j\).
Thus only finitely many nonunit irreducible factors are possible up to any fixed degree, each at most once, proving divergence of the minimum degree.
This argument gives no rate uniform in varying \(H\).

For variable inputs with a retained \(U_m\), the monic-first resultant multiplies the quadratics
\[
  -u\big(z^2-(u+u^{-1}-4)z+1\big)
\]
over its roots.
The coefficients are integral by symmetry in the roots before extracting \(-u\), and both end coefficients are \(U_m(0)\).
The interior traces lie in \([-2,2]\), including trace \(-2\) at \(u=1\).
Each exterior trace exceeds two and gives one positive logarithm \(\operatorname{arcosh}((u+u^{-1}-4)/2)\), with multiplicity even for coincident quadratics.
The leading coefficient contributes zero.
The two terms tend to zero together precisely when the two exterior roots approach their respective endpoints, by strict increase of \(u+u^{-1}\) in each outward direction from six.
This is equivalent to both \(t_{m,\pm}\to0\), hence by (1) to both \(\eta_\pm\to0\) when \(N+m\to\infty\).

### Source checks and scope

I checked Ked24 in the journal and arXiv v3, and Ked26 in the published edition, at the passages bound below.
Ked26 reference [3] identifies the journal article.
Ked26 footnotes 1 and 2 qualify the ring comparison in Ked24 (2.2) and the missing exception in Lemma 5.1 respectively.
The claim uses neither integral presentation equality nor a general assertion that every recurrence admits specialization of its two coefficients.

In both Ked24 texts the displayed \(y=e^{2\pi i\theta}\) gives \(y+y^{-1}=2\) at \(\theta=1\) while the real expression requires \(2\cos1\).
For the radian interpretation the branches give \(x-1\sim\theta-\pi\) at \(\pi\), so the limit of \(s\) is \(-1-i\) there and \(-1+i\) at \(-\pi\), reversing the printed special values.
The last displacement sentence repeats the same endpoint.
In Ked26 (5.4) at zero the chosen \(w=r-1\) has opposite sign to the quadratic root \(1-r\), already for \(Q=1,n=1,k=0\).
With the radian interpretation \(1+s=-e^{i\theta/2}\sqrt x\) by its square and the initial sign at \(-2\pi\).
In both papers odd multiples of \(\pi\) give negative real values and cannot count zeros of a real part.
The local proof uses all the required half-integer levels.

At \(s=-z\) the summand after multiplication by \((-z)^k\) is \((-z)^{k-j}(z^{2j}+2^j)\) before weighting.
This verifies (5.7) and the discrepancy immediately after it, where \(Q(s)=s,k=1\) gives \(z^2+2\) against the printed \(3z\).
At zero for \(n>k\) the surviving exponent is \(n-k\), so \(Q(s)=s,n=2\) gives \(2\) against the printed \(-2\) on p. 10.
The signs agree for even \(k\).
Remark 5.8 supplies the interior ratio test.
The parity condition in Remark 5.9 is consistent with the triangular power sums, all even at \(X=1\), and the doubled constant.

In Ked24 U002 the common factor \(X-2\) persists by the recurrence and the first product alone gives degree \(2n+1\) and monicity.
Ked26 Lemma 3.10 has a different recurrence and excludes a root common to every term.
Remark 3.12 still needs this restriction, as multiplying the monic sequence of Ked26 U002 by \(X-2\) shows.
For Lemma 3.11(a) the example in Ked26 U002 starting at \(P_0=1,P_1=X+1\) stays monic in degree \(n\).
The signed evaluations \(b_n=(-1)^nP_n(-1)\) start at \(1,0\) and satisfy \(b_n=2b_{n-1}+b_{n-2}>0\) for \(n\ge2\).
The trace is \(-6\), and the unit occurs only once.
The extra interval condition in Remark 3.9 is absent from the general lemma.
No converse from unit status, classification in part (b), irreducibility theorem or abelian variety conclusion is required.

I accept the standard algebra and measure inputs at the stated applications.
I checked the monic-factor proof, the finite-subalgebra argument for transitivity and the strict disk comparison proof, taking the argument principle at statement level.
I checked the resultant, symmetry and root-product statements without a recursive audit of textbook proofs.
The source checks concern the indicated editions and passages only.
I draw no inference about the absence of other corrections.

The construction uses complete integral polynomials and exact divisibility.
C910 v16 concerns rational observations of rank below half the degree of a reciprocal seed.
No inference about the existence of the required integer inputs follows from that comparison.
The exact negation of the v938 mechanism would require some \(\varepsilon_0>0,D_0\) such that at every even \(d\ge20\) above \(D_0\), every admissible integer pair has \(\max(\eta_+,\eta_-)\ge\varepsilon_0\), allowing empty sets of pairs.
Failure of the prescribed common shift does not establish that negation.
Other growing complements and the original simultaneous supply remain open.
Even the stated negation would leave the unrestricted Lehmer problem undecided.
This review makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v945 statement](../../claims/Yin_C_G0345_v945.md#statement) | Basic and additional hypotheses, all four conclusions, fixed and variable quantifiers and the introductory claims. |
| [Finding](#finding) | [v945 sources](../../claims/Yin_C_G0345_v945.md#source) | Both index changes, specialization, cancellation in the rational identities and provenance of the stronger result. |
| [Finding](#finding) | [v945 phase](../../claims/Yin_C_G0345_v945.md#phase) | Half-turn count, open and closed disks, degree zero, endpoint ratios, every level and strict interlacing. |
| [Finding](#finding) | [v945 origin](../../claims/Yin_C_G0345_v945.md#origin) | Equation (2), strict absolute bound for all indices, cancellation at zero and divergence of the reduced degree. |
| [Finding](#finding) | [v945 reflection](../../claims/Yin_C_G0345_v945.md#reflection) | Integral gcd, multiplicities at reflected points, zero, fixed points and both numerical exclusions. |
| [Finding](#finding) | [v945 exterior roots](../../claims/Yin_C_G0345_v945.md#outside) | All locations and signs, simplicity, (1) on both sides, uniformity, strict motion and (3). |
| [Finding](#finding) | [v945 division](../../claims/Yin_C_G0345_v945.md#division) | Equation (4), leading coefficient and degree of the nonzero remainder for every positive shift. |
| [Finding](#finding) | [v945 repetition](../../claims/Yin_C_G0345_v945.md#repetition) | Amplitudes, all indices in both directions, unit polynomial, alternative tower, existence of nonunit factors and minimum degree. |
| [Finding](#finding) | [v945 limits](../../claims/Yin_C_G0345_v945.md#limits) | Unit leading coefficient, both exterior terms, exact equivalence with growing total degree and limits of the exclusion. |
| [Finding](#finding) | [v938 statement](../../claims/Yin_C_G0345_v938.md#statement) | Conditional construction used in part 3 and the measure application. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Disk and trace conventions, order of the resultant and total measure. |
| [Finding](#finding) | [v938 inputs](../../claims/Yin_C_G0345_v938.md#inputs) | Even parameter, signs, division, equality at zero, two exterior roots and (1)–(3) as used here. |
| [Finding](#finding) | [v938 provenance](../../claims/Yin_C_G0345_v938.md#provenance) | Equal indices, disk hypotheses and scope of the source precedent. |
| [Finding](#finding) | [v938 count](../../claims/Yin_C_G0345_v938.md#proof) | Power sums, comparison for A, value at zero, integral division and factorwise winding. |
| [Finding](#finding) | [v938 radial argument](../../claims/Yin_C_G0345_v938.md#radial) | Both orders of the parameters and effect of excluding simultaneous zeros. |
| [Finding](#finding) | [v938 product](../../claims/Yin_C_G0345_v938.md#measure) | Resultant factors, leading coefficient, multiplicities, exterior contributions and endpoint limit. |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Formula (7), integral correction, its sign under reflection and the top term of V. |
| [Finding](#finding) | [v938 supply](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous quantifiers and the scope of the negation. |
| [Finding](#finding) | [v938 decision](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Actual selected proof and review for the unchanged inputs above. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent v938 coverage of these inputs and prior source qualifications only. |
| [Finding](#finding) | [v943 statement](../../claims/Yin_C_G0345_v943.md#statement) | Earlier dichotomy and restriction of nonrepetition to the prescribed construction, for comparison. |
| [Finding](#finding) | [v943 exterior argument](../../claims/Yin_C_G0345_v943.md#outside) | Earlier simultaneous-zero branch for comparison only. |
| [Finding](#finding) | [v943 repetition](../../claims/Yin_C_G0345_v943.md#repetition) | Scope of the old citation and the previous use of the prescribed quotient. |
| [Finding](#finding) | [R1886](Yin_R_G1886_v1.md#finding) | Earlier reflection observation and transitivity source issue, compared after first findings. |
| [Finding](#finding) | [Ked24 editions](../literature/Ked24/readme.md#editions) | Journal and preprint identities, passage numbering and bounds of the recorded search. |
| [Finding](#finding) | [Ked24 U001](../literature/Ked24/Yin_U001.md#ked24-u001) | Real monic inputs and the two disk cases of Lemma 4.1. |
| [Finding](#finding) | [Ked24 angle](../literature/Ked24/Yin_U001.md#angle) | Exponential convention and the limits at both exceptional angles. |
| [Finding](#finding) | [Ked24 phase](../literature/Ked24/Yin_U001.md#phase) | Real-part levels, number of levels and endpoint discrepancy. |
| [Finding](#finding) | [Ked24 U002](../literature/Ked24/Yin_U002.md#ked24-u002) | Persistent nonunit factor, failure of the amplitude inference and scope of the two published qualifications. |
| [Finding](#finding) | [Ked24 journal cover](../../literature/pdf/Ked24.pdf#page=1) | 2024 article identity, DOI and page range. |
| [Finding](#finding) | [Ked24 formulas](../../literature/pdf/Ked24.pdf#page=5) | Journal p. 46, (2.2)–(2.4), trace variable, two presentations and summands. |
| [Finding](#finding) | [Ked24 power sums](../../literature/pdf/Ked24.pdf#page=6) | Journal p. 47, (3.1)–(3.2) and the monic polynomial convention for comparison. |
| [Finding](#finding) | [Ked24 Lemma 4.1](../../literature/pdf/Ked24.pdf#page=7) | Journal pp. 48–49, hypotheses and all nonnegative indices. |
| [Finding](#finding) | [Ked24 winding](../../literature/pdf/Ked24.pdf#page=8) | Journal p. 49, angular branches, (4.2)–(4.3) and claimed displacement. |
| [Finding](#finding) | [Ked24 Lemma 5.1](../../literature/pdf/Ked24.pdf#page=9) | Journal p. 50, (5.2), common zeros and the polynomial used for the unit test. |
| [Finding](#finding) | [Ked24 v3 title](../../literature/pdf/Ked24--arxiv-v3.pdf#page=1) | arXiv 2107.12453v3, 5 August 2022. |
| [Finding](#finding) | [Ked24 v3 algebra](../../literature/pdf/Ked24--arxiv-v3.pdf#page=3) | Preprint p. 3, (2.2)–(2.4) and trace recurrence compared with the journal. |
| [Finding](#finding) | [Ked24 v3 count](../../literature/pdf/Ked24--arxiv-v3.pdf#page=5) | Preprint pp. 5–6, Lemma 4.1, angle and phase levels. |
| [Finding](#finding) | [Ked24 v3 common roots](../../literature/pdf/Ked24--arxiv-v3.pdf#page=6) | Preprint p. 6, end of the count and the hypotheses and inference in Lemma 5.1. |
| [Finding](#finding) | [Ked26 edition](../literature/Ked26/readme.md#edition) | Journal version, cover offset and scope of the reported search. |
| [Finding](#finding) | [Ked26 U001](../literature/Ked26/Yin_U001.md#ked26-u001) | Open-disk statement, definition of the summands and equal indices. |
| [Finding](#finding) | [Ked26 phase](../literature/Ked26/Yin_U001.md#phase) | Square-root sign, angular test and levels in the interlacing argument. |
| [Finding](#finding) | [Ked26 specialization](../literature/Ked26/Yin_U001.md#specialization) | Equation (5.7), failed next formula and its corrected summands. |
| [Finding](#finding) | [Ked26 zero](../literature/Ked26/Yin_U001.md#zero) | Shift exponent, parity and the odd-degree test at index two. |
| [Finding](#finding) | [Ked26 U002](../literature/Ked26/Yin_U002.md#ked26-u002) | Different hypotheses in Lemmas 3.10 and 3.11(a). |
| [Finding](#finding) | [Ked26 unit example](../literature/Ked26/Yin_U002.md#example) | Monic sequence, signed recursion, isolated unit occurrence and trace. |
| [Finding](#finding) | [Ked26 application](../literature/Ked26/Yin_U002.md#use) | Absent interval hypothesis and limits on the general converse. |
| [Finding](#finding) | [Ked26 nonunit example](../literature/Ked26/Yin_U002.md#nonunit) | Multiplication by a common nonunit factor and scope of Remark 3.12. |
| [Finding](#finding) | [Ked26 cover](../../literature/pdf/Ked26.pdf#page=1) | Volume 4, issue 1, title, DOI and publication on 28 September 2026. |
| [Finding](#finding) | [Ked26 recurrence](../../literature/pdf/Ked26.pdf#page=5) | Printed p. 4, (3.1) and characteristic polynomial in (3.3). |
| [Finding](#finding) | [Ked26 ring](../../literature/pdf/Ked26.pdf#page=6) | Printed p. 5, (3.4)–(3.6), localized presentation and footnote 1. |
| [Finding](#finding) | [Ked26 repeated roots](../../literature/pdf/Ked26.pdf#page=7) | Printed p. 6, Remark 3.9, Lemmas 3.10 and 3.11(a), multiplier reasoning and footnote 2. |
| [Finding](#finding) | [Ked26 common zeros](../../literature/pdf/Ked26.pdf#page=8) | Printed p. 7, Remark 3.12 and definition (4.1). |
| [Finding](#finding) | [Ked26 transform](../../literature/pdf/Ked26.pdf#page=9) | Printed p. 8, (4.3), (4.6) and (4.7) including equality of the indices where allowed. |
| [Finding](#finding) | [Ked26 Lemma 5.1](../../literature/pdf/Ked26.pdf#page=10) | Printed p. 9, interlacing convention, (5.2), (5.3) and assumptions on Q. |
| [Finding](#finding) | [Ked26 count](../../literature/pdf/Ked26.pdf#page=11) | Printed pp. 10–11, parenthesis on evaluation at zero, (5.4) and the phase and interlacing steps. |
| [Finding](#finding) | [Ked26 remarks](../../literature/pdf/Ked26.pdf#page=12) | Printed p. 11, Remark 5.6 on shifts and (5.7), next display and Remark 5.8 on the ratio test. |
| [Finding](#finding) | [Ked26 image](../../literature/pdf/Ked26.pdf#page=13) | Printed p. 12, Remark 5.9 on parity for comparison. |
| [Finding](#finding) | [Ked26 reference](../../literature/pdf/Ked26.pdf#page=34) | Printed p. 33, identification of reference [3] with Ked24. |
| [Finding](#finding) | [Mil22 editions](../literature/Mil22/readme.md#editions) | Book pagination and scope of the reference for transitivity. |
| [Finding](#finding) | [Mil22 publication](../../literature/pdf/Mil22.pdf#page=4) | PDF pp. 3–4, title and 2022 Kea Books edition. |
| [Finding](#finding) | [Mil22 earlier locator](../../literature/pdf/Mil22.pdf#page=17) | Printed pp. 7–8, Proposition 1.11 through Aside 1.15 and limits of the old citation. |
| [Finding](#finding) | [Mil22 monic factors](../../literature/pdf/Mil22.pdf#page=18) | Printed p. 8, Proposition 1.14 for the rational gcd, minimal polynomial, cofactor and irreducible factors. |
| [Finding](#finding) | [Mil22 products](../../literature/pdf/Mil22.pdf#page=82) | Printed p. 72, Proposition 4.35(b) over the rational function field with monic first polynomial. |
| [Finding](#finding) | [Mil22 symmetry](../../literature/pdf/Mil22.pdf#page=110) | Printed p. 100, Theorem 5.36 over the integers for the resultant coefficients. |
| [Finding](#finding) | [The26b edition](../../literature/pdf/The26b--algebra-20261002.pdf#page=1) | Commutative Algebra, revision ed88ff78 compiled 14 July 2026. |
| [Finding](#finding) | [The26b generators](../../literature/pdf/The26b--algebra-20261002.pdf#page=76) | Printed pp. 76–77, Definition 36.1 and Lemmas 36.3–36.5 on integral generators and finite algebras. |
| [Finding](#finding) | [The26b tower](../../literature/pdf/The26b--algebra-20261002.pdf#page=77) | Lemmas 36.5 and 36.6, also compared with online Tags 02JJ and 00GN for both ring maps and their composite. |
| [Finding](#finding) | [Sha23 disk statement](../literature/Sha23/Yin_U001.md#rouche-disk) | Holomorphic inputs, strict comparison for A and multiplicities. |
| [Finding](#finding) | [Sha23 edition](../../literature/pdf/Sha23.pdf#page=1) | Princeton MAT330 notes typeset 14 May 2023. |
| [Finding](#finding) | [Sha23 counting](../../literature/pdf/Sha23.pdf#page=81) | Theorem 7.43, orientation and zero multiplicities at statement level. |
| [Finding](#finding) | [Sha23 comparison](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 and homotopy proof on pp. 83–84 for the v938 input. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, leading coefficient and multiplicities. |
| [Finding](#finding) | [Smy08 root product](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, printed p. 322, equation (2) for the full polynomial. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Ked24, Ked26, Mil22, The26b, Sha23 and Smy08 identifications only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective for this review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction and full polynomial criteria for comparison. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common objective without additional family restrictions. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, total logarithmic measure and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the arithmetic data. |
| [Finding](#finding) | [Construction route](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Scope of the integer supply question. |
| [Finding](#finding) | [Prescribed factor](../../strategies/Yin_S_G0019.md#prescribed-factor) | Joint coefficient conditions and recurrence caution as context only. |
| [Finding](#finding) | [C910 v16 hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal seed assumptions for the comparison only. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank and its distinction from complete input recovery. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected review for that comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the original observation restriction only. |
