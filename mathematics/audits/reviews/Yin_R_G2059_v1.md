---
author: Yin
---

# Independent review of the prescribed value in the convex hull of expanding polynomials

## Finding

At 2026-12-20T19:03 UTC I found the full mathematical argument of [C147 v240](../../claims/Yin_C_G0147_v240.md#statement) supported at its stated scope.
I found no unresolved gap in (1)–(11), the additional restrictions in the limit, the passage to the earlier orders or the comparison on shrinking records.
The prime supply uses the classical formula in Kai22, Theorem 1.2.1, at statement and applicability depth only.
The prime prescribed at the integral point need not be the prime of any constituent.
This is a key-step review and makes no Claim assessment or Task completion decision.

I reviewed for Sheng Yin in a fresh isolated Codex context with no role in proof development or repair.
I checked the 31,824 working bytes through line 544 before any decision append, with SHA-256 `C0503BDFF61BB071450D06026A667A930D389FE063394EFCD907DA3D6ED1129E`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies before consulting dependency decisions, prior review findings and source qualifications.
I then checked the source passages, relationships and bindings for the uses below.
The strategy reference is provenance only and was outside the review inputs.

### Normalization and the lower bound

Irreducibility in characteristic zero gives distinct conjugates, and neither fixed point of inversion can occur.
Reciprocity gives even degree, a unit with inverse in the order, and an interior root paired with an exterior root since the total logarithmic measure is positive.
An expanding polynomial cannot have any common root with \(F\), since that would force divisibility by \(F\).
The monic root product gives the signed field norm and gives \(m_Q=\log|Q(0)|>0\) for the expanding class.
For a prime resultant \(p_Z\), multiplication by \(Z(\alpha)\) on \(O\) has cokernel of order \(p_Z\).
Modulo \(p_Z\) this gives a one-dimensional quotient by \((\bar F,\bar Z)\), hence a linear gcd.
A prime ideal dividing two conjugate values would lie over \(p_Z\) and give two distinct common roots in its residue field by the discriminant restriction, contradicting that gcd.

At price one the expanding degree tails in v229 (2) give the lower bound for the full expanding supremum.
Every such input also satisfies the individual upper bound because its reversal has all roots inside the disk.
This gives the exact \(B_1(F)\), including small degrees, with \(1\le B_1(F)<\infty\) by the degree cost and the competitor \(G=F\).
I checked the role of the degree point in the dual formula and the two exterior circles used for the opposite inequality.
The outer circle compensates for the logarithmic deficit for every nonzero integral polynomial, and both circles avoid the moduli of roots of \(F\).
The compact support set is conjugation invariant with transfinite diameter greater than one, and OS23 v2 gives eventual containment of every conjugate in each fixed neighborhood as well as weak convergence.
Thus both logarithmic averages are legitimate on the chosen bands, with the radial displacement removed before the smoothing and the band parameter enlarged last.
I used R2046 for the unchanged proof of v229, including this realization at statement depth.

For \(X+c\) the strict test holds eventually because \(d>1\), and the branch \(b/\log c\) in the minimum gives a limit of \(b\) at each embedding.
Factoring out \(Q(0)\) bounds \(\log|Q(\alpha_i)|\) by \(m_Q+n_Q\log(1+|\alpha_i|)\).
These give the asserted finite bound and \(\Gamma(F)\ge1\) by \(t\downarrow0\).
For a common \(N,C\) the strict prime inequality puts every constituent in \(\mathcal Q\), and both branches of its minimum equal \(1/(N+d\log C)\) at the indicated \(t\).
Evaluation is real linear, so the triangle inequality passes the coordinate bounds to the hull.
The positive unit has norm one and the evaluations are nonzero, giving \(S\le (N+d\log C)\Gamma(F)\) even with the extra restrictions.

### Uniform prime supply

The two unit arguments use full orders, first \(\mathcal O_K\) and later \(\mathbb Z[\alpha]\).
In Conrad's logarithmic coordinates a complex pair contributes twice the logarithm of its modulus.
Splitting that entry into two equal entries identifies the weighted hyperplane with the conjugate-compatible lists of sum zero.
The sign and reduction kernels have finite index, so rounding in a lattice basis still gives bounded coordinate errors.
For the first application the target has sum \(d\log D-\sum_i\log r_i=0\).
The balanced points have a common compact enclosure separated from every coordinate zero and contained in the prescribed real orthant, with no restriction on complex arguments.

For each unit direction the largest absolute coordinate is at least \(1/\sqrt d\).
A choice in the corresponding signed box gives projection at least \(3\delta/(4\sqrt d)\) relative to the common reference point \(v_0\).
For an omitted point of the smaller ball, its difference from a nearest point of the finite hull would give a direction in which all hull projections are strictly below the omitted point's projection, at most \(\delta/(2\sqrt d)\).
This proves containment for every selection.
Shrinking the boxes to bound the modulus ratios preserves open positive volume, and compactness reduces the application to finitely many fixed boxes.

I checked the retained Kai preprint arXiv:2209.11816v3, including (1.2)–(1.3) and the element, size and volume conventions.
For a common ambient size \(X=cD\) with \(c\) strictly above the fixed coordinate bounds, each \(DU\) is open and convex with volume \(D^d\operatorname{vol}(U)\).
The ideal \(m_0\mathcal O_K\) has fixed norm \(m_0^d<(\log X)^2\) eventually and the class of \(-1\) is invertible.
The positive main coefficient and error \(o(X^d)\) give a lower bound of order \(D^d\) for the weighted sum over elements, counting associates.
Each weight is \(d\log D+O(1)\).
This use needs the distribution in boxes even after the unit balancing.
I accept (1.3) for this use without auditing its proof.
The norm twists in the objection to Theorem 2.3.2 and the dependence on lifts in the valuation coordinates concern the broader source argument.
Neither that character estimate nor the derivation of Theorem 3.1.1 is needed as a premise here.
I used no estimate in varying fields, growing moduli or unequal ambient scales.

Two generators of a given prime ideal in one box differ by a unit with all moduli at most two, a finite set by discreteness of the maximal order lattice in a bounded closed region.
Over each rational prime there are at most \(d\) prime ideals and their norms are \(p^f\).
The degree sum also follows by taking norms of the prime factorization of \(p\mathcal O_K\), without a residue-field action by arbitrary lifts on higher prime-power quotients.
Hence \(f\ge2\) costs \(O(D^{d/2})\) elements, and removing the discriminant divisors and any one further prime costs \(O_F(1)\), uniformly even for a moving exclusion.
Both losses are negligible against \(D^d/\log D\).
The real signs give positive norm, and the multiplication matrix reduces to \(-I_d\), giving norm \(1\bmod m_0\).
Scaling back and applying \(\tau^{-1}\) transports the hull exactly and gives the required individual moduli.
This inverse unit preserves the signs, norm and residue, and \(j_0\mathcal O_K\subset O\) places the resulting elements in \(-1+4O\).
This verifies (5) with uniform constants.

### Simultaneous realization and the coordinate formula

Nearest choices in the two progressions in (6) have bounded errors, with the degree error bounded in terms of \(F\).
Even \(k=\gamma T+O(1)\) keeps \(Q(0)^k\) positive also for a negative constant term.
Strict inequality in both branches of \(\lambda_Q(t)\) leaves positive linear growth of \(\log L\) and \(N-nk\).
The excess of \(\sum_i a_i\) over \(b\) is \((d-1)(b-\gamma m_Q)+\gamma(R(Q)-m_Q)>0\), and for the constant choice it is \((d-1)b>0\).
Thus the product of the radii grows faster than \(C\) even if some individual radii shrink.
The prime norms in (5) eventually exceed \(C\).

The \(d+1\) nodes including zero are distinct.
The normalized data have bounded logarithms with conjugate choices of argument, including arguments \(\pi\) and \(-\pi\) at negative values on a nonreal pair.
At real nodes positivity follows from the even exponent and the signs of the prime element.
The interpolation bound is uniform because \(m|e^{w/m}-1|\le |w|e^{|w|}\) and the basis is fixed.
Taking \(m>2A_0\) gives the exact powers \(e^w\) at the nodes and the disk lower bound \(2^{-m}\).
The last summand of \(V\) alone supplies degree \(N\), vanishes at all prescribed nodes and after division by \(Q^k\) has disk supremum at most \(\ell(F)\), the sum of the absolute coefficients of \(F\).
The resulting lower bound is a positive multiple of \(L\) for large \(T\).

Since \(\alpha^N+C\equiv3\bmod4O\) and \(\alpha\) is a unit, the power basis supplies \(U\) of degree below \(d\) for \(V_0\).
Removing \(XF\) from the difference divided by four leaves degree at most \(N-d-2\).
For the nonconstant choice, reduction modulo \(Q\) and cancellation work successively over the reals because \(Q^*\) is invertible modulo \(Q\).
The first \(n\) shifts give \(n(k+1)\) independent vectors of degrees below \(n(k+1)\).
Shifts through \(l-n\) fill degrees through \(nk+l-1=N-d-2\).
A real representation suffices even with redundant vectors.
The reversal quotient has modulus at most one throughout the closed disk by conjugate pairing and the stated squared-distance inequality.
After division by \(Q^k\), rounding therefore costs at most \(2\ell(F)\) per vector, hence \(O(T^2)=o(L)\).
For \(Q=1\) the monomial basis gives the same conclusion with \(L=C\), proving (8).
The factor \(4XF\) and the upper degree bound preserve every prescribed equality and residue.
Monicity, even lower coefficients and constant \(2\bmod4\) give Eisenstein irreducibility.
Together with the signed norm this proves membership in \(\mathcal P_{N,C}\).

The upper estimate in (3) uses \(\lambda_Q(t)m_Q\le b\).
For the reverse estimate the positive vector of radii is admissible in (5) and every selected constituent has the simultaneous rates in (7).
For those constituents \(T\lambda_Z(t)\to1\), so each \(a_i\le g_i(t)\) even for negative rates.
The constant choice realizes \(b\) in the limit, and positive excesses approach the required endpoints by increasing \(\gamma\) only after taking the limit for fixed data.
No common optimizing \(Q\) for different embeddings is required.

### Integrality of the convex combination and the limit

For fixed \(t,\epsilon\) the list is finite with \(b\le A_i\le g_i(t)\) and \(0\le\sum_i g_i(t)-H\le d\epsilon\).
Its maxima agree on conjugate pairs and \(H\ge db>b\), so \(T=S/H\to\infty\) and \(C<e^S\) eventually.
Now \(TH=S\) makes the second logarithmic target have sum zero.
The sign and residue kernel in the order \(O\) gives \(\eta=z\varepsilon\) with \(|\sigma_i\eta|\asymp e^{TA_i}\asymp\sum_h r_{hi}\), uniformly in the initial shape of \(z\).
The positive coordinate factors in \(y_h\) respect conjugation and have average one at each embedding.
Thus the points average exactly to \(\eta\) and satisfy the required two-sided bounds with common constants for the fixed list.
The auxiliary points need only lie in \(K_{\mathbb R}\).
The same \(N,C\) work for every list entry, and the same rational prime can be excluded throughout.

The second representative \(V_0\) exists since \(\eta\equiv3\bmod4O\).
Monicity gives \(\deg(B-V_0)\le N-1\), and agreement at zero and all roots of \(F\) makes the difference divisible by \(XF\), giving precisely the stated range of \(u_j\).
Rounding produces an integral \(W\) in the required residue class with evaluation \(\eta\).
The component with index zero has weight \(1/J\), so translating it by \(J(W-B)\) changes the average to \(W\).
For each of its constituents the product of the coordinate weights has exactly the required means and finite support, including the singleton cases.
Each integer shift has size at most \(J/2+1\) per coordinate, so the perturbation on the disk costs at most \(4\ell(F)(N-d-1)(J/2+1)=o(C)\).
The uniform lower bound (8) applies to each constituent before the shift.
All shifted vertices remain expanding and Eisenstein, with unchanged evaluation and prime resultant.
This proves actual finite convex membership, including the exclusion, without assuming that evaluating to an algebraic integer implies integral coefficients.

For this fixed list the common price is \(T+O_F(1)\), giving \(\limsup_{S\to\infty}W_{\mathrm{conv}}(z)/S\le1/H\) for every allowed sequence.
Letting \(\epsilon\downarrow0\) for each fixed \(t\) and taking the infimum of the resulting reciprocals gives \(1/\Gamma(F)\).
The earlier lower bound applies to each restricted infimum as well.
The domain is unbounded already on positive integers \(3\bmod4\), and (5) with all radii equal and growing gives unbounded prime norms.
This verifies the quantifiers of (2) without uniformity in \(F,M,t\) or the list.

### The two estimates in the window

For \(d\ge1600\), \(r=\sqrt d\ge40\) and each failure of (9) contributes more than \(1/(5r)\) to the sum of absolute logarithms.
Indeed \(\log(1+1/(4r))\ge1/(4r+1)\) and the inward loss is larger.
The sum is \(2m(F)<4\), so fewer than \(20r\le d/2\) nodes fail.
At a retained node \(0<1-u|\alpha_i|\le5/(4r)\), giving the claimed lower bound for the aligned fraction, and the other fraction has positive real part.
The paired series has real coefficients, with each geometric majorant at \(R_2\) bounded by \(4r\).
Since \(4r+2\le5r\), the logarithm of the tail bound at \(R_1\) is at most \((1+8r)L-n/(5r)\le(1-12r)L\).
This handles the whole unit disk and the chosen node.

Each excluded set for the real shift has length at most \(2e^{L/2}\), so all nodes can be protected with \(F\) fixed.
The monic term vanishes at every node and costs at most \(\ell(F)\) on the disk.
Rounding the quotient and remainder after removing \(X^n+2\) costs \(O_F(n)\) there and only \(O_F(1)\) at each node, since the quotient error is multiplied by \(F\).
The positive disk margin survives, as do the degree and Eisenstein residue.
At zero the leading size is \(e^{3L}\), at every node the lower bound is \(e^{L/2}-O_F(1)\), and at the selected node the growth of \(f\) dominates the shift and errors.
Thus \(m_Q=3L+o(1)\), \(R(Q)>m_Q\) eventually and the selected logarithm is at least \(rL/2\).
At \(t=1/2\), \(L\lambda_Q(t)\to1/(200d)\), yielding \(1/(400r)\) per good node and \(\sqrt d/800\) after summing.
The remaining coordinates are nonnegative by the baseline bound, which also suffices for \(d<1600\).

For (10) the reflected roots of \(Q\) are strictly interior, justifying absolute convergence.
Clearing the denominators in the product of \(|1-u_\gamma\overline{u_{\gamma'}}|\) contributes \(2nm_Q\) in logarithms, and conjugation permutes the factors of the numerator into the absolute resultant with \(Q^*\).
This integer is nonzero by disjoint root moduli.
In v225 (21) the estimate applies to \(F\) itself, independently of the exclusion in the later test.
At \(s^2\) the ordered off-diagonal damping costs \(-d(d-1)\log s=d-1\), the radial term is below \(4(d-1)\), and the discriminant term is nonpositive.
The diagonal bound \(1-s^2\ge1/(2d)\) now gives (11), including roots on the circle.

The reflected distance comparison is equality across the circle, and on the same side the difference of the squared moduli is \((1-|u_\beta|^2)(1-|u_\gamma|^2)\ge0\).
The second comparison costs \(-dn\log s/2=n/2\), and the two radial factors contribute \(nm(F)+dm_Q\).
The series at \(s\) is absolutely convergent and Cauchy–Schwarz places \(s^{2h}\) on the \(F\) sum.
The linear part is bounded by \((5/2)(n+dm_Q)\) and \(2\sqrt{dnm_Q}\le n+dm_Q\) gives the square root in (4) after division.
Taking the expanding supremum preserves the bound.

### Orders, comparison and limits of reliance

For shrinking strict minima the coefficient bound at multiplicative measure at most two gives finiteness at each bounded degree.
Strict decrease eventually forces irreducible units by removing content, zero roots and unnecessary factors, and Smyth's strict threshold gives reciprocity before powering.
A proper power subfield would give a lower-degree unit by relative norm with positive total measure no greater than the record, since all lifts of each embedding have equal moduli there.
This contradicts strict decrease even at equality.
Consequently the degree and field are preserved and the first dyadic crossing has \(m(F)=2^j\mu\in[1,2)\) for original measure \(\mu\), with \(j\to\infty\) along a shrinking sequence.

In the stated regime \(x_h^{q_h}=\alpha\) gives the order inclusions.
Both \(\varepsilon\) and its inverse persist, so the evaluated ideal extends to \(zO_h\) and the signed resultant is \(p\).
Multiplication by \(z\) on each full power basis has the same determinant \(p\), so the unital quotient of prime size is a field.
The map \(v+zO_l\mapsto v+zO_h\) is well defined by ideal inclusion and injective since it is unital between fields.
Equal sizes give surjectivity and zero kernel gives \(O_l\cap zO_h=zO_l\).
This uses the prime norm in addition to equality of indices.
Substitution carries the very same weights to each level, preserves strict exteriority and the Eisenstein residue, and evaluates each constituent to its original element.
The integral matrix expressing the later power basis in the earlier one has nonzero determinant and squaring the two Vandermonde determinants gives the stated discriminant divisibility.
Only the degree term changes in the price, from \(N\) to \(q_hN\).

The genuine prescription is v236 (3)–(4) with \(p_0=2,\lambda=1\), including the sign and unit conditions.
The progression gives a supply of prime instances, while the general generator limit does not require the norm to be prime.
Taking the two limits for fixed \(F\) first gives the ratio \(\Gamma(F)/B_1(F)\), whose lower bound in the window tends to infinity with degree.
For the tower bound at two one may take \((k,G,1)\) with \(D=\deg G/(dk)\) and \(1\le m(F)\le H\le\log\ell(G)/k\).
Then \(D(6H+\log2)\ge(j+1)\log2\) gives v229 (8).
Squaring the maximum dominates the product for every multiple, and nonnegativity permits taking the infimum.
Together with (4) this implies \(j=O(\log(2d))\), so the relaxed score cannot be \(o(\sqrt j)\) even on a subsequence of a hypothetical shrinking sequence.

Convex membership gives monicity and constant \(C\ge2\), which excludes a proportional reversal, and the prescribed residue makes \(W\) Eisenstein.
The individual bound of v229 therefore uses \(m(W)\), which must exceed \(\log C\) when the displayed strict price inequality holds.
The common coefficient constraints do not enforce expansion of the integral point.
A hull restricted in advance to constituents giving the prescribed prime is a different test.
The argument resolves neither unrestricted alternative of the Task.

I matched the reviewed predecision digests for C147 v236, v229, v225 and C933 v35, v81.
For C933 v67 the digest in R2011 matches on excluding the later Mah64 attribution line from the hash input, outside the prime degree and norm facts.
The present predecision body of C917 v80 differs from the digest in R1613, with later attributions recorded in its decision.
I checked the required square Vandermonde identity directly by its linear factors, total degree and coefficient of \(\prod_i x_i^{i-1}\), and compared the exact argument and binding in R1613.
I used no other conclusion of that proof.
I did not re-audit entire external proofs, independently reconstruct all earlier results beyond the interfaces indicated below or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted logarithmic gap alternatives and separate reviews at key steps and completion. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed question about powers and multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure over all nonzero integer polynomials, with leading coefficient and multiplicities, without a completion review. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v240.md#origin) | Opening mathematical assertions, genuine prescription and scope of the comparison only. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v240.md#statement) | All hypotheses, definitions, prime restrictions, (1)–(4), all-generator limit, optional restrictions and ancestor assertion. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0147_v240.md#proof) | Baseline, finiteness, common degree and constant, pointwise triangle inequalities and the total log norm. |
| [Finding](#finding) | [Prime boxes](../../claims/Yin_C_G0147_v240.md#boxes) | Sign and residue subgroups, compactness, finite cover, fixed-modulus count, degree sieve, moving exclusion and (5). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0147_v240.md#realization) | All of (6)–(8), strict slack, bounded interpolation, monicity, spanning, rounding, expanding roots and irreducibility. |
| [Finding](#finding) | [Coordinate formula](../../claims/Yin_C_G0147_v240.md#coordinates) | Both inequalities in (3), the constant choice and the endpoint order of limits. |
| [Finding](#finding) | [Integral combination](../../claims/Yin_C_G0147_v240.md#combination) | Shared scales, unit of the original order, barycenters, finite vertex perturbations, integrality, prime exclusion and uniform limit (2). |
| [Finding](#finding) | [Peaks](../../claims/Yin_C_G0147_v240.md#peaks) | Both degree ranges, (9), analytic majorant, nodal shift, quotient and remainder errors, strict test and the constant 800. |
| [Finding](#finding) | [One polynomial](../../claims/Yin_C_G0147_v240.md#joint) | Reflections, (10)–(11), absolute convergence, discriminant, damping, Cauchy–Schwarz and the second constant in (4). |
| [Finding](#finding) | [Earlier orders](../../claims/Yin_C_G0147_v240.md#ancestors) | Common substitution and weights, signed norms, ideals, quotient maps, contraction, discriminants and changed prices. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v240.md#limits) | Genuine and relaxed limits, conditional depth estimate, true measure of the integral point and scope of the obstruction. |
| [Finding](#finding) | [Earlier setting](../../claims/Yin_C_G0147_v236.md#statement) | Same reciprocal input, field, order and price specialized to one. |
| [Finding](#finding) | [Expanding tests](../../claims/Yin_C_G0147_v236.md#tests) | Definition of the expanding class, weight and restrictions on the prime test. |
| [Finding](#finding) | [Genuine prescription](../../claims/Yin_C_G0147_v236.md#prescription) | The generator conditions and (4) at two and price one for the comparison. |
| [Finding](#finding) | [Earlier balance](../../claims/Yin_C_G0147_v236.md#proof) | Uniformity in the prescribed generator at fixed auxiliary polynomial. |
| [Finding](#finding) | [Earlier interpolation](../../claims/Yin_C_G0147_v236.md#interpolation) | Scope of (7) on the original node set, with the enlarged interpolation checked in v240. |
| [Finding](#finding) | [Earlier rounding](../../claims/Yin_C_G0147_v236.md#rounding) | Kernel method and the genuine limiting cost, with the constant term constraint checked anew. |
| [Finding](#finding) | [Earlier prime test](../../claims/Yin_C_G0147_v236.md#prime) | Prime generators in the progression, multiplicities of associates and the linear gcd proving coprimality. |
| [Finding](#finding) | [Sufficient condition](../../claims/Yin_C_G0147_v236.md#limits) | Subsequence quantifier and the genuine score at price one. |
| [Finding](#finding) | [Prescription decision](../../claims/Yin_C_G0147_v236.md#decision-two-prime-restrictions) | Selected inputs, R2055 and the distinction between the two prime restrictions. |
| [Finding](#finding) | [Cost identity](../../claims/Yin_C_G0147_v229.md#statement) | Definition of the single multiple cost, (2) and the tail over expanding inputs. |
| [Finding](#finding) | [Degree price](../../claims/Yin_C_G0147_v229.md#dual) | Degree point and all logarithmic tests underlying the identity. |
| [Finding](#finding) | [Individual bound](../../claims/Yin_C_G0147_v229.md#upper) | Every expanding input and the possibly nonexpanding integral point, including the reflected distance comparison. |
| [Finding](#finding) | [Expanding tail](../../claims/Yin_C_G0147_v229.md#source) | Two-circle application of OS23, simultaneous tests, avoidance of roots and ordered limits. |
| [Finding](#finding) | [Record inequality](../../claims/Yin_C_G0147_v229.md#records) | First dyadic crossing, product bound (8) for every multiple and the square of the cost. |
| [Finding](#finding) | [Cost decision](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Selected cost and record arguments, OS23 scope and R2046. |
| [Finding](#finding) | [Triple](../../claims/Yin_C_G0147_v225.md#cost) | Specialization to a multiple and the constant row, including the lower bound for pair height. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0147_v225.md#tower) | Degree-preserving dyadic tower and coefficient six. |
| [Finding](#finding) | [Tower argument](../../claims/Yin_C_G0147_v225.md#proof) | Multiplicity differences, surviving pairs and the two resultant bounds behind (8) of v229. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0147_v225.md#discriminant) | Full ordered-pair estimate (21) for a monic polynomial with distinct roots, before any degree restriction. |
| [Finding](#finding) | [Energy decision](../../claims/Yin_C_G0147_v225.md#decision-one-exceptional-factor) | Tower and discriminant arguments selected with R2033. |
| [Finding](#finding) | [Prime degrees](../../claims/Yin_C_G0933_v67.md#sources) | Maximal-order degree sum, prime ideal norms and index statements with the rational base field. |
| [Finding](#finding) | [Prime degree decision](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Lecture statements and qualification in R2011 for higher powers. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | The full domain of minima, eventual reciprocal units and preservation of degree by relative norm descent. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and R1890 only. |
| [Finding](#finding) | [Order index](../../claims/Yin_C_G0933_v81.md#reduction) | Multiplication determinant on a full invariant lattice, checked here with multiplier \(z\). |
| [Finding](#finding) | [Index decision](../../claims/Yin_C_G0933_v81.md#decision-products-on-a-cube) | Selection of the lattice calculation and R2027 only. |
| [Finding](#finding) | [Vandermonde identity](../../claims/Yin_C_G0917_v80.md#determinant) | Square determinant on powers starting at zero, with its sign, checked directly. |
| [Finding](#finding) | [Determinant decision](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Scope of R1613 and the recorded subsequent attributions. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent coverage of v236 prescription, prime restrictions, coprimality and the Kai22 qualifications. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 (2), (6), the realization at statement depth and the record bound (8). |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the tower and the ordered-pair estimate (21) in v225. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent check of the ideal statements with the limitation on scalar lifts. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent verification of strict record selection and power degree preservation. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent verification of the full-lattice index calculation only. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Independent evidence for the square determinant identity and its attribution only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total logarithm with multiplicity and leading scalar, excluding the height identification. |
| [Finding](#finding) | [Resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | Signed root product with monic first polynomial as specified in the unit. |
| [Finding](#finding) | [Unit logarithms](../literature/Con26/Yin_U002.md#con26-u002) | Full orders in arbitrary signature and the weight two for each complex pair. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion at two in both rounding arguments, the peak construction and the substitutions. |
| [Finding](#finding) | [Kai edition](../literature/Kai22/readme.md) | The Edition section identifies the retained preprint and distinguishes its convex-set formulation. |
| [Finding](#finding) | [Kai acceptance](../literature/Kai22/Yin_U001.md#kai22-u001) | Recorded statement-level input and limits of proof inspection. |
| [Finding](#finding) | [Prime elements](../literature/Kai22/Yin_U001.md#elements) | Maximal order, elements counted with associates, absolute norm and ambient coordinates. |
| [Finding](#finding) | [Prime estimate](../literature/Kai22/Yin_U001.md#estimate) | Classical formula for a fixed ideal modulus, invertible residue and open boxes after common scaling. |
| [Finding](#finding) | [Source qualifications](../literature/Kai22/Yin_U001.md#limitations) | Norm twist and valuation objections to the broader derivation, with no reliance on that derivation. |
| [Finding](#finding) | [Orbit theorem](../literature/OS23/readme.md#realization) | Statement-level realization with eventual neighborhood containment used through v229. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded strict multiplicative threshold applied to the original shrinking records. |
| [Finding](#finding) | [Den09](../../literature/pdf/Den09.pdf#page=1) | Probability convention only, without the normalized-height assertion. |
| [Finding](#finding) | [JT26](../../literature/pdf/JT26--arxiv-v1.pdf#page=5) | Absolute root product in Lemma 2.2, with sign fixed by the project convention. |
| [Finding](#finding) | [Order embedding](../../literature/pdf/Con26.pdf#page=4) | Full order, field norm and one complex coordinate per pair. |
| [Finding](#finding) | [Logarithmic map](../../literature/pdf/Con26.pdf#page=6) | Weighted real hyperplane and compactness argument. |
| [Finding](#finding) | [Lattice rank](../../literature/pdf/Con26.pdf#page=7) | Discreteness and cocompactness for the order. |
| [Finding](#finding) | [Monic criterion](../../literature/pdf/Con26d--author.pdf#page=3) | Theorem 4.1 in the monic setting. |
| [Finding](#finding) | [Reduction at a prime](../../literature/pdf/Con26d--author.pdf#page=4) | Constant-term contradiction from the reduced factors. |
| [Finding](#finding) | [Kai preprint](../../literature/pdf/Kai22.pdf#page=1) | Identity of the 8 September 2026 version. |
| [Finding](#finding) | [Kai Theorem 1.2.1](../../literature/pdf/Kai22.pdf#page=2) | Conditions (1.2) and formula (1.3) at fixed field and modulus, positive main term and lower-order error only. |
| [Finding](#finding) | [Kai §1.3](../../literature/pdf/Kai22.pdf#page=3) | Common ambient size and distinction from the original formulation. |
| [Finding](#finding) | [Kai §1.5.2](../../literature/pdf/Kai22.pdf#page=6) | Unit ideal for the trivial class and the role of associates. |
| [Finding](#finding) | [Kai element notation](../../literature/pdf/Kai22.pdf#page=7) | Prime elements of an ideal and the meaning of the sum. |
| [Finding](#finding) | [Kai Appendix A](../../literature/pdf/Kai22.pdf#page=20) | Absolute norm and real algebra embedding. |
| [Finding](#finding) | [Kai §§A.4–A.5](../../literature/pdf/Kai22.pdf#page=21) | Ordinary embedding moduli and additive volume on the real and complex axes. |
| [Finding](#finding) | [Degree sum](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35 for a finite separable number field and its maximal order. |
| [Finding](#finding) | [Fiber bound](../../literature/pdf/Sut21e.pdf#page=11) | Corollary 5.36 without using arbitrary scalar lifts on ramified quotients. |
| [Finding](#finding) | [Ideal multiplication](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 for principal norms and multiplicativity. |
| [Finding](#finding) | [Residue degree](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and the residue degree exponent. |
| [Finding](#finding) | [Index](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 and the full-rank lattice setup. |
| [Finding](#finding) | [Determinant](../../literature/pdf/Sut21c.pdf#page=8) | Absolute determinant as lattice index and Remark 6.13 on principal norms. |
| [Finding](#finding) | [Orbit support](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Transfinite diameter under inclusion and on a circle. |
| [Finding](#finding) | [Complete orbits](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 with eventual containment of all conjugates. |
| [Finding](#finding) | [Realization criterion](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 for symmetric compact sets, with no audit of the source proof. |
