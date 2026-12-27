---
author: Yin
---

# Independent review of the carry estimate for permuted products

## Finding

At 2026-12-27T20:21 UTC I found no mathematical gap in the complete [C946 v2 candidate](../../claims/Yin_C_G0946_v2.md#statement) for Sheng Yin.
The reviewed working file has SHA-256 `AA491FDA987C1A08EF08DA45913366A5FFCD3CB33B69FE083F9BB1C62D875456`.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, source units and prior review passages.
I used no development dialogue or author defense.

The general comparison (1), the sufficient condition (2) with \(b_h<2b_1\) and the uniform estimate (3) hold with the stated quantifiers.
In particular, the lower limit for the whole polynomials of C946 v1 is at least \(\log\theta\) as \(k\to\infty\).
This review concerns the intermediate claim at the specified hash and gives no Task verdict.

### Carries and the leading coefficient

The second part of the expansion uses \(I^c\) and contributes at \(N-D+b_{I^c}=N-b_I\) with sign \((-1)^{1+h-|I|}=(-1)^{|I|}\).
For \(s=b_I>0\), coprimality and \(s\le D<N/2\) give \(0<qs-Np_s<N\).
The second power specializes to \(N(1+p_s)-qs\), exactly the complementary residue.
At \(s=0\) the terms are \(1\) and \(z^N\).
Equal sums have equal carries, so combining their signed coefficients preserves both contributions even in the event of complete cancellation.

The full subset alone gives \(s=D\), hence its two distinct \(X\)-powers survive at the extremes \(-g,1+g\) in \(Y\).
Since \(p_s\le g\), equality holds exactly when \(D-s\le D-Ng/q=B\), including the cutoff.
Complementing changes the sign by the fixed factor \((-1)^h\) and gives the leading coefficient \(A(X)=(-1)^h X^{-D}U_B(X)\).
Here \(B\ge0\), so \(U_B(0)=1\) and only finitely many base points can annihilate \(A\).

Reversing the degree \(R=2g+1\) polynomial \(Y^gF(X,Y)\) in \(Y\) gives center value \(A(X)\) and preserves its logarithmic circle mean by inversion.
Thus the centered Jensen formula applies off the exceptional set, including fibers with boundary zeros, and gives a mean at least \(\log|A(X)|\).
The positive part of the logarithm is uniformly bounded and the lower bound is integrable, so the negative part is integrable as well.
Averaging gives \(m_2(F)\ge m(U_B)\) with Haar probability and the total natural logarithm.

### The comparison and its dependence on support

Write \(K\) for the actual number of nonzero Laurent monomials after collection and \(L\) for the sum of their coefficient moduli.
The sums \(0,D\) already give four distinct monomials, and each sum gives at most two, so \(4\le K\le2|\mathcal S|\).
With \(H=q\), phase zero and the given \(N\), a collision would force \(q\) to divide the difference of the two \(Y\)-exponents.
Since \(R<q\), the \(Y\)-exponents agree and then the \(X\)-exponents agree as well.
Parseval and Cauchy–Schwarz therefore give \(\|P_q\|_\infty\ge L/\sqrt K\), also after shifting by \(Y^g\).

I checked the lower comparison in C345 v161 directly.
On a fiber of full degree each exterior root \(y\) contributes its modulus to the Jensen factor and is replaced by \(v=1/\bar y\), while \(v=y\) for interior and boundary roots.
This retains the full leading coefficient in the mean, including any common factor in \(X\).
Given \(z^q=X\), the values of \(Y=z^N\) run uniformly over \(Y^q=X^N\).
For \(0<\rho<1\), multiplying \(1-\rho\bar vY\) over these preimages gives \(1-\rho^q\bar v^q X^N\).
Consequently the regularized mean differs from \(m_2(F)\) by at most \((R/q)\log(1/(1-\rho^q))\).

For each measurably ordered root put \(d=|1-\bar vY|\) on the specialized circle.
When \(d<1/(4R)\), the distance to the actual root is at most \(d/(1-d)\le2d\).
The derivative in \(Y\) of the shifted polynomial on that segment is at most \(RL(1+2d)^{R-1}\le e^{1/2}RL\).
It follows that \(|P_q|/\|P_q\|_\infty\le C R\sqrt K\,d\).
For \(0<t<1/(4R)\) with \(\Pr(d<t)>0\), BS13 Theorem 2.1 applies to this measurable sublevel set over a full period with \(K\) distinct purely imaginary frequencies and exponential prefactor one.
Solving its supremum inequality gives
\[
  \Pr(d<t)\le C_1(C_0R\sqrt K\,t)^\gamma,\qquad \gamma=1/(K-1).
\]
The bound extends to all larger \(t\) by increasing the absolute constant, and null sets require no estimate.

With \(\epsilon=1-\rho\) the increase of a logarithm is at most \(\log(1+\epsilon/d)\).
Integrating the sublevel bound against \(\epsilon\,dt/(t(t+\epsilon))\) costs at most
\[
 C_1(C_0R\sqrt K\,\epsilon)^\gamma
       \bigl(1/\gamma+1/(1-\gamma)\bigr).
\]
This also controls the singularities with multiplicity.
Choosing \(\epsilon=q^{-(K-1)}/(C_0R\sqrt K)\) gives \(O(RK/q)\) after summing over the roots.
Since \(1-\rho^q\ge\epsilon\) and \(R<q\), the regularized mean error is \(O(RK\log(2q)/q)\).
Thus \(m_2(F)-m(P_q)\) has the required upper bound, giving (1) with an absolute constant independent of coefficient sizes and \(X\)-exponents.

### End gaps and Smyth's theorem

Condition (2) includes every subset of size at most \(r\) and excludes every larger one by positivity and the two extremal sums.
The top sum \(W\) is unique and the bottom gap is \(b_1\).
Set \(\delta=b_{h-r+1}-b_{h-r}\).
The exchanged subset contributes at \(W-\delta>W-b_{h-r+1}\), strictly above every sum with fewer than \(r\) members.
All other contributions there have the same sign.
This remains valid for \(r=1\) and \(r=h-1\).
Since \(0<\delta\le b_h-b_1<b_1\), the reflected position \(\delta\) is empty, excluding both signs of reciprocity.

The leading coefficient is \((-1)^r\) and the constant is one.
After a sign change if necessary, the monic integral factorization contains an irreducible factor \(Q\) with \(Q^*\ne\pm Q\), since reversal respects products with nonzero constant terms.
Zero is excluded by the constant term and a root at one would force \(Q=z-1\), which is antireciprocal.
The contrapositive of Smyth's theorem gives \(M(Q)\ge\theta\), including equality.
All other monic factors have nonnegative logarithmic measure, yielding \(m(U_B)\ge\log\theta\) without division by degree.

### Uniformity and boundaries

For all permitted offsets, \(D\le h^5+h^3\), \(b_h\le h^4+h^2<2b_1\) and \(2D<N\) for large \(k\).
The lower bound on \(N\) gives \(q\gg kh^7\) even after the floor, and \(q<N\) gives coprimality since \(N\) is prime.
Writing \(q=N\beta/M-\eta\) with \(0\le\eta<1\) gives for \(j=|I|\)
\[
 \frac{qb_I}{N}-j\beta
   =\frac{\beta}{M}\sum_{i\in I}t_i-\frac{\eta b_I}{N}.
\]
Its magnitude is at most \(\beta h^3/M+D/N=O(k/h^2)=o(1/(h+1))\).
For \(1\le j\le h\), odd \(A\) is invertible modulo \(h+1=2^k\), so the distance of \(j\beta\) to an integer is at least \(1/(h+1)\).
All floors are preserved simultaneously, including \(g=\lfloor A-\beta\rfloor=A-1\).

For complementary size \(m=h-j\), the top carry is equivalent to \(j\beta=A-(m+1)\beta\ge A-1\).
Equivalently \((m+1)A\le h+1\), where equality would force the odd integer \(A>1\) to divide \(2^k\).
The empty original subset has carry zero and fails this inequality.
Hence exactly \(m\le r=\lfloor(h+1)/A\rfloor-1\) occur, with \(1\le r<h\) eventually.
Taking the largest included and smallest excluded sums gives the weak and strict endpoints in (2), respectively.

Each sum is determined by the cardinality and an integer offset sum in \([0,h^3]\), giving \(|\mathcal S|\le(h+1)(h^3+1)\).
Now \(R=4k+1<q\) eventually and \(N<h^{24}\) gives \(\log(2q)=O(k)\).
The error is \(O(k\cdot h^4\cdot k/(kh^7))=O(k/h^3)\) uniformly.
Bounded \(k\) allows only finitely many choices, so no sequence of positive whole measures in this family tends to zero.

For \(qD<N\), every carry is zero and \(U_B=\prod_i(1-X^{b_i})\).
The reflected part specializes to \(-z^{N-qD}\prod_i(1-z^{qb_i})\) by oddness of \(h\), giving the asserted product of measure zero.
This identity includes \(q=1\), while (1) requires strict \(R<q\) throughout.
For \(h=1\) the stated range of \(r\) is empty.
When (1) applies and its error and \(m(P_q)\) both tend to zero, nonnegativity for the nonzero integral \(U_B\) forces \(m(U_B)\to0\).
The inequality alone gives no upper estimate for \(m(P_q)\) from this condition.
The argument supplies no uniform bound for each nontorsion factor and uses no divergence assertion from C946 v1 (16).

### Source evidence and review scope

I found the cited source evidence adequate for these uses.
I accepted the statements at the indicated local units and did not independently audit the original source proofs.
Den09, preprint v1, Section 1, pages 1–2 supplies the normalized integrals and the root formula.
For Hay59 I used the centered formula (1.2) as recorded for the TIFR electronic edition, Part I, Section 1.2, printed pages 1–4, where the proof clarifies the real log modulus.
BS13, author-hosted journal edition, page 556, Theorem 2.1 gives the measurable-set inequality with an absolute constant and exponent \(K-1\).
Smy71, published edition, page 169 gives the strict threshold implication for the monic minimal polynomial.
The coefficient lemma endpoint flagged in its source unit lies outside the main theorem's proof applications.

I checked the selected decisions and the relevant passages of [R562 v159](Yin_R_G0562_v159.md#separated-block-transfer), [R562 v161](Yin_R_G0562_v161.md#residue-progression-measure) and [R2369](Yin_R_G2369_v1.md#finding) for the fiber identity, comparison and construction respectively.
The earlier positivity statement supplies context only.
The comparison uses C345 v161 (1) alone and requires no irreducibility hypothesis on \(P_q\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C946 v2 context](../../claims/Yin_C_G0946_v2.md#origin) | The construction and the role of the leading coefficient were identified. |
| [Finding](#finding) | [C946 v2 statement](../../claims/Yin_C_G0946_v2.md#statement) | I checked the general hypotheses, the sufficient criterion and the uniform whole-polynomial conclusion. |
| [Finding](#finding) | [C946 v2 carries](../../claims/Yin_C_G0946_v2.md#carry) | I checked both branches, collisions, exact width, truncation, Jensen averaging and the lower comparison. |
| [Finding](#finding) | [C946 v2 end gaps](../../claims/Yin_C_G0946_v2.md#ends) | The exchange survives collection and forces a factor to which Smyth applies. |
| [Finding](#finding) | [C946 v2 offsets](../../claims/Yin_C_G0946_v2.md#offsets) | I checked all floors, extremal sums, support size and error uniformly in the stated ranges. |
| [Finding](#finding) | [C946 v2 limits](../../claims/Yin_C_G0946_v2.md#limits) | I checked the zero-carry identity and the direction and scope of the necessary condition. |
| [Finding](#finding) | [C946 v1 statement](../../claims/Yin_C_G0946_v1.md#statement) | Formula (1) fixes the family, prime range, offsets and permutation used in (3). |
| [Finding](#finding) | [C946 v1 groups](../../claims/Yin_C_G0946_v1.md#groups) | I rechecked the complement signs and the simultaneous estimate for the floors. |
| [Finding](#finding) | [C946 v1 limits](../../claims/Yin_C_G0946_v1.md#limits) | Formula (16) identifies the separate integral question. |
| [Finding](#finding) | [C345 v161 statement](../../claims/Yin_C_G0345_v161.md#statement) | The lower comparison in (1) applies at phase zero with the actual term count. |
| [Finding](#finding) | [C345 v161 averaging](../../claims/Yin_C_G0345_v161.md#norm) | I checked noncollision, exceptional fibers and the cyclic product for the regularized mean. |
| [Finding](#finding) | [C345 v161 sublevels](../../claims/Yin_C_G0345_v161.md#layers) | The derivative bound, sublevel exponent and layer integral give the asserted uniform dependence. |
| [Finding](#finding) | [C345 v159 fiber identity](../../claims/Yin_C_G0345_v159.md#series) | The reflected root identity retains the original Jensen factor and its integrable base dependence. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention, integrability and scalar contribution. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula applies to the reversed fiber with nonzero center value and permits boundary zeros. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 applies to the actual imaginary frequencies on a period with no coefficient restriction. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the excluded roots, reversal convention and passage from the product to its logarithm. |
| [Finding](#finding) | [Smy71 U001 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the source qualification and the reduction to an irreducible factor. |
