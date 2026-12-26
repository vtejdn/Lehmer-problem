---
author: Yin
---

# Independent review of the finite cost of a phase on conjugate coordinates

## Finding

At 2026-12-26T20:07 UTC I found **no mathematical gap** in the [statement of C904 v288](../../claims/Yin_C_G0904_v288.md#statement) or its proof through [arbitrary torsion padding](../../claims/Yin_C_G0904_v288.md#unrestricted).
The review covers (1)–(19), the examples and both final assertions.
For the original orbit the proof of the sharp lower limit with torsion uses \(Nh(x)\to0\).
Without that restriction the proof gives a positive lower bound for mixing at a root of \(P\), and a separate counting result on a suitably powered orbit subject to both cost ceilings.
This intermediate review makes no Task decision and gives neither alternative for unrestricted total logarithmic Mahler measure.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a separate isolated context and took no part in development or repair.
I checked the entire 33,530-byte working file `mathematics/claims/Yin_C_G0904_v288.md` at SHA-256 `D80923D9C40578C5D6184D5335D1081C75952A24C87DFFD39A99F77D9D8B46F7`.
The assignment identified v287 as already reviewed, and the candidate names prior reviews of inputs.
I received the fixed object, human requirements, startup facts and review questions without development dialogue or author defenses.
I formed my first findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the relevant input selections, source evidence and earlier findings at their actual uses.

### Records and normalization

At bounded degree the coefficient bounds \(2\binom ji\) at multiplicative measure at most two give finiteness, and the constant two ensures attainment of the positive minimum.
Failure of the gap would therefore force infinitely many strict decreases to zero, with \(d\to\infty\).
Strict decrease rules out a zero root, since deleting it preserves measure.
Any proper factorization would yield a lower-degree positive-measure competitor by additivity and nonnegativity on integer factors.
Below \(\log 2\) both nonzero endpoints have modulus one.
For \(\theta_0>1\) satisfying \(\theta_0^3-\theta_0-1=0\), the strict inequality \(e^\mu<\theta_0\) gives reciprocity by Smy71 since irreducibility and positive measure exclude roots of unity.
For \(E=\mathbb Q(x^n)\) the extensions of any embedding of \(E\) give the same modulus on \(x\).
Thus \(y=\mathrm N_{\mathbb Q(x)/E}x\) satisfies \(m(P)=[E:\mathbb Q(y)]m(y)\), counting each embedding of \(\mathbb Q(y)\) with its extension multiplicity.
A proper drop would give a lower-degree unit with positive total measure at most \(\mu\), contradicting strict decrease even at equality.
Consequently the images of every positive power are distinct, and the only torsion products of two roots come from inverse pairs by applying the quotient test to the inverse of the second root.

For an extension of \(K\), each minimum coefficient order is multiplied by the relative ramification index and the log norm by the residue degree.
The sum of the relative products \(ef\) over a given prime equals the extension degree, also the number of extensions of each complex embedding.
This checks the single division by \(l\), including at ramified primes, with both complex embeddings counted.
For a unit root the finite part of its scalar height vanishes and the mean of \(\log^+|\sigma x|\) is \(\mu/d\).
The product formula cancels common scalars in the total height.
The monic representative fixes the finite part used for the estimates.

Scaling by a maximal coefficient in each factor gives two nonzero reductions with nonzero product, so the finite maxima multiply even when some are below one.
The logarithms of nonzero polynomials are integrable on the probability torus, giving additivity at infinity.
In a normal closure the automorphisms permute all \(l\) embeddings of \(K\) and preserve the absolute height, also when the same conjugate polynomial occurs several times.
The product in (5) is rational, and clearing its rational scalar to primitive integer coefficients leaves finite maxima one.
This proves (5) with the full factor \(l\) for nonnormal fields as well.

### The phase, the first derivative and the finite bound

Writing \(Z=Y-1\), multilinearity in the columns gives zero for every determinant using more than \(r\) perturbation columns by the rank bound.
The image and kernel decomposition gives \(F(0,Y)=(-1)^s\det(\Lambda)Y^r\), so the degree in \(Y\) is exactly \(r\).
For each embedding and \(|Y|=1\) these subspaces are orthogonal, so the right factor is unitary.
If \(h_0\) eigenvalues expand, their product occurs on the diagonal of the \(h_0\)-th exterior power in a triangularizing basis, with algebraic multiplicities.
In the orthonormal exterior basis the unitary factor still has norm one and the diagonal factor has norm the largest product of \(h_0\) diagonal moduli.
This is bounded by the product of all moduli above one, also for \(h_0=0\) or full size.
Jensen in \(T\) gives the nonnegative fiber mean by monicity, allowing boundary zeros.
Integrability permits averaging in \(Y\), then over embeddings, giving the upper bound \(s\mu/d\) in (2).

The unperturbed columns force the matching rows, so the single perturbed column at \(\alpha\) contributes \(-\alpha p_\alpha\prod_{\beta\ne\alpha}(T-\beta)\).
At \(T=\alpha\) only that column contributes.
Its nonzero value in (6) excludes a common zero of the coefficient list, since every common zero lies over \(Y=1\) on \(Q_S=0\).
The leading \(T\)-coefficients of geometric factors are units in \(\overline{\mathbb Q}[Y]\).
Neither variable divides the determinant, and its coprime rows exclude \(T\)-only factors.
Thus a binomial has monic form \(T^a-cY^j\) with both exponents positive.
For \(a>1\) the fiber at one would contain distinct roots with torsion quotient.
For \(a=1\) comparison of derivatives gives \(p_\alpha=j\), and an all-binomial product would require \(r=\sum j\ge s\).

Evaluation and the integer derivative multipliers preserve the local upper bound \(C_{\mathfrak p}(F)\).
For any such nonzero value \(a\), the product formula gives \(-\mathbb E_\sigma\log|\sigma a|=l^{-1}\sum_{\mathfrak p}\log|a|_{\mathfrak p}\le B_f(F)\).
Summing over roots uses \(\prod_\alpha Q'_S(\alpha)=\pm\operatorname{disc}Q_S\) and \(\prod_\alpha\sigma p_\alpha\le(r/s)^s\) at every embedding.
This proves (2) without integrality of the projection or invariance of \(S\).
At full size the result is \(\log(D/r)\), tending to infinity because the C219 v10 bound keeps \(\mu\) positive on every bounded range of \(\max(2,\log D)\).

### Distances and the two sign actions

The norm of a nonzero difference of algebraic integers has absolute value at least one.
For (8), every nontorsion term avoids each proper algebraic subgroup of \(\mathbb G_m\).
The truncated normalized logarithm is continuous even at one and lies between \(-L\) and \(\log 2\).
Adding \(\mathbb E_\sigma\log^+|\sigma z|=h(z)\) to the mean of this test gives an upper bound on the required mean for a unit.
Bilu applies at fixed \(L\) to the full embedding probability.
On the limiting circle the truncations decrease to the integrable logarithm of \(|1-w|\), of mean zero by Jensen.
Monotone convergence applied after subtraction from \(\log 2\) and the norm lower bound prove (8).
For a quotient of two distinct original roots, or of one original root by a torsion point, the height is at most \(2\mu/d\) and the mean log modulus of the denominator is zero.
Selecting a violating pair on a subsequence proves uniformity even for torsion partners of unbounded order.

Some \(p_\alpha\) differs from one by the trace constraint.
It and its complement are strictly positive at every embedding since embeddings preserve nonvanishing.
Both \(L_\alpha p_\alpha\) and \(L_\alpha(1-p_\alpha)\) satisfy (7), the latter by integral subtraction and monicity.
Averaging uses \(p(1-p)\le1/4\) and gives (9) with one copy of each distance.
For the equal-weight pair the determinant is
\[
  (T-a)(T-b)-\tfrac12 Z\big((a+b)T-2ab\big).
\]
The remaining \(r-1\) identity coordinates give integral monic factors \(T-\beta Y\).
Thus doubling suffices at all primes, giving \(B_f\le\log 2\) and proving sharpness over the bounded-size class with \(s=r+1\) along any such sequence.

Averaging \(\log|P'(\sigma\alpha)|\) gives (10) because each root occurs equally often.
In the splitting field simultaneous conjugation preserves each \(c\), independently of the field of the projection.
Power stability makes the compressed classes singletons and the labels inverse pairs.
The measure ceiling one and growing degree give the C345 partition with \(b\to\infty\).
In the even inversion case move the second label by the alternating factor while fixing the first label, then prescribe both signs with spare labels for parity in each affected block.
In the oriented case the supported alternating subgroup fixes both representatives of a fixed label and moves the second representative to at least \(b-1\) positions in its own half, also when the first root lies in the opposite half.
A different block allows all \(b\) labels.
Thus the stabilizer of the actual first root gives at least \(e(b-1)\) terms of the same size for each nonpartner.
Nonnegativity bounds each by \(A/(e(b-1))\).
The inverse partner costs \(o(1)\) once per row, and the full row costs \(A\).
The discriminant counts ordered differences, so division by \(s\) gives (3) without an extra factor of two.

If \(B_f=o(1)\), (9) excludes every bounded-size subsequence.
Then \(\log(s/r)\to\infty\) and \(A\le\log d\) eventually, so (3) gives \(s\gg b/\log d\).
The bound on \(u\) now gives \(\log(s/r)\ge\log d-O(\log\log d)\).
By (3) both \(A\) and \((s-1)A/(e(b-1))\) are at least \(\log(s/r)-o(1)\).
This yields \(s-1\ge(1-o(1))e(b-1)\) and \(D\le(1+o(1))dr/s\), proving (4) for either sign action.

### Repetitions, the first nonzero coefficient and residues

Each compression \(A_\lambda\) is a positive contraction at every embedding.
For \(w\in E_\lambda\), \(\langle w,A_\lambda w\rangle=\|\Pi w\|^2\), giving exactly the stated kernel, including every zero diagonal coordinate.
The sum of these kernels reduces both operators, and its orthogonal complement in the full coordinate space retains the image of \(\Pi\).
The remaining dimension at \(\lambda\) is \(q_\lambda\le r\), unchanged by embeddings.
Monic division by \(C\) descends the quotient to \(K[Y][T]\) since the remainder vanishes under an embedding.
The removed factors have finite maxima one and add \((m_\lambda-q_\lambda)h(\lambda)\) at infinity.
Repeating the exterior estimate with the reduced multiplicities gives (11)–(12), since \(N_P\le rd\) and every torsion entry has height zero.
If \(N=r\), the retained projection is the identity and there is no mixing.

At \(T=\lambda\) the \(q_\lambda\) zero rows must all supply a \(Z\).
At that lowest order every other row forces its diagonal column.
The remaining determinant is \((-\lambda)^{q_\lambda}\) times the product of the positive eigenvalues of \(A_\lambda\).
This product is the indicated coefficient of \(\det(I+zA_\lambda)\) in \(K\), even though the bases may vary with the embedding.
This proves (13), with no factorial, and excludes any common root after division by \(C\).
The block identity \(A_\lambda-A_\lambda^2=BB^*\) gives \(0<\sigma\theta_\lambda<1\) exactly in the active mixed case.
The binomial substitution has integer coefficients, so both \(L_\lambda\theta_\lambda\) and its difference from \(L_\lambda\) obey the local maximum bound.
Applying (7) to both gives (14) with multiplicity \(q_\beta\) on each other eigenvalue and no extra factor \(q_\lambda\) on the distance sum.

For (15) the first-order diagonal cofactors add over equal entries, giving residue \(-\lambda\operatorname{tr}A_\lambda\) even at a multiple root.
The removed factor has zero \(Y\)-derivative.
A mixed root from \(P\) has nontorsion quotient with every other distinct eigenvalue, including each torsion value.
If only binomials occurred through this point, their \(T\)-degrees would all be one, and their multiplicities would total \(q_\lambda\) because all factors are monic in \(T\).
The residue would force \(\operatorname{tr}A_\lambda=\sum j\ge q_\lambda\), whereas mixing makes the trace strictly smaller.
An unmixed active eigenspace instead splits off its \(q_\lambda\) copies of \(T-\lambda Y\).
This argument makes no assertion that a mixed torsion eigenvalue forces a nonbinomial.

As a test take \(\Lambda=\operatorname{diag}(a,a,a,b)\), \(a\ne b\), and project onto \(e_1\) and \((e_2+e_3+i\sqrt2 e_4)/2\).
All embeddings give orthogonal projections.
The kernel inside the eigenspace at \(a\) is spanned by \(e_2-e_3\).
After removing \(T-a\), the determinant is \(T-aY\) times the equal-weight pair above.
At \(T=a\) it equals \(a^2(a-b)Z^2/2\), with zero first derivative and \(\theta_a=1/2\).
The residues of (15) are \(-3a/2\) and \(-b/2\), as required.

### The zero count and the torsion sum

The constant row in \(Y\) is monic of degree \(N\) in \(T\), and the row at \(r\) has nonzero constant term.
After deleting identically zero rows the list has length between two and \(R+1\).
Coprimality in \(K[T]\) persists under embeddings by Bézout and implies Laurent primitivity.
Each circle slice in \(Y\) is therefore nonzero, even if some coefficients vanish there.
AV19 on the actual ordered support bounds the maximum by \(2^r\) times the multiplicative measure, including a one-term slice directly.
The log maximum is continuous on the circle, the bivariate logarithm is integrable, and the finite maxima are identical.
This proves (16).

On any subsequence of bounded finite cost, (16) gives a fixed joint height ceiling \(H_*\).
For list length \(k\) write \(n_*=N(H_*)\) in the notation of v284.
In v287 (6) the support bound \(S_*=n_*^{k-1}\) is bounded and the width bound \(2(k-1)n_*N\) times \(h(x)\) tends to zero under the stated degree hypothesis.
Thus \(b-S_*+1\ge\mathcal B(S_*)\) and the width threshold both hold eventually.
The evaluation minors use the field generated by earlier roots and detect a complex kernel, so a coefficient field containing all roots creates no degree requirement over that field.
The common Laurent multiplier has no pole on the orbit.
A singleton primitive list in (Z) consists of a Laurent unit and has no zeros there.
The all-ones combination is monic and captures every active original root simultaneously.
Each label accounts for at most two distinct roots regardless of multiplicities.
This proves the divergence by contradiction, with \(s h(x)\le\mu\) in (1) and \(Nh(x)\le R\mu\) for repetitions without active torsion.
On the bounded-cost subsequences the count is bounded, so (8) makes the error in (9) tend to zero in the distinct case.
With repetitions and no active torsion the same reasoning applies to (14) at a mixed original root because \(q_\beta\le R\).

Under the degree condition in (17) only the bounded count of active original roots needs (Z).
For torsion, v284 gives a common Laurent multiple because the denominator of a reduced common ratio divides all rows.
The sum of the multiplied rows is nonzero because it is the product of the multiplier and the monic specialization at one.
The presentation bounds the total term count by \(k n_*^{k-1}\).
Each exponent is a sum of \((k-1)n_*\) support differences in \([-N,N]\), giving width \(O(N)\).
The torsion-zero argument of C147 v126 works at one embedding with complex coefficients.
The simultaneous vanishing of the bordered minors gives a bounded union of complete cosets before inclusion–exclusion.
A monomial has none.
Each coset of size \(m\) lies in the zero set, hence \(m\) is at most the width by clearing the least exponent.
In a field containing the entire coset the product of \(\lambda-\zeta\) over it is \(\lambda^m-\xi\).
The unit \(\lambda^m/\xi\) is nontorsion and has height \(m\mu/d=o(1)\), even if \(m\mu\) is large.
Extension invariance and (8) give (18) for every varying coset.
Overlaps and extra torsion zeros are harmless because every \(c\) is nonnegative, the number of cosets is bounded and each retained multiplicity is at most \(R\).
This controls the whole sum in (14) and proves (17).

### Examples and unrestricted padding

For \(m\) copies of \(\alpha\) the diagonal operator is scalar, so the phase splits off one direction and leaves \(m-1\) fixed.
All factors are integral monic binomials and the averaged infinite cost is \(m\mu/d\), equal to \(\mu\) at \(m=d\).
For (19) the squares of the real coordinates are \(1/2\) and \(1/(2n)\) at each embedding and sum to one.
The logarithmic derivative of \(T^n-1\) gives
\[
  \sum_{\zeta^n=1}\frac{\zeta}{T-\zeta}
  =\frac{nT^n}{T^n-1}-n=\frac{n}{T^n-1}.
\]
Rank one leaves exactly the first-order term, yielding (19).
For \(n\ge2\) the \(YT^n\) coefficient is \(-\alpha/2\) and doubling makes all coefficients integral.
Since \(\alpha\) is a unit the finite maximum is exactly \(|2|_{\mathfrak p}^{-1}\) at every prime, hence \(B_f=\log 2\).
Here \(N=n+1\) and \(N_P=1\), with genuine mixing and \(Nh(x)\to0\) at \(n=d\).
Uniform weighting on the torsion block alone gives \(T^n-1-Z=T^n-Y\).
An independent monic block contributes nonnegative finite cost by multiplicativity.
As a cross-check I expanded the pair, its identity extension and the repeated rank-two test by exact determinants, and checked the three copy and torsion identities for sizes two through six using a cyclic shift in the Fourier basis for the torsion entries.

At rank one Jensen in \(Y\) gives exactly the log maximum of the two moduli, with identical finite maxima.
A scalar monomial ratio of the coprime Laurent rows would make both Laurent units and the reduced polynomial a binomial, contrary to (15) at a mixed original root.
Thus v282 and (12) give \(B_f(F_{\rm all})\ge\tfrac12\log\varphi-\mu\), where \(\varphi=(1+\sqrt5)/2\).
For general fixed \(R\) the geometric factor from (15) has at least three terms and involves \(Y\).
The base gcd is one by (13), so v285 applies with \(k=R+1\) regardless of the torsion degree.
Subtracting the bound \(R\mu\) in (12) proves the stated \(\eta_{R+1}-R\mu\) estimate.
This estimate alone does not give the sharp constant of (17).

For the powered assertion I read the replacement of the roots throughout (11) as
\[
  N_P=\sum_{\alpha:\ P(\alpha)=0,\ \alpha^{pj}\in\mathcal L}q_{\alpha^{pj}} .
\]
Power stability preserves distinctness, inverse labels and separation from torsion.
Each powered original root has height \(pj\mu/d\), so the reduced archimedean mean is at most \(N_Ppj\mu/d\).
The assumptions \(N_Ppj\mu/d\le L\) and \(B_f(F_{\rm all})\le H\) therefore give absolute height at most \(H+L\).
In v286 use \(k=R+1\), joint height ceiling \(T_0=H+L+R\log 2\) and weight height \(H_0=0\).
Shorter lists can repeat a row with zero additional weights.
The resulting support and coefficient height bounds in v286 depend only on \(R,H,L\), so the large-degree threshold is fixed along the shrinking sequence.
The prime is chosen for the original orbit at these fixed parameters, before any field, projection, list or positive integer \(j\).
The specialization after removing \(C\) is monic, and every active powered root gives a zero on evaluation at \(z^{pj}\).
The label bound therefore gives at most twice that many distinct powered roots.
Since \(bh(x)=\mu/(2u)\), the prime satisfies \(p\ll_{R,H,L}1+\log^+(u/\mu)\).
Thus \(2Rbph(x)\to0\) by \(t(1+\log(1/t))\to0\) for \(t=\mu/u\to0\).
For a single block we have \(N_P\le 2Rb\), proving the automatic ceiling \(L=1\) at \(j=1\), including arbitrary repetitions and added torsion.
The argument gives no count of this kind at exponent one without the original degree hypothesis, and the full powered measure \(pj\mu\) has no such block normalization.

### Source evidence and review limits

I found adequate source evidence for these uses at the editions and passages bound below.
I used the local source inspections without reopening the external originals or re-auditing their proofs.
The height convention comes from Smy08 and the integer orders from BGH21.
The questioned height sentence in Den09 and the resultant issue in Smy08 play no role.
I used the reviewed fixed results at the indicated interfaces without repeating all their antecedent reviews.

The mathematical bodies through the last prose newline of C933 v35 and C904 v282, v284, v285, v286 and v287 match their respective working digests in the cited findings.
For C934 v9 the current body through that newline has 16,437 bytes, differing from the 15,495-byte candidate of R1943.
I checked the exterior norm argument directly above and used R1943 for its scoped calculation and identification of the forward Weyl inequality.
I make no claim of byte identity for that version or of coverage of its other results.
The plane integrality classification and the Salem discriminant comparison supply no hypotheses for v288.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0904_v288.md#origin) | Question, fixed rank and contrasts with the rotation and Salem arguments. |
| [Finding](#finding) | [Distinct conjugates](../../claims/Yin_C_G0904_v288.md#statement) | Full working hash above, record hypotheses, arbitrary fields, all choices in (1), estimates (2)–(4) and the scope of sharpness. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0904_v288.md#height) | Local maxima, normalization, extension, product formula, primitive norm polynomial and (5). |
| [Finding](#finding) | [Phase and derivative](../../claims/Yin_C_G0904_v288.md#phase) | Degree in the phase, exterior powers, Jensen, (6), geometric factors and the coefficient gcd. |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_G0904_v288.md#finite) | Evaluation at every selected root, (7)–(9), truncation, uniformity and sharpness example. |
| [Finding](#finding) | [Action on pairs](../../claims/Yin_C_G0904_v288.md#blocks) | Stabilizers in both cases, the inverse partner, row sum (10) and the two asymptotic implications. |
| [Finding](#finding) | [Repeated eigenvalues](../../claims/Yin_C_G0904_v288.md#repetitions) | Inactive directions, descent, retained ranks, (11)–(14), local costs and mixing. |
| [Finding](#finding) | [Factors through a root](../../claims/Yin_C_G0904_v288.md#geometry) | Residues in (15), multiplicities, torsion exclusions and the unmixed converse. |
| [Finding](#finding) | [Zero count](../../claims/Yin_C_G0904_v288.md#interface) | Quantifiers, coefficient fields, list length, coprimality, degree and height hypotheses of (Z). |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_G0904_v288.md#corollary) | Nonzero slices, (16), the single specialization, bounded subsequences and distinct active labels. |
| [Finding](#finding) | [Added torsion](../../claims/Yin_C_G0904_v288.md#torsion) | Common multiplier, bounded number of cosets, width, heights and multiplicities in (17)–(18). |
| [Finding](#finding) | [Limits and examples](../../claims/Yin_C_G0904_v288.md#examples) | Repeated copies, (19), pure and separate torsion blocks, the rank-one bound and its exclusions. |
| [Finding](#finding) | [Arbitrary torsion padding](../../claims/Yin_C_G0904_v288.md#unrestricted) | Positive gap at fixed rank, simultaneous prime, powered multiplicities, both ceilings, one block and limits for the unpowered orbit. |
| [Finding](#finding) | [Strict record descent](../../claims/Yin_C_G0933_v35.md#records) | C933 v35 (9), attainment, strict decrease, unit and reciprocal properties and all positive powers. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0219_v10.md#bound) | C219 v10 for a nonzero nontorsion algebraic integer, used only to force D to diverge. |
| [Finding](#finding) | [Discriminant argument](../../claims/Yin_C_G0219_v10.md#overshoot) | Range of the effective lower bound, including bounded discriminant parameter. |
| [Finding](#finding) | [Joint torus height](../../claims/Yin_C_G0904_v279.md#statement) | C904 v279 (1), normalized means and the maximum over the entire coefficient list. |
| [Finding](#finding) | [Laurent heights and supports](../../claims/Yin_C_G0904_v284.md#statement) | C904 v284 (1)–(3), single polynomials and lists over the same field, support differences and uniform constants. |
| [Finding](#finding) | [Local degrees](../../claims/Yin_C_G0904_v275.md#layers) | C904 v275 (16), integer orders and the local embedding multiplicities. |
| [Finding](#finding) | [Plane comparison](../../claims/Yin_C_G0934_v9.md#statement) | C934 v9 rotation and rational integrality setup for comparison only. |
| [Finding](#finding) | [Exterior power](../../claims/Yin_C_G0934_v9.md#plane) | C934 v9 after (7), the singular product bound for a diagonal times a unitary, checked directly. |
| [Finding](#finding) | [Weyl attribution](../../claims/Yin_C_G0934_v9.md#origin) | Identification of the forward inequality in Theorem 1.1 on p. 94, as checked in R1943. |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G0934_v19.md#discriminant) | C934 v19 uses a full-orbit integral numerator, a comparison only. |
| [Finding](#finding) | [Alternating actions](../../claims/Yin_C_G0345_v270.md#statement) | C345 v270 (1) at measure ceiling one and full uncompressed degree. |
| [Finding](#finding) | [Label partition](../../claims/Yin_C_G0345_v270.md#partition) | Block size, uniqueness of the partition and independent alternating factors. |
| [Finding](#finding) | [Sign alternatives](../../claims/Yin_C_G0345_v274.md#statement) | C345 v274 for reciprocal units without distinct conjugates of torsion quotient. |
| [Finding](#finding) | [Supported permutations](../../claims/Yin_C_G0345_v274.md#cycles) | Even sign changes and the action of supported lifts on both inverse halves. |
| [Finding](#finding) | [Orbit conventions](../../claims/Yin_C_G0904_v274.md#orbit) | C904 v274 at (5), identification of labels and within-block placements only. |
| [Finding](#finding) | [Evaluation hypotheses](../../claims/Yin_C_G0904_v287.md#statement) | C904 v287 orbit, inverse labels and joint height (1). |
| [Finding](#finding) | [Evaluation rows](../../claims/Yin_C_G0904_v287.md#rank) | Previous-root field, positive power stability and field independence of the minors. |
| [Finding](#finding) | [Distinct zero labels](../../claims/Yin_C_G0904_v287.md#determinant) | C904 v287 (5), choice of one vanishing root per label for arbitrary complex coefficients. |
| [Finding](#finding) | [Uniform zero count](../../claims/Yin_C_G0904_v287.md#simultaneous) | C904 v287 (6)–(7), multiplier, support and width thresholds, one nonzero combination at a time. |
| [Finding](#finding) | [Simultaneous presentation](../../claims/Yin_C_G0904_v284.md#lists) | Common Laurent multiplier for a coprime list, bounded support size and exponents controlled by the original width. |
| [Finding](#finding) | [Torsion cosets](../../claims/Yin_C_G0147_v126.md#torsion) | C147 v126, exact union for complex coefficients before inclusion–exclusion, including small supports. |
| [Finding](#finding) | [Rank-one minimum](../../claims/Yin_C_G0904_v282.md#statement) | C904 v282 (1)–(2) for a reduced Laurent pair excluding every scalar monomial ratio. |
| [Finding](#finding) | [Sparse projection](../../claims/Yin_C_G0904_v285.md#statement) | C904 v285 (1)–(2) for a geometric factor involving the phase after removing the base gcd. |
| [Finding](#finding) | [Prime and block cost](../../claims/Yin_C_G0904_v286.md#statement) | C904 v286 orbit, simultaneous powers and (3)–(4) at the original degree. |
| [Finding](#finding) | [Placement of rows](../../claims/Yin_C_G0904_v286.md#action) | Coverage of mixed blocks and halves in the same prime selection. |
| [Finding](#finding) | [Minimal singular lists](../../claims/Yin_C_G0904_v286.md#graph) | Connected exponent differences and the uniform count underlying the prime choice. |
| [Finding](#finding) | [Prime choice](../../claims/Yin_C_G0904_v286.md#prime) | One prime for all label sets at each fixed support and width bound. |
| [Finding](#finding) | [Unbounded exponents](../../claims/Yin_C_G0904_v286.md#cut) | Gap argument for units and simultaneous positive multiples of the selected prime. |
| [Finding](#finding) | [Powered specialization](../../claims/Yin_C_G0904_v286.md#lists) | C904 v286 (7) and the final application with bounded projected support, reduced rows and specialization at one. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, Sections 1–4, pp. 322–327, total logarithmic measure divided by the degree for scalar height. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, strict multiplicative threshold used by C933 v35 for reciprocity. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the recorded inspection of pp. 169–175 and the coefficient lemma qualification. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, Section 2, p. 4, absolute ideal norm and integer order on fractional ideals. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, pp. 1–2, Haar probability, logarithmic integrability, Jensen and circle zeros. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Published pp. 465–467, Theorem 1.1 for dimension one, strict small points and bounded continuous tests. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1, p. 2, (1.4)–(1.6), position in the actual nonzero support and multiplicative measure. |
| [Finding](#finding) | [AV19 edition](../literature/AV19/readme.md#edition) | The page reference is to the 29 October 2018 preprint, arXiv v1. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Record section selected with R1890. |
| [Finding](#finding) | [C219 v10 selection](../../claims/Yin_C_G0219_v10.md#decision-simultaneous-twists-and-overshoot) | Discriminant bound and its proof selected with R1463. |
| [Finding](#finding) | [C934 v9 selection](../../claims/Yin_C_G0934_v9.md#decision-integral-plane-rotations) | Selection of the plane section and R1943, subject to the digest distinction above. |
| [Finding](#finding) | [C904 v274 selection](../../claims/Yin_C_G0904_v274.md#decision-height-and-denominator-under-exchange) | Selection includes the orbit section used for the labels. |
| [Finding](#finding) | [C904 v275 selection](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Selection includes the local degree calculation. |
| [Finding](#finding) | [C904 v279 selection](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | Selected statement contains the height definition. |
| [Finding](#finding) | [C345 v270 selection](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Partition and independent actions selected with R562 v270. |
| [Finding](#finding) | [C345 v274 selection](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Sign alternatives and supported lifts selected with R562 v274. |
| [Finding](#finding) | [C904 v287 selection](../../claims/Yin_C_G0904_v287.md#decision-zero-labels-for-one-combination) | The selected argument includes (6) with R2225. |
| [Finding](#finding) | [C904 v284 selection](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | Selection includes the simultaneous presentation with R2221. |
| [Finding](#finding) | [C147 v126 selection](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | Torsion section selected with R1379. |
| [Finding](#finding) | [C904 v282 selection](../../claims/Yin_C_G0904_v282.md#decision-minimum-over-number-fields) | Minimum selected with R2218 and R2219. |
| [Finding](#finding) | [C904 v285 selection](../../claims/Yin_C_G0904_v285.md#decision-absolute-projected-support) | Projection theorem selected with R2222 and R2223. |
| [Finding](#finding) | [C904 v286 selection](../../claims/Yin_C_G0904_v286.md#decision-prime-for-sparse-evaluations) | Selection through the final specialization with R2224. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record reduction, norm descent and power preservation. |
| [Finding](#finding) | [R1463](Yin_R_G1463_v1.md#finding) | Discriminant bound at bounded and growing parameters. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Expanding eigenvalue product, multiplicities and Weyl attribution at the scope stated above. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Partition, block bound and independent alternating factors at fixed measure ceiling. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Double flips, supported lifts, orientations and action outside the chosen block. |
| [Finding](#finding) | [R2225](Yin_R_G2225_v1.md#finding) | Record and block hypotheses, arbitrary coefficient field, minor criterion and uniform count in v287 (6). |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Simultaneous presentation over the same field and common denominator cancellation. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Bounded union of complete torsion cosets for a complex Laurent polynomial. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | Minimum of the joint height outside scalar monomials, including the factor of two. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | Reduced pair normalization, exclusions and lower bound in v282 (2). |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | Field uniformity, geometric factors, base content and subtraction of the archimedean cost. |
| [Finding](#finding) | [R2223](Yin_R_G2223_v1.md#finding) | Projection gap after division by the gcd and treatment of products. |
| [Finding](#finding) | [R2224](Yin_R_G2224_v1.md#finding) | One prime before the polynomial and multiplier, fixed height ceilings, list length, specialization and one-block limit. |
