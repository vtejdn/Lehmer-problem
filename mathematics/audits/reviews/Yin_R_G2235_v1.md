---
author: Yin
---

# Independent review of integral interpolation of conjugate powers

## Finding

At 2026-12-26T20:57 UTC I found no mathematical gap in the entire working [C904 v295](../../claims/Yin_C_G0904_v295.md#statement) for Sheng Yin.
I reviewed all 351 lines of the 21,752-byte file with SHA-256 `27AD18ECF99FEA7A0F71939B4C8EFE1B80FD589D8721192DCB328D89F1E4E111`.
The separation, the signed conclusion for permutations, the large-exponent examples, the assertion about products and the periodic observations hold at their stated scopes.
The interpolation restrictions give necessary conditions and leave compatibility among the surviving choices open.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, the review questions, the original objective and the startup facts from the main agent.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking the relevant selected decisions, source inspection evidence and earlier findings on those inputs.
I used no development dialogue, author defense, other route or concurrent review of this candidate.

### Records and the two different degree arguments

Let \(d=\deg P\) and let \(\mu=m(P)\) be the total natural logarithmic measure.
For monic irreducible \(P\), each root \(a\) has absolute logarithmic height \(h(a)=\mu/d\).
For \(M(P)\le2\) the coefficient bound \(2\binom ji\) in degree \(j\) gives finiteness at each degree bound.
The constant two supplies a competitor, so failure of the unrestricted gap would give infinitely many strict decreases to zero.
Below \(\log 2\) a minimizer at a decrease has leading coefficient of modulus one, has no removable zero root and has nonzero constant coefficient of modulus at most \(e^\mu<2\).
A proper factorization would give a lower-degree positive competitor by additivity.
After the sign choice this gives a monic irreducible unit polynomial, and bounded degree is impossible as \(\mu\to0\).
Smyth's strict threshold applies eventually to its nonzero nontorsion root and gives reciprocity with \(P(0)=1\).
Inversion then has no fixed root.

For \(E=\mathbb Q(a^k)\subseteq K=\mathbb Q(a)\), \(k>0\), the extensions of each embedding of \(E\) have a common modulus on \(a\).
Thus \(\log^+\) of the modulus of their product equals the sum of the individual \(\log^+\) terms.
For \(\gamma=N_{K/E}a\) this gives \([E:\mathbb Q(\gamma)]m(\gamma)=\mu\) because each embedding of \(\mathbb Q(\gamma)\) occurs \([E:\mathbb Q(\gamma)]\) times.
If \(E\ne K\), the unit \(\gamma\) contradicts strict decrease even when its measure equals \(\mu\).
Thus all positive powers have degree \(d\).
A torsion quotient of distinct roots would identify two embeddings on such a power, and a torsion product forces inverse partners by applying this test to the inverse.
In a dependence modulo torsion between distinct labels neither exponent can vanish alone.
Equality of the two heights forces equal absolute exponents, leading to the same excluded quotient or product.

The periodic input uses minimality also among degree-\(d\) competitors.
For \(\beta^r=a\) of relative degree \(e<r\) over \(K\), its norm to \(K\) has \(r\)-th power \(a^e\), hence positive total measure at most \(e\mu/r\) in degree at most \(d\).
This explains the irreducible substitution in C933 v115 used by v116.
Small measure alone would not ensure the record hypotheses.
For instance \(P(X^2)\) has the same measure, loses strictness in degree \(2d\) and has pairs of roots with quotient \(-1\).

### Integral interpolation over extensions

Division by monic \(P\) preserves the ring of algebraic integers in the coefficient extension.
The remainder agrees at all \(d\) distinct roots with the Lagrange sum of degree less than \(d\) in (5), so its coefficients lie in \(L\) and hence in \(\mathcal O_L\).
This works for any initial degree and requires no extension of a Galois action on \(L\).
The expansion of \(1/P\) at infinity starts in degree \(-d\) with integral coefficients, so multiplying by integral \(F_0\) gives integral moments by (5).
In the reverse direction, after multiplication by \(P\), all terms \(t_j X^{-j-1}\) with \(j\ge d\) contribute strictly negative powers.
Taking the polynomial part recovers precisely \(F_0\) over either \(\mathcal O_L\) or \(\mathbb Z\) from the respective first \(d\) moments.
When the moments are rational integers, \(F_0\in\mathbb Z[X]\) transports individual powers under all of \(G\), so transitivity and nontorsion force the same exponent everywhere.
For the algebraic integrality condition a common translation is reversible since \(-(P(X)-1)/X\) represents the inverse of \(X\) modulo \(P\).

### Supported permutations of actual roots

The compression is trivial and each label has exactly two roots.
In C345 v966 the loss \(C_0U=o(\log d)\) puts the ceiling one inside (1) eventually, and (3) gives \(b\to\infty\).
The unique minimal partition is the one used in v270 and v274.
In particular the alternating group on one block fixes the other labels.

For a lift \(h\) of a supported three-cycle, \(h^3\) lies in the sign kernel of exponent at most two.
Thus \(h^4\) induces the original cycle, has order three and fixes both roots of every fixed label.
In the even inversion case the three transport signs multiply to \(+1\).
Composing on the left with flips at the zero or two negative **targets** gives the pure cycle for any choice of representatives.
In the oriented case kernel signs are constant on each block, so two lifts supported over the triple must agree.
The order-three lift preserves each of the two canonical halves since it preserves the block and cannot interchange two halves.
It therefore acts purely for the chosen half and in parallel on its inverse.

For two different labels in one orbit, cycle the source to the target using a third label.
In the even inversion case a wrong output sign is corrected by flipping the target and that third label.
A double flip with one spare label handles inverse partners there.
In the oriented case membership in the same half already specifies the transported sign.
The generators preserve the claimed sets, and these choices connect every ordered distinct pair inside each set with one generator moving at most six roots.
A cycle on a prescribed different label can avoid the input label altogether, even within the same block.

### The logarithmic row and deleted terms

Every nonzero integral difference has nonnegative normalized log norm.
The complete derivative product at \(a\) gives the row sum \(\lambda(P'(a))\).
Each image of \(a\) occurs equally often and the product of all derivatives has absolute value \(|\operatorname{disc}P|\), giving \(A\) with no extra factor of two.

For any chosen distinct pair \(a,c\), \(z=a/c\) is a nontorsion unit of height at most \(2\mu/d\).
Its orbit average of \(\log|1-w|\) equals \(c_P(a,c)\) since \(\lambda(c)=0\).
Every sequence of these ratios is strict in \(\mathbb G_m\) because its proper algebraic subgroups consist of torsion points.
For fixed \(T>0\), the function
\[
  \max\{-T,\log(|1-w|/\max(1,|w|))\}
\]
extended by \(-T\) at one is bounded and continuous on \(\mathbb C^\times\).
Its mean plus \(h(z)\) majorizes the desired average.
Bilu gives the limit for the truncated test first.
Subtracting the test from \(\log 2\) allows monotone convergence on the circle as \(T\to\infty\), where the integrable logarithm of \(|1-w|\) has mean zero.
The norm lower bound and selection of a maximizing pair prove \(\delta_P=o(1)\) uniformly, including the inverse partner.
For every other \(c\), cycles fixing the actual root \(a\) give at least \(b-1\) distinct images of \(c\) with equal summand.
Nonnegativity then gives (7).

The trace matrix changes discriminant by \([\mathcal O_K:\mathbb Z[a]]^2\) from an integral basis to the power basis.
I checked the unconditional bound used from C345 v970.
For signature \((r_1,r_2)\) the body \(\sum |x_i|+2\sum |z_j|\le t\) has volume \(2^{r_1}(\pi/2)^{r_2}t^d/d!\).
For \(0<t<d\) the dilation of this body by \(1/2\) injects modulo the integer lattice, since a nonzero lattice difference would have absolute norm at most \((t/d)^d<1\).
Comparing with covolume \(2^{-r_2}\sqrt{|\operatorname{disc}K|}\) and letting \(t\uparrow d\) gives
\[
 \sqrt{|\operatorname{disc}K|}\ge(\pi/4)^{r_2}d^d/d!.
\]
Since \(\log(\pi/4)<0\) and \(2r_2\le d\), integral comparison for \(\log(d!)\) gives \(A\ge\beta_0-O(\log d/d)\).
The margin \(\beta_0-\log 2=2+\log(\pi/8)>1\) follows from \(\pi\mathrm e>8\).

The coefficient action gives \((gF_0)(c)=g(y_{g^{-1}c})\).
The product of linear factors over \(R\setminus S_g\) divides \(F_0-gF_0\) over \(L\) by distinctness.
Monic division makes the quotient integral without any coprimality assumption on ideals of root differences.
At \(a\in S_g\) the quotient evaluates to a nonzero algebraic integer, which proves (9) and the associated norm lower bound.
For the two distinct unit values \(v,w\), factoring out \(w\) costs zero in \(\lambda\), and \(|1-v/w|\le2\max(1,|v/w|)\) at each embedding costs at most \(\log 2+h(v/w)\).
Subtracting the deleted terms from the row now gives (10).

For bounded \(s_g\) the loss is at most \((s_g-1)\delta_P\) on a nonempty exceptional set.
For growing \(s_g\), at most one deleted term is the inverse partner.
The retained sum is at least
\[
 A\left(1-\frac{s_g-1}{b-1}\right)-\delta_P .
\]
When \(s_g=o(b)\) uniformly the multiplier is eventually positive and tends uniformly to one.
Inserting the lower bound on \(A\) here gives \(\beta_0-o(1)\) without assuming \(s_g\delta_P=o(1)\) or bounding \(A\) above.
Conversely a height at most one at even one exceptional root forces \((s_g-1)/(b-1)\ge 1-(1+\log 2+\delta_P)/A\), with positive limiting lower bound as claimed.
The argument at an exceptional root is unnecessary when \(S_g\) is empty.

### Individual and permuted powers

For \(ga'=a\) as above, all fixed roots agree for individual shifts.
Different shifts at these two roots give an exceptional value by nontorsion and quotient \(a^{k_a-k_{a'}}\).
The height is exactly \(|k_a-k_{a'}|\mu/d\) for either sign since a unit has mean log modulus zero.
Deleting at most five terms proves (2), and the strict margin above one excludes even a difference equal to \(d/\mu\).
No estimate of either exponent separately occurs here.

For a permutation, agreement holds off \(M_g\cup\rho^{-1}(M_g)\), a set of size at most twelve by bijectivity.
The two powers of roots being compared have heights \(|k_a|\mu/d\) and \(|k_{g^{-1}a}|\mu/d\).
Their sum is at most one by (3), so (10) with loss at most \(11\delta_P\) forces agreement for every generator simultaneously.
Thus \(y_{ga}=g(y_a)\).
If the output label differed from the input label, a cycle fixing \(a\) could move \(\rho(a)\) to another label while preserving its \(k_a\)-th power.
This would give a torsion quotient since \(k_a\ne0\).
Bijectivity now makes \(\rho\) either the identity or the swap on each pair, with a common sign \(\epsilon_a\) on its two roots.
Nontorsion turns equivariance into \(\epsilon_{ga}k_{ga}=\epsilon_a k_a\), proving (4) within exactly the indicated orbits.
For example, interchange the two roots of exactly one label and fix all other roots.
Taking \(k_a=\epsilon_a\) everywhere gives \(F=X\) for late records even though that swap fails to commute with a cycle moving its label.

For \(D=|\operatorname{disc}P|>1\), every \(P'(a)\) divides \(D\) by the full derivative product.
All root images are units in the finite quotient by \(D\mathcal O_L\).
Taking \(N\) to be any positive multiple of the least common multiple of their orders makes \(\rho(a)^N-1\) divisible by \(P'(a)\) simultaneously for every permutation.
The remaining factor \(P(X)/(X-a)\) is integral and evaluates to \(P'(a)\) at \(a\) and to zero at the other roots.
This verifies (13) over \(\mathcal O_L\).
With arbitrarily large such \(N\), exchanging roots on different labels gives span zero and violates label preservation outside the absolute range.
Separate multiples work in the same formula for arbitrarily large individual spans, including negative powers by invertibility.
If all exponents vanish, the constant one works for any permutation.

### Signed products

At fixed inputs only rows using one of the at most three moved labels can change.
Counting the six possible moved inputs as well gives \(s_g\le6+3r=o(b)\) uniformly over the generators for the given presentation.
Here \(r\) counts outputs per label, which permits row lengths growing with the degree.
Height subadditivity gives \(h(y_a)\le(\mu/d)\sum_i|n_{ai}|\), and a uniform bound \(1/2\) on output heights suffices for (15).
Under (15) the retained row estimate gives equivariance.

Write \(a=x_i^s\), \(s=\pm1\).
In the even inversion case, for each \(j\ne i\) a double flip of \(j,l\) in the block of \(j\) can avoid \(i\).
The fixed input forces \(x_j^{2n_{aj}}x_l^{2n_{al}}=1\), so both entries vanish by pairwise independence.
The remaining exponent on \(a\) is \(s n_{ai}\), with scalar \(\eta_a\).

In the oriented case each triple in \(B\setminus\{i\}\) gives a relation whose three entries are cyclic differences, since the cycle is pure and fixes \(a\).
The triple misses a label in every block, so C345 v270 forces each difference to vanish.
All entries on \(B\setminus\{i\}\) equal \(q_{aB}\).
Extracting the scalar \(\eta_a\prod_B\beta_B^{q_{aB}}\) leaves exponent \(s(n_{ai}-q_{aB_i})\) on \(a\).
The \(2u\) canonical halves are permuted by \(G\), so each \(\beta_B\) has at most \(2u\) conjugates, and subadditivity gives height at most \(b\mu/d\).
Its degree is at most \(2u<d\), and its total measure is at most \(2ub\mu/d=\mu\).
Strict decrease and Kronecker therefore make this unit torsion.
With at most \(b-2\) used positions per block there is a zero outside \(i\) in every block, so all \(q_{aB}\) vanish.
In both cases every generator fixes the scalar obtained at \(a\), since it fixes signs and in the oriented case preserves each chosen half product.
Transporting that one expression throughout \(C\) gives (16) with the same scalar and integer, even if presentations have whole-block relations.

### Recurrence, trace and prime periods

Each term in \(U_j\) is defined because \(a\) is nontorsion and \(P'(a)\ne0\).
The forward shift acts on \(a^j\) by \(a\), so \(P(S)U=0\) and subtraction gives \(U_{j+n}-U_j=t_j(y)\).
The same recurrence for \(t_j\) propagates integrality forward by monicity and backward by \(P(0)=1\).
The trace of these differences is integral, hence reduction of the rational trace modulo \(\mathbb Z\) gives the asserted point with the forward cyclic shift.

For individual shifts, in the trace of the summand indexed by \(a\) the exponent \(j+k_a\) stays fixed while each root occurs \(|G|/d\) times.
Both denominator factors move with that root.
Summation gives exactly \((|G|/d)\sum_a V_{j+k_a}\).
Galois invariance gives \(V_j\in\mathbb Q\), and the all-ones interpolant gives integral \(n\)-step differences for \(V\) in both directions.
Thus the unweighted trace forgets the assignment of the shifts even without (1).
One shift equal to one among zeros violates (2) inside its nonsingleton orbit eventually, yet those trace differences remain integral.

C933 v136 gives \(p_P(\mu)=o(\mu)\) for shrinking monic inputs in the same cosine normalization as v113 and v116.
For the strict records here and primes with \(\mu\log n/(d\log(2d))\to\infty\), v116 (2) bounds the scaled energy of every nonzero point from below by a diverging minimum, with empty minimum \(+\infty\).
Neither nonvanishing nor an upper bound on the scaled squared distance follows from tracing.
Constructing nonzero points with bounded \(\mu\sum_{j=0}^{n-1}\operatorname{dist}(z_j,\mathbb Z)^2\) at these primes along a subsequence of every shrinking record sequence would contradict divergence if the unrestricted gap failed.

### Input evidence and limits

I checked the selected decisions and the relevant earlier findings on the proof inputs at the scopes given below.
The reviewed byte prefixes match for C933 v35, v116 and v136, C904 v281, v283 and v288, and C345 v970.
The present C345 v966 body differs from the digest in R2187 and R2188.
I checked the current choice before (7) directly against both findings.
The witness \(C_2\) is fixed first, then \(C_1=C_2\) and \(C_0\ge2C_2+1\), and in our range \(\mu<1\) the loss is only \(C_2 l=o(\log d)\) in (6).
This leaves no issue for the stated action or block growth.
I checked the signed actions and the relation argument against the actual v274 and v270 passages.
The norm calculation for power stability is explicit in v35 and independently checked above.
R515 is self-review evidence only.

I found the source evidence adequate for the uses here.
The local inspection of Smy08, arXiv:math/0701397v2, printed pp. 322–327, supports the normalization, circle integral and Kronecker criterion independently of the resultant issue.
I used the recorded source checks of Smy71, published p. 169, for reciprocity and Bil97, published pp. 465–467, Theorem 1.1, for strict small points in dimension one.
I did not reopen the original editions, independently audit their proofs or repeat the full earlier structure and pressure proofs.
The derivative-weight and earlier interpolation comparisons supply context only.
This is a mathematical review of the fixed intermediate argument, with no formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Hypotheses and conclusions](../../claims/Yin_C_G0904_v295.md#statement) | Shrinking strict records, data over the splitting field, arbitrary coefficient extension, uniformity and (1)–(4). |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0904_v295.md#origin) | Distinction from earlier trace and single-value interpolation settings. |
| [Finding](#finding) | [Integral interpolant](../../claims/Yin_C_G0904_v295.md#moments) | Monic division, descent, polynomial part of (5), rational integers and common translation. |
| [Finding](#finding) | [Supported actions](../../claims/Yin_C_G0904_v295.md#actions) | Compression, the two sign actions, actual root support, orbit transitivity and fixed-input cycles. |
| [Finding](#finding) | [Norm comparison](../../claims/Yin_C_G0904_v295.md#norm) | Both parts of (6), (7)–(10), signature, exact losses and uniform deletion for growing exceptional sets. |
| [Finding](#finding) | [Individual shifts](../../claims/Yin_C_G0904_v295.md#shifts) | Exact height after cancellation, at most five losses and the interval endpoint. |
| [Finding](#finding) | [Permuted powers](../../claims/Yin_C_G0904_v295.md#permutation) | The exceptional set in (11), the bound in (12), nonzero exponents, signs and orbitwise transport. |
| [Finding](#finding) | [Exponent restrictions](../../claims/Yin_C_G0904_v295.md#boundary) | Integral construction (13), common large exponents of span zero, separate multiples and the zero case. |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_G0904_v295.md#products) | Column counts, relative heights, both stabilizers, whole-block products, scalars and transport in (14)–(16). |
| [Finding](#finding) | [Periodic motivation](../../claims/Yin_C_G0904_v295.md#periodic) | Forward recurrence, two-sided integrality, trace multiplicity, failure of the converse and exact prime regime. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_G0002_v1.md#contract) | Total natural logarithmic measure on all nonzero integer polynomials, as context only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Minima (9), strict decrease, attainment, reciprocity and all-power degree. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#statement) | Part D only, the relative norm and its degree and measure factors as reproduced in v35. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on monic irreducible minima, printed p. 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and scope of the reciprocity proof inspection. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms, Jensen, embedding weights, height under extension and irreducible zero-measure case. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition, inspected pages and separation from the resultant issue. |
| [Finding](#finding) | [C345 v966 range](../../claims/Yin_C_G0345_v966.md#statement) | Compression, two roots per label, (1)–(3) with ceiling one and growing common block size. |
| [Finding](#finding) | [C345 v966 constants](../../claims/Yin_C_G0345_v966.md#suborbits) | Current order of constants in (6)–(7) and the bounded-measure specialization. |
| [Finding](#finding) | [C345 v966 action](../../claims/Yin_C_G0345_v966.md#product) | Unique partition and independent alternating factors in the label image. |
| [Finding](#finding) | [C345 v966 decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Scope of adoption after the local clarification concerning constants. |
| [Finding](#finding) | [C345 v270 hypotheses](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure, label choice and independence after one omission per block. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Compatibility of the minimal partition and supported alternating actions on labels. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | Uniform configurations, signed invariants and independence of the triples in (14). |
| [Finding](#finding) | [C345 v274 dichotomy](../../claims/Yin_C_G0345_v274.md#statement) | Even sign changes or canonical halves and the least-degree torsion conclusion. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Order-three localization, support and the canonical orientations. |
| [Finding](#finding) | [C345 v274 norms](../../claims/Yin_C_G0345_v274.md#fields) | Orbit of a half, degree and height of its product. |
| [Finding](#finding) | [C904 v281 supported cycles](../../claims/Yin_C_G0904_v281.md#action) | Transport signs on the actual roots and correction by flips at the negative targets. |
| [Finding](#finding) | [C904 v281 height](../../claims/Yin_C_G0904_v281.md#height) | Strict decrease applied to the oriented product. |
| [Finding](#finding) | [C904 v288 uniformity](../../claims/Yin_C_G0904_v288.md#finite) | Truncated test in (8), normalization by the denominator unit and selection of pairs. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1 at fixed dimension one, full orbit weights, strictness and bounded continuous tests. |
| [Finding](#finding) | [Bil97 inspection](../literature/Bil97/Yin_U001.md#bil97-u001) | Published edition and statement-level proof boundary. |
| [Finding](#finding) | [C904 v288 distances](../../claims/Yin_C_G0904_v288.md#blocks) | Row identity (10), stabilizers on actual roots and the inverse exception. |
| [Finding](#finding) | [C904 v283 discriminants](../../claims/Yin_C_G0904_v283.md#powers) | Trace matrix and squared index for the power basis. |
| [Finding](#finding) | [C345 v970 field bound](../../claims/Yin_C_G0345_v970.md#selection) | Unconditional Minkowski estimate and signature dependence only. |
| [Finding](#finding) | [C345 v383 body](../../claims/Yin_C_G0345_v383.md#subfields) | Lattice covolume and volume for the discriminant estimate used in v970. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | Single-frequency pressure at total measure for arbitrary shrinking monic inputs. |
| [Finding](#finding) | [C933 v136 limiting step](../../claims/Yin_C_G0933_v136.md#limits) | Fixed-input length limit and resulting small pressure. |
| [Finding](#finding) | [C933 v136 arithmetic](../../claims/Yin_C_G0933_v136.md#scope) | Removal of the pressure premise for the prime-period conclusion on strict records. |
| [Finding](#finding) | [C933 v116 prime periods](../../claims/Yin_C_G0933_v116.md#statement) | Growth condition (1), forward shift, all nonzero points and empty minimum in (2). |
| [Finding](#finding) | [C933 v116 substitution](../../claims/Yin_C_G0933_v116.md#transport) | Where irreducibility and the pressure identity enter the prime-period input. |
| [Finding](#finding) | [C933 v115 degree test](../../claims/Yin_C_G0933_v115.md#substitution) | Same-degree competitors, irreducible substitution and preserved measure and pressure in (4)–(5). |
| [Finding](#finding) | [C933 v113 normalization](../../claims/Yin_C_G0933_v113.md#statement) | Cosine integral, Haar probability, forward shift and periodic group used by v116. |
| [Finding](#finding) | [C345 v626 comparison](../../claims/Yin_C_G0345_v626.md#conductor) | Power-basis derivative weights and the Salem character formula only. |
| [Finding](#finding) | [C904 v52 comparison](../../claims/Yin_C_G0904_v52.md#isolate) | Supported permutations on rational combinations of powered traces only. |
| [Finding](#finding) | [C904 v281 comparison](../../claims/Yin_C_G0904_v281.md#statement) | Single rational-function value and the relative independence hypothesis only. |
| [Finding](#finding) | [C933 v142 comparison](../../claims/Yin_C_G0933_v142.md#powers) | Order of powers and the derivative weight of the neutral coordinate only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Degree-record reduction in C933 v35, including equality in the lower-degree comparison. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 embedding multiplicity and norm descent only. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | C345 v966 range, dependence of constants and product action. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | C345 v966 numerical margin and exclusion of linked blocks. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Rank argument and the support of a relation modulo torsion. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Supported lifts, canonical halves and descent of the selected product. |
| [Finding](#finding) | [R2217](Yin_R_G2217_v1.md#finding) | C904 v281 sign corrections and strict-record height comparison. |
| [Finding](#finding) | [R2226](Yin_R_G2226_v1.md#finding) | C904 v288 truncation, uniformity, actual-root stabilizers and inverse term. |
| [Finding](#finding) | [R2220](Yin_R_G2220_v1.md#finding) | C904 v283 integral basis versus power-basis discriminant. |
| [Finding](#finding) | [R2194](Yin_R_G2194_v1.md#finding) | C345 v970 signature estimate for arbitrary field discriminant. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | C933 v136 pressure and the strict-record prime implication. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | C933 v136 arithmetic scope, same-degree test and uniform exclusion of bounded scaled energy. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | C933 v116 all-point divergence under the record, pressure and prime assumptions. |
