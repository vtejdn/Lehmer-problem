---
author: Yin
---

# Sharp selection height and lists on three images of rational trace labels

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T07:36 UTC I found [C933 v8](../../claims/Yin_C_G0933_v8.md#statement) supported throughout its stated scope.
The sharp leading term \(w_*/g\) is for selection with failure weight \(o(W_e)\).
Exact selection has the same lower bound, but the upper estimate permits exceptions.
The bound \(\lfloor\theta^{-3}\rfloor\) counts distinct projective functions under either weighting convention.
I found no blocking mathematical defect or unresolved source use.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue or author defenses.
The assignment identified the fixed input, the requested checks and the separate adoption of v6 with R1817.
Before inspection I verified working-file SHA-256 `C5B00C70B9CB7A3B3A7CCEDE9824CC7BDF07B0A7FBA6A19A872C52CA4C9A0652`.
This finding covers lines 1–446 before any decision append.
I read the rules and Task context, examined the statement, proof, necessary mathematics and source passages, and formed my first findings before reading earlier project verdicts.
I then compared the selected dependency decisions, review findings and bindings with the uses below.
There was no local erratum file.

### Objects, degree and information retained

Reciprocity and nontorsion give \(g\) distinct inverse pairs, with one representative of modulus at least one per pair.
For each positive integer \(e\), embeddings give all conjugates of \(\alpha^e\) with equal multiplicity \([\mathbb Q(\alpha):\mathbb Q(\alpha^e)]\), here one.
The full list is closed under inversion and has product one, so both products for \(F_e\) agree and \(m(F_e)=e\mu\).
The recurrence makes \(D_k\) monic of degree \(k\) for \(k\ge1\), giving the integral triangular trace basis with constant element one.
The field of the trace has index at most two in the power field.
Thus its degree is \(g\), and \(Q_e\) is irreducible with the indicated distinct traces.
Equality of two such polynomials would force equality of the two measures and hence of the indices.
Monic division gives \(Q_1\mid Q_e(D_e)\), including after reduction.

An order-\(N\) root has odd residue characteristic and satisfies \(a^{N/2}=-1\), so the nonzero resultant in the statement gives finiteness.
The quadratic of a rational trace has distinct inverse roots and Frobenius fixes or exchanges them, giving exactly the two stated classes.
Each original or merged set has at most \(g\) traces per prime.
The full \(P\) enters these tests.
At the original order, v6 recovers it in the stated monic degree and measure class from any fixed positive weight fraction by testing both roots of each trace quadratic.
For a reciprocal competitor, vanishing at one root implies vanishing at its inverse.
This uses the individual arithmetic labels and the integral class beyond the deficient rational projections in C910 v16.
Recovery from the scalar \(W\) is not asserted.

The polynomial \(R^*\) has constant term the leading coefficient of \(R\).
Extra powers of \(z\) in the common degree lift do not change boundary moduli.
Jensen's formula applies after removing those powers, including at circle zeros.
For a pair, the logarithm of the maximum is bounded above and dominates the integrable logarithm of any nonzero coordinate almost everywhere.
This also handles common zeros and a zero coordinate, retaining the content of each presentation.

### Mergers and the asymptotic scale

Evaluation gives \(V_1M_e=V_e\), with \(M_e\) integral by monic reduction.
Unitriangularity preserves the ordinary Vandermonde determinant, so \(|\det V_1|\ge1\) and \(\det V_e\ne0\).
The row bounds multiply to \((2\sqrt g)^g\exp((g-1)e\mu)\) by the choice of representatives, including when \(g=1\).
Over \(\mathbb F_p\) the first \(s_p\) columns witness independence of the original rows, and their images span dimension \(s_{e,p}\).
The kernel on this row space has dimension \(s_p-s_{e,p}\).
A lifted row change has determinant prime to \(p\), so each lost dimension supplies a factor \(p\) in \(\det M_e\).
Summing their logarithms proves (5) without a simplicity assumption modulo \(p\).

For (1), v6 applies with \(q=2,b=1,k=2\), full degree at two and \(kd/\varphi(N)=4d/N\to0\).
The unit hypothesis follows from the endpoints of \(P\).
The derivative in v6 charges exceptional ideals even at ramified primes, using a Frobenius lift and the unit cofactor of the difference of \(N\)-th powers.
The characteristic polynomial on the successive residue layers counts degrees with multiplicities.
After deleting the derivative divisors, simplicity leaves two degree-one ideals or one degree-two ideal per surviving trace, with equal valuations on the split pair by inversion.
Thus v6 (10) compares \(2W\) with the simple and total ideal weights of v2, with loss at most \(d\log d+4(d-1)\mu=o(\varphi(N)\mu)\).
The factor \(d\) converting v2's normalized ideal weight cancels the division in \(h_{\rm abs}=\mu/d\).

I verified the digests of v6 through line 263 against R1817 and of v2 through line 192 and Ope26u-U001 against R1812.
I reuse their independent coverage of the indicated proofs and the accepted equal-field triple case of relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
For the triple \((x,-1,1-x)\) the exceptional polynomial is one.
Each twist \(x\) is a unit different from one, so precisely the prime ideals dividing \(1-x\) contribute to the normalized radical, each once.
The relative degree is one and the constant is uniform in the varying base field.
For \(\sigma=\kappa/(1+\kappa)\), the field cost in v2 relative to \(\varphi(N)h_{\rm abs}\) is \(O_{\varepsilon,\kappa}(N^{-5\sigma/8+o(1)})\).
The excess cyclotomic degree is negligible, and removing primes over divisors of \(N\) costs at most \(\log N\) in normalized weight.
The limit as \(N\to\infty\) precedes letting \(\varepsilon\) decrease to zero.
No new formal source inspection, proof replay or audit of the external theorem is claimed.
With (1) supplied as a hypothesis the estimates in v8 do not need that external theorem, and (5) and (7) are finite estimates independent of (1).

Voutier gives \(\mu>2/\log^3(3d)\), so shrinking forces \(d\to\infty\).
For fixed \(\kappa,C\), all allowed \(e,j\) are \(O_C(\log^3(3d))\), while \(L\sim N\mu/(2d)\gg d^\kappa/\log^3(3d)\).
Hence \(j=o(g)\), \(L/(j+\ell)\to\infty\) for \(\ell=\log(2d)\), and \(W_e/W=1+O_C(\ell/L)\) uniformly by (5).
The order of \(a^e\) is at least \(N/e>j+h\) eventually, so it divides neither \(j-h\) nor \(j+h\).
Equal traces would require one of these divisibilities since the two powers would agree up to inversion.
For C917 v183 the next dyadic choice \(2j\) violates the window, giving \(M_0/3<j\mu\le2M_0/3\).
Composition of \(D_1,D_2\) with \(D_{j/2}\) gives the same two targets, with possible mergers accounted for by (5).

### Zeros of nonmonic polynomials

For (7), \(Q_e\nmid R\) excludes a common root of \(F_e\) and \(R^*\) by irreducibility.
Primitive factorization over the integers gives a squarefree \(B_0\) with \(m(B_0)+\log c\le m_R\).
Primes dividing \(c\) cost at most \(g\log c\).
At any other prime, removing multiplicities preserves vanishing even if a leading coefficient disappears.
The order condition gives two distinct roots per vanishing trace, disjoint across traces.
The \(2s\le d\) corresponding evaluations annihilate the multiplication image and are independent over the algebraic closure, hence the corank over the prime field is at least \(2s\).
Over \(\mathbb C\), evaluation diagonalizes multiplication modulo the monic \(F_e\) with determinant \(\prod_{F_e(y)=0}B_0(y)\).
This is the resultant for arbitrary leading coefficient of \(B_0\), extending the monic setting of C919 v1 directly.
Thus (8) holds for either splitting type, and suffices for \(B_0=1\).

For \(1\le r=\deg B_0\le 2d\), the reflected-distance comparison is equality before damping for roots on opposite sides of the circle.
On the same side the difference of the squared moduli is \((1-|u_y|^2)(1-|u_z|^2)\ge0\), including boundary cases.
Damping costs at most \(1/(2d)\) per negative logarithm by the stated squared identity.
The series is absolutely convergent at each \(\rho=\exp(-1/d)<1\), so no passage through a singular boundary limit is needed.
In (9) the \(n\) diagonal terms cost at most \(n\ell\).
The \(n(n-1)\) ordered differences supply the full absolute discriminant divided by \(|\operatorname{lc}A|^{2n-2}\), and each radial cost occurs \(2(n-1)\) times.
Both discriminants are nonzero integers, with the linear case equal to one.

The \(dr\) mixed terms instead cost \(r/2\) from damping and give the absolute resultant divided by \(|\operatorname{lc}B_0|^d\).
Using the lower bound on the real inner product gives
\[
 \log|\operatorname{Res}(F_e,B_0)|
 \le d\,m(B_0)+r(1/2+e\mu)
      +O_C\!\left(d\sqrt{\ell(\ell+m(B_0))}\right).
\]
Here (9) bounds the two squared norms by \(O_C(d\ell)\) and \(O(d(\ell+m(B_0)))\).
The multiplier \(1/(2g)=1/d\) in (8) gives coefficient one on \(m(B_0)\), and the linear error after division is \(O_C(1)\).
This proves (7) for arbitrary content and growing \(m_R\), with relative error tending to zero when \(m_R/\ell\to\infty\).

### Sharpness for negligible failure weight

Write \(E\) for the total failure weight.
For \(E=o(W_e)\) each part has a success since \(\eta>0\) is fixed.
A success on the opposite part excludes divisibility of \(R_k=U-D_kV\) by \(Q_e\), including the possibility \(R_k=0\).
Its degree is at most \(g+j\le2g\) eventually and its circle modulus is at most three times the coordinate maximum.
On the heavier side it vanishes on weight at least \(w_*-E\).
If \(H=H_{\rm tr}(U,V)<w_*/g\), then \(H\le L\), and (7) gives
\[
  \frac{gH}{w_*}\ge
  1-O_C\!\left(\frac E{W_e}+\sqrt{\frac{\ell}{L}}+\frac{\ell}{L}\right)
\]
since \(w_*\ge W_e/2\).
The other case already gives (2).

Interpolation at distinct traces and coefficientwise Chinese remaindering give the full index \(\exp(w(J))\) and exact selection with \(V=1\) without a height bound.
At \(q=g-j+1>0\), the number of short vectors is strictly larger than the number of residue tuples even when \(\exp(w(J)/q)\) is integral.
Two colliding vectors give a nonzero difference of length at most \(2q\exp(w(J)/q)\) without assuming smaller-degree surjectivity.
Its degree is below \(g\), so its trace resultant is nonzero.
The same evaluation argument now charges one factor of \(p\) per trace.
The product of the complex evaluation bounds costs at most \(g\log(2q)+(g/q)w(J)+(q-1)e\mu\) in logarithms.
After subtracting \(w(J)\), the extra zero weight divided by \(W_e\) is \(O_C(\ell/L+j/g)\), uniformly in \(J\).

The two polynomials therefore have common zeros of negligible weight on the partition.
Elsewhere the proposed denominator reduces to the nonvanishing summand, producing the required choice on each part.
It cannot vanish identically on the tail.
The degree bound is \(j+q-1=g\), and the height bound \(w_*/q+\log(8q)\) has relative excess \(O_C(j/g+\ell/L)\) over \(w_*/g\).
This verifies the matching constant in (3) whenever the stated partitions exist.

### Lists and the quartic

Fix one simultaneous witnessing presentation per function.
For distinct functions their determinant \(R\ne0\) has degree at most \(2g\) and \(m_{\rm tr}(R)\le2B+\log2\) by the pointwise product bound.
Every common agreement gives a zero, including agreement at infinity, since neither reduced pair there is zero.
The three distinct irreducibles have combined degree \(3g\), so for each pair at least one of them does not divide \(R\).
In that coordinate the common mass is
\[
 O_C\!\left(\frac{1+B+\sqrt{\ell(\ell+B)}}{L}\right)=o(1).
\]
For the original labels the extra weight is bounded by the entire merger loss \(W-W_{e_i}\), even for inconsistent prescriptions in a fiber.
The bound is uniform over candidates, assignments and admissible indices for \(B=o(L)\).
The Cartesian products have mass at least \(\theta^3\) and pairwise intersections of mass \(o(1)\), even if the controlling coordinate varies.
For fixed \(k=\lfloor\theta^{-3}\rfloor+1\), subtracting all pair intersections from \(k\theta^3\) still gives more than one eventually, including at \(\theta=1\).
This proves (4) without independence of residue data or any sharpness assertion for the list size.
The choices \(1,2,4\) satisfy the index bounds, and every fixed nonnegative multiple of \(j\) is \(o(L)\).

For the quartic the conjugate negative value of \(u^2-4\) excludes a square, giving degree four.
Only one conjugate is exterior, with modulus below \(5/2\), so every positive power has an exterior root of multiplicity one and the embedding count forces full degree.
I recomputed all six remainders by \(X^2=X+3\) and doubling, obtaining \((9925797,12931085)\) and resultant \(-54278657=-127\cdot257\cdot1663\).
I verified all integer quotients and residues in the table.
For every prime divisor of a listed modulus the trace equations imply \(y^{64}=-1\) in odd characteristic, hence order 128.
The least possible prime is 127 by Frobenius and each modulus is below \(127^2\), proving primality.
The resultant excludes other primes, the linear slopes are nonzero, and the classes are \(-1,1,-1\) modulo 128.
The determinant bounds \(22470<32639\) and \(1495<1663\) force proportionality in the respective length balls.
Primitivity leaves only the two signs at lengths 214 and 65, also confirmed by direct integer enumeration.
The denominator residues are \(66,56,1103\) and the quotient residues \(81,115,1231\), as required by \(D_2\equiv X+1\bmod Q_1\).
This checks the two linear minima and this exact selector only.

### Scope and source limits

A failure of (2) would require an admissible sequence with negligible failure weight and \(gH/w_*\le1-\delta\) on a subsequence for some fixed \(\delta>0\).
Failure of (3) would require a sequence of allowed partitions and a fixed \(\delta>0\) on a subsequence where every pair has either \(E/W_e\ge\delta\) or \(gH/w_*\ge1+\delta\).
Indeed simultaneous approximation to both thresholds with errors tending to zero is exactly the existence assertion.
Failure of (4) requires at least \(k\) distinct functions simultaneously at arbitrarily large degrees along an admissible sequence, with the three assignments shared by all candidates at each input.
In particular \(w_*/(gj)\to\infty\) excludes selectors of height \(O(j)\), while the lists permit many presentations and changing assignments.

The actual pair \([Q_j:Q_h]\) lifts to \([F_j:F_h]\) with unchanged circle height.
The selection prescription does not model its residue values.
The degree comparison in C147 v215 uses \(n>d+16rbs\) distinct grid nodes, more than the degree of its modified polynomial.
For the separate signed test in C147 v214 fix \(u>0\) and take the first dyadic \(b\) with \(b\mu\ge u\).
Its negation requires one genuine shrinking sequence on which, for every fixed \(W_0\ge1\), the infimum of \(|E_n(wX)|/b\) over nonzero integer rows with \(\sum_e e|c_e|\le W_0\) and dyadic \(n\ge d\) has positive lower limit.
Indeed, a zero lower limit for one cap would allow choices tending to zero on a subsequence.
The selection and list obstructions supply neither that sequence nor the required signed upper estimate.
They decide neither alternative of the unrestricted Task.

I checked the cited identifications and applicability, including the rendered Hun74 and Mah64 passages, and reused the recorded source checks at the scopes below.
The earlier monic distance and determinant arguments alone do not cover the nonmonic extension checked here.
I used established external results at statement scope without a fresh audit of their underlying proofs.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_G0933_v8.md) | Fixed revision, title, opening comparison, attribution and scope through line 446. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v8.md#statement) | All hypotheses, normalization, labels, indices, admissible presentations, (1)–(4) and both weighting conventions. |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_G0933_v8.md#powers) | Full degree, distinct irreducibles, reduction, integral matrices, coranks and both inequalities in (5). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0933_v8.md#scale) | Single-order input, (6), uniform growth, separation and the two choices for the adjacent powers. |
| [Finding](#finding) | [Zeros](../../claims/Yin_C_G0933_v8.md#zeros) | Every case of (7)–(9), collisions, content, multiplicities, leading coefficients and mixed error. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0933_v8.md#lower) | Opposite successes, nondivisibility and the relative error in (2). |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0933_v8.md#construction) | Exact interpolation, smaller box, (10)–(11), common exceptions, degrees and sharp constant in (3). |
| [Finding](#finding) | [Lists](../../claims/Yin_C_G0933_v8.md#lists) | Projective agreement, pair-dependent nondivisor, merger loss, weighted product and rounding in (4). |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0933_v8.md#example) | Degree persistence, order, table, exhaustiveness, two linear minima and exact selection. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v8.md#limits) | Height window, assignments, actual pair, signed test and limitations for G0001. |
| [Finding](#finding) | [Single-order decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selected statement, arguments and R1817 at the uses in v8. |
| [Finding](#finding) | [Unit and exponent](../../claims/Yin_C_G0933_v6.md#statement) | Reciprocal unit, preserved degree at two and derivative loss in (2). |
| [Finding](#finding) | [Single-order labels](../../claims/Yin_C_G0933_v6.md#labels) | Identical rational labels, hypotheses (3), relative asymptotic (4) and introductory reconstruction. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v6.md#inputs) | Arithmetic input and external reliance for (4). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0933_v6.md#collision) | Dyadic specialization, exceptional ideals and discriminant charge through (8). |
| [Finding](#finding) | [Weight comparison](../../claims/Yin_C_G0933_v6.md#count) | Residue layers, split and nonsplit multiplicities, simple weights and loss in (9)–(10). |
| [Finding](#finding) | [Monic comparison](../../claims/Yin_C_G0933_v6.md#overlap) | Two-root recovery for the introductory comparison only. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Independent coverage of v6 through line 263, used for (4) and the monic comparison. |
| [Finding](#finding) | [Primitive divisors](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selected proof, external dependency and R1812 for the ideal-weight theorem. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v2.md#statement) | Equation (1) in the original field with varying unit, degree and height. |
| [Finding](#finding) | [Triple](../../claims/Yin_C_G0933_v2.md#inputs) | Source identification, inequality (3) and uniform constant. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G0933_v2.md#size) | Voutier scale and cyclotomic norm errors in (4)–(5). |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Auxiliary degree, discriminant cost and radical comparison in (6)–(8). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Relative error and order of limits for the prescribed factor. |
| [Finding](#finding) | [Simple ideals](../../claims/Yin_C_G0933_v2.md#simple) | Valuation one, bad primes and exact order in (1). |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0933_v2.md#limits) | Separation exponent and lack of an upper estimate for positive logarithms. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent review of v2 through line 192 and evidence for the accepted external triple. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 and revision of relative Theorem B. |
| [Finding](#finding) | [Ope26u unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Source unit identified by the digest in R1812. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Three terms, trivial exceptional polynomial, degree one over the base and field-uniform constant. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Height domination and one normalized radical contribution per ideal for units. |
| [Finding](#finding) | [External scope](../literature/Ope26u/Yin_U001.md#evidence) | Existing acceptance and limitations of source and verification evidence. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure, leading coefficient and boundary zeros. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), pp. 1–4, centered formula after removing zero roots. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, field extension and multiplicativity. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2, author edition p. 4, strict lower bound for all degrees at least two. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9, (33), leading coefficient and squared Vandermonde convention. |
| [Finding](#finding) | [Finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius and its fixed field, including the quartic prime test. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) | III.2.25, p. 131, coefficientwise lifting for distinct primes in the integers. |
| [Finding](#finding) | [Primitive factors](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–6.13, pp. 162–163, contents, associates and primitive irreducible factors. |
| [Finding](#finding) | [Mah64 edition](../literature/Mah64/readme.md) | Identification and pagination of the facsimile. |
| [Finding](#finding) | [Determinant bound](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 and its use on pp. 257–258, applied to the transpose for row norms. |
| [Finding](#finding) | [Polynomial discriminant](../../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1, p. 261, bound on the derivative loss in v6. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Degrees, integral monic factors and divisor product in v2. |
| [Finding](#finding) | [Decomposition](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 for decomposition, lifts and local degree sums in v6. |
| [Finding](#finding) | [Ideal norm edition](../literature/Sut21c/readme.md) | MIT Lecture 6 and pagination. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11, pp. 4–5, principal ideals and residue degrees. |
| [Finding](#finding) | [Power convention](../../claims/Yin_C_G0911_v1.md#digits) | Full powers, preservation of measure scaling and conditional extraction of reciprocal endpoints. |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0911_v1.md#window) | All-positive-power convention only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the conditional reduction and persistence under powers. |
| [Finding](#finding) | [Power multiplicities](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equal embedding fibers in (1) for the example and the evaluation matrix argument in (2). |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree drop and measure comparison for the existence reduction only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the full power list, index and norm descent, with the embedding argument checked here. |
| [Finding](#finding) | [Survey scope](../literature/Smy08/Yin_U002.md#smy08-u002) | Edition and scope of the nonreciprocal theorem used in the reduction. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reciprocal convention and §5.1, (15), for the small-measure reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and scope of source inspection for the threshold. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Primary theorem, p. 169, strict threshold for the nonzero nontorsion integral endpoint. |
| [Finding](#finding) | [Reciprocal polynomials](../../claims/Yin_C_G0910_v16.md#statement) | Original degree and scope of the projection obstruction. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on reciprocal perturbations and the denominator test. |
| [Finding](#finding) | [Trace basis](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular change of variables, including the constant basis element. |
| [Finding](#finding) | [Subsequent tests](../../claims/Yin_C_G0910_v16.md#filters) | Limit to further functions of the same observations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the trace coordinates and deficient-rank restriction. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Definition for two nonzero polynomials and the role of the given presentation. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent coverage of circle integrability and the pair convention. |
| [Finding](#finding) | [Vandermonde](../../claims/Yin_C_G0917_v80.md#determinant) | Kra99 (2.1), p. 5, and the polynomial identity applicable over residue fields. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Independent identity and source check for Kra99 only. |
| [Finding](#finding) | [Multiplication determinant](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Resultant convention with monic first polynomial, nonmonic second case checked here. |
| [Finding](#finding) | [R1150](Yin_R_G1150_v1.md#finding) | Independent check in the stated monic setting. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0926_v18.md#energy) | Reflected sums, convergent series and inclusion of the diagonal. |
| [Finding](#finding) | [Distances](../../claims/Yin_C_G0926_v18.md#distances) | Damping, normalized distances and ordered products (3)–(4) before adaptation. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Independent monic coverage, with unequal degrees and leading coefficients checked here. |
| [Finding](#finding) | [Adjacent pair](../../claims/Yin_C_G0917_v183.md#pair) | Dyadic choice, full powers, pair-height convention and window for the comparison. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Independent check of the dyadic window and power convention only. |
| [Finding](#finding) | [Row conventions](../../claims/Yin_C_G0147_v214.md#statement) | Signed row weights, grid and logarithmic ratio. |
| [Finding](#finding) | [Genuine tower](../../claims/Yin_C_G0147_v214.md#tower) | First dyadic entry, original polynomial and uncorrected row. |
| [Finding](#finding) | [Signed weights](../../claims/Yin_C_G0147_v214.md#weights) | Meaning of the weighted average in (11). |
| [Finding](#finding) | [Signed identity](../../claims/Yin_C_G0147_v214.md#signed) | Context of the signed comparison only, without using it to prove selection. |
| [Finding](#finding) | [Signed test](../../claims/Yin_C_G0147_v214.md#scope) | Subsequence and bounded-row quantifiers for comparison only. |
| [Finding](#finding) | [R1798](Yin_R_G1798_v1.md#finding) | Independent coverage of that comparison and the negation of the sufficient test. |
| [Finding](#finding) | [Modified values](../../claims/Yin_C_G0147_v215.md#statement) | Parameters of the torsion example used for comparison. |
| [Finding](#finding) | [Grid polynomial](../../claims/Yin_C_G0147_v215.md#signed) | Formula (14) for the degree comparison only. |
| [Finding](#finding) | [Degree restriction](../../claims/Yin_C_G0147_v215.md#degree) | Strict grid threshold and failure of realization at the original degree. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | Independent check of the modified grid polynomial and its degree restriction. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of the cited works and editions at the checked uses. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective, for context only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Normalization and scope of the two alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted polynomial question, without a completion assessment. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation and full arithmetic observation requirement. |
| [Finding](#finding) | [S6](../../strategies/Yin_S_G0006.md#route) | Integral construction context only. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Signed upper estimate context only. |
