---
author: Yin
---

# Norms of differences and the conditional factor bounds in C345 v930

<a id="finding"></a>
## The unconditional estimates and the numerical implication hold

At 2026-12-15T06:40 UTC I found the full [statement](../../claims/Yin_C_G0345_v930.md#statement) supported, including the exceptional radical estimate, the union of collision primes and both quantifications of the conditional conclusion.
The assertion \(H_u\) remains a hypothesis.
This review neither establishes a height inequality over varying fields nor decides the unrestricted Lehmer problem.

I was the separate reviewing agent for Yin, outside proof development and repair, with no collaborator dialogue, author defense or prior verdict on the candidate.
Before inspection I verified the working file's SHA-256 as `D7064C3044A752B5BF27399A66891B0B8768194004887E27301713C09D563F4F`, before any assessment append.
I read the assignment and applicable rules, the Task and allocation, the candidate, its mathematical inputs and the source passages before forming my initial findings.
I then consulted the selected dependency reviews and checked the additional source locators below.
The prefix of v928 ending immediately before the blank line preceding its assessment history reproduces the candidate digest in [R1806](Yin_R_G1806_v1.md#finding).
I found no local mathematics erratum.

### Input from the complete integer polynomial

The even slow multiplicities give monic reciprocal products with constant term one and combined degree \(O(n^{34})\).
The difference of the fast degrees is \(2n(n^{59}-1)\), so the delay is positive and integral eventually and \(D\sim2n^{61}\).
Thus every root of the actual parent is a unit.
The proof uses the full minimal polynomial \(Q\), the relation \(Q\mid P_n\) in \(\mathbb Z[z]\), all embeddings of \(k\) and its prime ideals.
The discriminant and norm steps would not follow from the truncated phase averages alone.

I checked the interfaces of v928 through its comparison (1) and used R1806 for the unchanged underlying estimates.
The house bound applies to both signs of the radial logarithm by inversion in the parent.
With \(b\ll n^{-39}\log^2 n\), the square bound for nontorsion units gives \(1/10\le d^2 b^2\), hence \(d\gg n^{39}/\log^2 n\).
The reflected discriminant estimate uses all \(d\) distinct conjugates here and gives the required phase error through frequency \(2n^{22}\).
In v928 (9) the mean of the negative part of \(K^{-1}\log|B(\alpha)/A(\alpha)|\) is \(c_n+O(n^{-3}\log^2 n)\), with \(c_n=1+O(n^{-1/2})\).
In v928 (14)–(15) the retained exceptional term is \(2u_{n/2}h(\alpha)\), with \(2u_{n/2}/D_U=O(1/n)\).
Absorbing it gives \(D_U h(\alpha)=n^{20}(c_n+O(n^{-1}))\), as \(n^{14}/n^{20}=n^{-6}\).
Consequently \(h(\alpha)=\mu/d=(1+O(n^{-1/2}))/(2n^{41})\) uniformly.
Computing the height in \(k\) gives \(h(\beta_i)=2u_i h(\alpha)\) even when the power generates a proper subfield, since each embedding of that subfield has the same number of extensions.
Since \(u_i=n^{60}(1+O(n^{-59}))\) uniformly, the leading term is \(n^{19}\) with the stated relative error for every \(i\).

### Norms and primes

Nontorsion excludes zero differences, equality with one and zeros of all the cyclotomic products evaluated at \(\alpha\).
For \(1\le r\le n^{13}\) the truncation in v928 has frequencies at most \(rn^9\le n^{22}\), zero constant coefficient, absolute coefficient sum \(O(\log n)\) and exponentially small tail.
The radial error divided by the smoothing scale is \(O(rb n^8)=O(n^{-18}\log^2 n)\).
Thus the upper comparison with \(g_r\) and its mean give (4), with the lower bound supplied by the nonzero integer norm.
The factor multiplying \(1-\alpha^{4(j-i)}\) in \(\beta_i-\beta_j\) is \(-\alpha^{2u_i}\), a unit, and \(4(j-i)\le n^{13}\) eventually.

Each root removed in \(H_i\) occurs simply in \(U_i\) and its order divides \(4u_i\) and some slow exponent at most \(n^{13}\).
The indicated product therefore contains \(H_i\) with an integral quotient whose logarithmic norm is nonnegative.
For each fixed \(s>0\) the primewise estimate gives \(\tau(4u_i)\ll_s n^{60s}\) uniformly.
Taking \(s\) arbitrarily small absorbs the logarithm in (4) and proves (5) for every row.

The roots of \(G_i\) avoid \(B\) by simplicity and \(V\) by the different powers of two in the root orders.
The monomial in \(P_n=-z^\ell BV\) at those roots has absolute resultant one.
The complementary factor \(P_n/Q\) has nonzero integer resultant with \(G_i\), giving the divisibility in (6), including for a repeated factor \(Q\).
For \(a=2u_i\), slow exponent \(t\) and \(g=\gcd(a,t)\), the product of the nonzero values of \(|1-z^t|\) over \(z^a=-1\) is \(2^g\) or \((a/g)^g\) according as \(t/g\) is odd or even.
Removing further roots to retain \(G_i\) divides this integer by a positive integer in absolute value.
Since \(g\le t\), the logarithmic cost is \(O(\deg B\log n)\) even in the exceptional row.
For \(t=2v_j\), \(a/g\) is even and \(t/g\) odd, so the product against \(1+z^t\) is \(2^g\), and the retained resultant is a power of two.
The integer \((n-1)u_i-nv_j=2i(n-1)-n(2j+1)\) is a multiple of \(\gcd(u_i,v_j)\) of size \(O(n^2)\).
It vanishes only at \((n/2,(n-2)/2)\) for large even \(n\), since \(n\mid 2i\) and \(i=n\) fails by parity.
Thus off that row the fast logarithm costs \(O(n^3)\).
Dividing both costs by \(d\) and adding (5) gives \(n^{-5+o(1)}\).

In the maximal order, \(dL(y)=\sum_{\mathfrak p}v_{\mathfrak p}(y)\log N\mathfrak p\), so \(0\le R(y)\le L(y)\) for these integral values.
At \(i=n/2\) only the odd part of the norm of \(G_i(\alpha)\) needs the slow resultant bound.
The removed part still satisfies (5), and the distinct primes over two cost \((\log 2)\sum_{\mathfrak p\mid2}f_{\mathfrak p}/d\le\log 2\) by \(\sum e_{\mathfrak p}f_{\mathfrak p}=d\).
The claim makes no small full-norm assertion for this row.
For the specified set omitting that row, differences with zero are units.
The union bound over the remaining pairs costs at most \(n\cdot n^{-5+o(1)}+O(n^2 n^{-8}\log n)=n^{-4+o(1)}\), with no disjointness assumption.

### Source scope and specialization

I checked the local ZY26 and PM26 v1 preprints and the December 11 Ope26l manuscript at the passages below.
ZY26, pp. 2–3 and the proof of Proposition 6.2 on p. 11, uses the normalized finite radical and the conditional choice \(F=E=K,\ b=\varepsilon=1\).
The relative ramification term vanishes, and at fixed length the display allows each \(u>0\) with cost \(C_{n,u}[K:\mathbb Q]^u(1+\delta_K)\) and radical coefficient two.
Here the source length parameter is two, independent of the growing parent index.
For a fixed nonzero binary homogeneous polynomial, substitution of \((-1,1-x)\) gives a nonzero polynomial in \(x\) by dehomogenization, hence only finitely many exceptions.
PM26, Section 3.1, sets that exceptional polynomial to one for triples.
Its (3.1) gives coefficient two at \(\varepsilon=1\) but uses \(f(1+\delta_F)\), a cost with exponent one.
Ope26l, Theorem B, permits dependence on a bound for the absolute degree.
Neither of the latter displays supplies the required small exponent uniformly.

For \(x\ne1\) a unit, the nonzero coordinates of \((x,-1,1-x)\) sum to zero.
Their valuations are \(0,0,v_{\mathfrak p}(1-x)\) with the last nonnegative, so the finite height term vanishes and the radical counts exactly the primes in (3), once each.
Counting each complex embedding separately, the archimedean maximum dominates \(\max(1,|\sigma x|)\).
This proves the stated specialization with the assumed cost.
I checked the attribution of Ope26u through ZY26 [5] and the [Sut26 report](https://math.mit.edu/~drew/abc/) of December 12, entry SharpHigherABC, at revision `0a7d702ba75d`.
PM26 [28] names revision `2c4c41bc28c6`.
I used the two mathematical displays at their own scopes, without assuming identity of the revisions or reviewing the upstream synopsis directly.
No external proof of \(H_u\), Lean audit or code comparison enters this finding.

### The discriminant and the quantifiers

The trace determinant on the power basis is \([\mathcal O_k:\mathbb Z[\alpha]]^2\operatorname{disc} k\).
The squared absolute Vandermonde determinant is at most \(d^d\exp(2(d-1)\mu)\) by the row norms, giving exactly (7).
This polynomial estimate is Mahler's inequality, Mah64, Theorem 1, p. 261, also Smy08 (33).
The candidate supplies the argument locally but omits this attribution.
For the ideal norm identities I checked Sut21c, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for the integral closure of \(\mathbb Z\) in \(k\).
I accepted these statements at that scope without re-auditing the underlying Dedekind domain theory.
They require no monogenicity of the maximal order.

For even \(n>2\), \(1\in I\), and the height of \(\beta_1\) tends uniformly to infinity, avoiding every fixed finite exceptional set.
After subtracting \(2R(1-\beta_1)\), (3) forces \(d^u(1+\delta_k)\gg_u n^{19}\).
For each fixed \(0<\eta<1\), \(d\le D\le n^{62}\) eventually, so choosing \(u=\eta/62\) gives \(1+\delta_k\gg_\eta n^{19-\eta}\).
Both one and \(\log d=O(\log n)\) are negligible at that scale.
Thus (7) gives the claimed lower bound for \(\mu\), and \(d\sim2n^{41}\mu\) gives the one for \(d\).
Summing degrees with multiplicity gives the count \(O_\eta(n^{1+\eta})\).
For larger \(\eta\) a smaller fixed exponent suffices.

On a bounded-measure subsequence, \(d=O(n^{41})\) and (7) gives \(\delta_k=O(\log n)\).
For any one fixed \(0<u<19/41\), the ratio \((h(\beta_1)-2R(1-\beta_1))/(d^u(1+\delta_k))\) then tends to infinity at least as fast as a positive constant times \(n^{19-41u}/\log n\).
This defeats every fixed \(C_u\), with no conclusion at equality.
The exact negation of a bounded selection is that for every \(B_0>0\), all these factors satisfy \(\mu>B_0\) for all sufficiently large even \(n\).
The negation of a shrinking selection requires this for just one \(B_0>0\).
Even the stronger conditional exclusion leaves other integer polynomials and both alternatives of G0001 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v930 statement](../../claims/Yin_C_G0345_v930.md#statement) | All factors, (1)–(2), exceptional row, union, multiplicities and fixed-exponent converse. |
| [Finding](#finding) | [Height hypothesis](../../claims/Yin_C_G0345_v930.md#height-hypothesis) | Exact (3), quantifiers, exceptional polynomial, source comparisons and triple specialization only. |
| [Finding](#finding) | [Small exponents](../../claims/Yin_C_G0345_v930.md#slow) | Heights, estimate (4) and every pair difference. |
| [Finding](#finding) | [Large exponents](../../claims/Yin_C_G0345_v930.md#fast) | All rows of (5)–(6), divisibility, odd part, radical and collision bounds. |
| [Finding](#finding) | [Discriminant and limits](../../claims/Yin_C_G0345_v930.md#application) | Index, (7)–(8), two exponent choices, factor count and bounded subsequences. |
| [Finding](#finding) | [C345 v928 statement](../../claims/Yin_C_G0345_v928.md#statement) | Parent, notation, total measure and uniform height in (1). |
| [Finding](#finding) | [Orbit](../../claims/Yin_C_G0345_v928.md#orbit) | (3)–(6), both radii, actual degree, moments and integral norms. |
| [Finding](#finding) | [Slow transfer](../../claims/Yin_C_G0345_v928.md#transfer) | Pointwise and mean estimates in the proof of (8), range and negative part in (9). |
| [Finding](#finding) | [Fast corrections](../../claims/Yin_C_G0345_v928.md#fast) | Same-root comparison (12)–(14) used in the height estimate. |
| [Finding](#finding) | [Fast resultant](../../claims/Yin_C_G0345_v928.md#resultant) | (15)–(17), exceptional pair, deletion and binomial products with the row limits checked above. |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G0345_v928.md#comparison) | Squeezing the uniform height in (1) only. |
| [Finding](#finding) | [Selected v928 decision](../../claims/Yin_C_G0345_v928.md#decision-factorwise-aligned-profile) | Actual support and review for the estimates used. |
| [Finding](#finding) | [R1806](Yin_R_G1806_v1.md#finding) | Independent coverage of the unchanged v928 argument through the height estimate, including its transitive inputs. |
| [Finding](#finding) | [C345 v901 family](../../claims/Yin_C_G0345_v901.md#construction) | (13)–(14), multiplicities, parity, degree and delay. |
| [Finding](#finding) | [Aligned estimate](../../claims/Yin_C_G0345_v901.md#statement) | Scope of (2) for the unreduced parent. |
| [Finding](#finding) | [Derivative identity](../../claims/Yin_C_G0345_v901.md#identity) | Mean identity (3) at the boundary. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0345_v901.md#centering) | Passage in (6) to the circle for the parent estimate. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0345_v901.md#boundary) | Logarithmic loss used for the parent. |
| [Finding](#finding) | [Profile](../../claims/Yin_C_G0345_v901.md#profile) | Signed quotient, rounding, covariance tail and (16). |
| [Finding](#finding) | [House](../../claims/Yin_C_G0345_v901.md#house) | Interior root argument and inversion. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Earlier independent parent estimates at those interfaces, with the current text checked via v928 and R1806. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | Part A for every nontorsion unit. |
| [Finding](#finding) | [Square bound](../../claims/Yin_C_G0855_v2.md#argument) | Reciprocal constant in SC14–SC15, relying on the reviewed capacity argument. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Actual degree, equal-modulus fibers and the two endpoints through SC20. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | Independent square bound and descent to unrestricted nontorsion units. |
| [Finding](#finding) | [C901 v36](../../claims/Yin_C_G0901_v36.md#arch) | Reflected moment calculation (2) applied in v928 to the complete integral orbit. |
| [Finding](#finding) | [R562 v1093](Yin_R_G0562_v1093.md#finding) | Original Gaussian fiber estimate only. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Probability Fourier coefficients of the circle logarithm. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | Independent radial series normalization. |
| [Finding](#finding) | [C345 v215](../../claims/Yin_C_G0345_v215.md#factors) | Resultant determinant with multiplicity. |
| [Finding](#finding) | [R562 v215](Yin_R_G0562_v215.md#two-grid-quotients) | Independent power-basis determinant check only. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable root formula and natural logarithms. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Embedding weights, actual degree and field independence. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial inequality (33) and its distinct scope from the field discriminant. |
| [Finding](#finding) | [Smy08 v2](../../literature/pdf/Smy08.pdf#page=15) | Section 9.1, (33), printed p. 336. |
| [Finding](#finding) | [Mah64 edition](../literature/Mah64/readme.md) | Facsimile in the 2019 Selecta and original pagination. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1, printed p. 261, with Lemma 1 and (3) on pp. 257–258 for attribution of (7). |
| [Finding](#finding) | [Sut21c scope](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Edition and Dedekind extension conventions only, with the norm statements checked directly. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, principal ideals, multiplicativity, residue degrees and the norm of the extended ideal at two. |
| [Finding](#finding) | [ZY26 conventions](../../literature/pdf/ZY26.pdf#page=2) | Hexagon 2612.01709v1, pp. 2–3, height, finite weights, radical and homogeneous exception. |
| [Finding](#finding) | [ZY26 relative display](../../literature/pdf/ZY26.pdf#page=11) | Proof of Proposition 6.2, fixed length, varying fields and all positive exponents, with references [5] and [8] on p. 12. |
| [Finding](#finding) | [PM26 conventions](../../literature/pdf/PM26.pdf#page=12) | Hexagon 2612.02055v1, Section 3.1, field term, heights and radical. |
| [Finding](#finding) | [PM26 triple](../../literature/pdf/PM26.pdf#page=13) | No exception, (3.1), exponent one, valuation comparison and reference [28] on p. 108. |
| [Finding](#finding) | [Ope26l edition](../literature/Ope26l/readme.md) | December 11 manuscript and source revision. |
| [Finding](#finding) | [Ope26l](../../literature/pdf/Ope26l.pdf#page=2) | Theorem B on moving binary forms, checking only the dependence on the degree bound. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | ZY26, PM26, Ope26l, Ope26u and Sut26, including the synopsis attribution and dated MIT report identified above. |
| [Finding](#finding) | [Decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and scope of the family test. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternatives for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 arithmetic observation requirement. |
| [Finding](#finding) | [Construction](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Individual factors of the aligned parent, for scope only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the rational observation obstruction only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rank restriction compared with the use of the full minimum. |
