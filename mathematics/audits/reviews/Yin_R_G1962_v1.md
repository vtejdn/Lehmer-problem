---
author: Yin
---

# Short rational presentations and the minimum cost of a polar derivative

<a id="finding"></a>
## Independent finding on C147 v217

At 2026-12-15T19:58 UTC I found the [whole result](../../claims/Yin_C_G0147_v217.md#statement) supported, including (2), (3), the converse, the moment consequences, (11) and the three-way equivalence.
I found no missing hypothesis in the stated results.
In particular the widths in (6) may stay bounded, and the fields in (7) may vary.
I read the opening description with the theorem's simple-pole hypothesis.
The conclusion about uniform cost concerns the entire primitive polar polynomial.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development summary or an author defense.
Before inspecting the working file I verified SHA-256 `480DE97170B758991A9ED35C195416905292A75B3C23654C850F2E1223E81886` for its 29,681 bytes.
This finding covers that text before any decision append.
I read the assignment, rules, Task scope and allocation, then the candidate and the mathematical inputs needed to form my first findings.
The candidate itself names earlier input reviews.
I received no prior verdict on v217 and formed my findings before consulting those reviews.
I then compared the relevant selections, findings and bindings with the arguments used here and checked the source passages below.
There was no local `mathematics/erratum.md`.
This is a mathematical review, with no proof-assistant verification or decision on a Claim or Task.

### Finite lists and specialization

For each of (2) and (3), the possible lists form a countable set.
A sequence missed by successively longer prefixes cannot have an infinite subsequence represented by any one list.
Zero admits the empty sum, and bounded integral length bounds both the number of slots and the choices of their nonzero coefficients.
After diagonal selection the subgroup of eventual equalities is saturated.
Killing its finite set of generators on one tail gives integral specialization vectors on the free quotient and (4) for each nonzero character of that quotient.
Only finitely many differences need to be tested at once for any fixed support.
In particular a fixed nonzero Laurent gcd specializes nontrivially eventually.
A common geometric factor of the residuals would give a rational one by taking the product of its distinct conjugates after normalizing the shift and one coefficient.
The quotients by that product are invariant as well.

For a unit denominator the two endpoint conditions and eventual noncollision leave only a constant, including rank zero.
Otherwise all nonunit factors have positive width eventually, and a single widest rational factor \(G\) can be selected on a subsequence.
The extreme terms of a product survive, so widths add with multiplicity.
For the specialized exponent sets \(A_n,B_n\) of \(U,V\), regularity gives \(\min A_n\ge\min B_n\) and \(\max A_n\le\max B_n\).
This gives (5) for the entire union, irrespective of cancellation away from the endpoints.
It also bounds each other factor's width separately.

Conversely, clearing the fixed rational coefficients and taking the product denominator gives bounded lengths, since positive power substitution preserves length and multiplication is submultiplicative.
Nonzero roots of \(g_j\) are simple and the power map is unramified there.
At \(\xi^{m_j}=\beta\) the contribution is \(h_j(\beta)/(m_j\beta g_j'(\beta))\), or the rational multiplier divided by \(m_j\) in (3).
Sums at coincident poles lie in the same fixed compositum of splitting fields and can cancel.
Every surviving pole therefore has the stated power in the finite set.
Properness at infinity and nonvanishing denominators at zero persist.

### The pole on a widest factor

For each fixed polynomial, partition a vanishing torsion evaluation into minimal blocks.
Dividing by one term gives Evertse's nondegenerate equation with the remaining fixed nonzero complex coefficients after rescaling.
Thus there are finitely many patterns of within-block ratios, without any uniform order assumption as the coefficients vary.

In the cyclotomic case \(a\) is primitive and \(m_n=a\cdot u_n>0\) after orientation and selection.
The chosen primitive \(km_n\)-th root gives the same value of \(\mathbf X^a\) throughout, including \(k=1\).
For a fixed vanishing \(J\) as in (6), the ratios determine each \(b\cdot u_n/(km_n)\) modulo one on a subsequence.
By (5) and \(w_n=\varphi(k)m_n\) these numbers are bounded, so one further subsequence fixes the rational values simultaneously.
Clearing denominators in these equalities and using (4) makes each \(b\) a rational multiple of \(a\), hence an integral multiple by primitivity.
Each block then vanishes along the entire indicated binomial divisor.
This works for bounded \(m_n\) and also for factors outside the support union using their own width bounds.
There is no assertion of that width bound for arbitrary \(J\) in this case.

In the other case a realized pattern with only one direction of differences would force all blocks to vanish on the same torsion translate in that primitive direction.
Conjugation and rational irreducibility would put \(G\) in the cyclotomic case.
For independent differences \(b,c\), the two prescribed powers have at most \(\gcd(|b\cdot u_n|,|c\cdot u_n|)\) common solutions.
Both exponents are eventually nonzero of modulus at most \(w_n\).
A gcd at least \(\epsilon w_n\) infinitely often would fix their reduced signed pair on a subsequence, contradicting (4).
This also excludes any recurring such pattern on bounded widths.
For \(t\) distinct terms the first \(t\) Euler derivatives starting at order zero test a Vandermonde matrix on their exponents, so nonzero roots have multiplicity at most \(t-1\).
The finite pattern count therefore gives \(o(w_n)\) with multiplicity.

After clearing denominators by a fixed scalar and shifting by a monomial the polynomial has degree \(w_n\), nonzero constant term and bounded length.
Its total logarithmic measure is bounded by the log length and dominates the sum of absolute logarithmic heights of its roots with multiplicity, since each primitive factor contributes degree times height.
At least half the roots counted with multiplicity are eventually nontorsion.
Choosing one of least height among them gives \(w_n h(\xi_n)=O(1)\), and a single geometric factor \(G_0\) occurs on a subsequence.
For fixed \(J\) with \(G_0\nmid J\), the intersection has no torus point in rank one and otherwise has finitely many geometric components of dimension at most \(s-2\).
BMZ07 applies over \(\overline{\mathbb Q}\) on each component, with twists one, even for points on contained cosets.
It gives a nonzero character bounded solely in terms of the component.
The character equation \(\xi_n^{b\cdot u_n}=1\) forces \(b\cdot u_n=0\) by infinite order, eventually impossible for this finite set of characters.
No primitivity of \(u_n\) is required.

In either case a rational polynomial divisible by \(G_0\) would contain \(G\) up to a unit.
Thus \(U\) and all nonassociate denominator factors are nonzero at the chosen point eventually.
The point is a genuine pole, so simplicity forces one occurrence of \(G\) and a simple specialized zero there.
This argument permits common specialized factors elsewhere.

### Moving fields and removal of the factor

The Euler derivative in (7) has the right scale, since \(z(d/dz)V(z^{u_n})=(\partial_{u_n}V)(z^{u_n})\).
In particular \(0\ne r_n\in\mathbb Q(\xi_n)\).
Shifting every exponent by the same \(a_0\) gives \(h(y_{a,n})\le k_0 w_n h(\xi_n)\).
The shift preserves every linear relation at the point.
For a maximal \(K_n\)-independent sublist, the matrix of relative embeddings has full column rank by the separable power basis of \(\xi_n\) over \(K_n\).
The coordinates of a dependent column are already in \(K_n\) by the choice of sublist.
An invertible row minor computes them by determinants of bounded order in conjugates of bounded height.
Both determinants have bounded height and inversion preserves the height of the nonzero denominator.
Consequently these coordinates have bounded height and degree at most \(B\), even though the determinant entries may have unbounded degree.
The primitive coefficient bound gives finitely many choices.
The relations obtained by assigning a separate unit coordinate to each dependent column form a basis, so a common list of basis vectors recurs.

In passing to (8) the proof applies (6) only to these fixed basis vectors.
Their Laurent polynomials are divisible by \(G_0\), hence so is their varying linear combination (7).
This proves (8) without a height bound on \(r_n\).
The quantifier in (6) is per fixed \(J\), which suffices here.

The retained \(u_n\) span \(\mathbb Q^s\) by (4), hence also span after scalar extension.
Equation (8) puts all their derivative classes on the nonzero line generated by \([U]\).
Modulo \(G_0\) multiplication by the remaining cofactor is injective, so the derivative map for \(G_0\) has the same kernel and rank one.
A nonzero derivative divisible by \(G_0\) must be a scalar multiple, since coordinate widths force a monomial quotient and the finite support admits no nonzero translation into itself.
Including zero derivatives, the kernel is the annihilator of the support differences.
They span a line, and the primitive coordinate on it identifies the absolute factor with \(\mathbf X^a-\beta\) up to a unit.

Taking all conjugates gives the rational minimal polynomial \(g\) in that coordinate.
Inversion of the coordinate replaces \(\beta\) by its inverse and changes the cofactor by a unit as needed for \(m_n>0\).
On the divisor, the product rule gives (9) with multiplier \(r_nm_n\beta g'(\beta)\).
The restricted cofactor is nonzero.
Comparing a nonzero coefficient fixes this multiplier in \(\mathbb Q(\beta)\), so its representative \(h\) of degree below \(\deg g\) gives divisibility by \(g\) coefficientwise in the other Laurent variables.
For rational residues, \(r_nm_n\) is fixed and rational, and \(Tg'-(\deg g)g\) has the required degree by leading cancellation.

Subtraction removes the full rational factor before specialization.
At common poles the difference still has order at most one, and its residue lies in the compositum of a field of bounded degree with one fixed splitting field.
The degree bound may increase by that fixed field degree, and rationality persists in (3).
The induction is on denominator factor count for arbitrary uniform residue-degree bounds.
The remaining fixed quotient is again regular at both ends after specialization, and further reduction can only lower the count.
The zero remainder terminates immediately.
This proves both finite-list assertions without an effective enumeration bound.

### Integral moments

The finite kernel sum has distinct genuine poles with normalized residues \(-a_i\), integral Taylor coefficients starting at zero, and vanishes at infinity.
In v201 the direct and reflected transforms give at most eight positive pieces after splitting complex measures, plus a constant of modulus at most \(H_0\).
For a positive piece of mass \(b\), the real part of its transform is positive and the square-root mean estimate gives \(\int |J|^{1/2}\le\sqrt{2b}\) with probability arclength.
This gives the stated logarithmic mean by concavity, including the case of only disk terms.
Only finitely many radii are forbidden, and the interior pole cost is bounded by the sum of the positive root logarithms.
Thus one can take
\[
H=H_0+2\log\big(1+(1+8\sqrt2)\sqrt{H_0}\big).
\]

I checked the short relation through the collision, before any removal of common factors.
Cancellation of the interior poles by the finite Blaschke product and the Poisson majorant give real coefficient pairs of combined squared norm at most two and denominator constant at least \(e^{-H}\).
The diagonal limit preserves these bounds by finite partial sums and preserves the product identity coefficientwise.
The first surviving integer coefficient gives separation \(c=e^{-H}\), even when earlier moments vanish.
In v199 rounding with mesh \(c/4\) gives the two entropy bounds by the second and fourth moment estimates and \(v\log(1+1/v)\le1\) for \(v>0\).
The digit bound precedes the energy tolerance, and the shift count precedes the next cutoff.
One disjoint band has energy at most that tolerance.
The sumset \(S+\Lambda\) contains at most \(3|S|/2\) indices, and the total squared weight outside it is at most \(\epsilon |S|\).
The joint rounded entropy is therefore at most \(|S|(3(\log M+C_q)/2+C_{q,M}\epsilon)\), strictly below \(2|S|\log(2M+1)\) by v199 (5).
Restoring both tails costs less than \(c/2\) per coefficient in addition to the mesh error.
The collision gives \(FX+Y=0\) with both polynomials nonzero of uniformly bounded length.
Here equality of the rational functions follows from equality of their germs.
This establishes \(F\in\mathbb Q(z)\) even for initially complex frequencies.

For the primitive reduced denominator \(D\), the integral Taylor series gives integral \(DF\).
Bézout gives a nonzero integer multiple of \(1/D\) integral as a series.
Primitivity allows removal of each prime factor, with repetition, in the power series domain modulo that prime.
Thus \(D(0)=1\) after a sign choice, and its monic reversal gives algebraic integrality.
The pole conclusion gives the reciprocal finite set for frequencies.
If degree is preserved under all powers, this bounds the original degree, and rationality puts every conjugate among the distinct frequencies.
The bound \(H_0\) and monicity then give finiteness.
For \(z^m-2\), the weights \(1/m\) give zero moments off the multiples of \(m\) and \(2^{n/m}\) on them.
The variation is one, the positive logarithms sum to \(\log 2\), and Eisenstein gives degree \(m\), confirming the limitation.

### Entire polar polynomial and attainment

The reciprocal irreducible input has nonzero constant term and degree at least two by positivity.
For \(H=P^r C\), inversion symmetry holds up to sign and \(|T_1(H)|\le N\).
Thus \(aN-bT_1(H)>0\), and dividing by the monic gcd preserves content.
I checked the reduction of directions in v17.
Reversal exchanges the multipliers \(a,b\) up to sign, and expansion at infinity gives both congruences for successive power sums modulo the content of \(W=aH'+b(NH-zH')\).
Coprimality gives \(T_{n+2}(H)\equiv T_n(H)\) modulo that content, including \(n=0\).
The exponents \((a-b-1)(N+T_1(H))\) and \((a+b-1)(N-T_1(H))\) are nonnegative even at the trace endpoints.
Adding these multiplicities at \(1,-1\) to \(H^2\) makes every trace divisible by twice the content of \(W\), including the new degree \(2(aN-bT_1(H))\).
The ordinary primitive cost then divides the original cost.
Repetition is allowed, and the nonempty set of positive integral costs has a minimum.

For an ordinary minimizer, \(u=\operatorname{cont}(H')\) gives integral Laurent coefficients of \((H'/u)/H\) at infinity.
Grouping equal roots gives positive rational weights of total variation \(N/u=q_{\min}(P)\), including the zeroth moment.
The positive logarithms over distinct roots sum to \(m(P)\) because \(P\) is separable and the padding has only roots of unity.
A bounded-cost subsequence at bounded measure would therefore have a common budget in (10).
Every conjugate of a degree-preserving root preserves degree, so the resulting finite possibilities contradict \(d\to\infty\).
This proves divergence along every such sequence.
With \(r,C,u\) specified, the moments recover \(T_n(P)\) by multiplying by \(u\), subtracting \(T_n(C)\) and dividing by \(r\).
Newton's identities recover all coefficients, including all \(d/2\) independent reciprocal coordinates.
No deficient linear projection is assumed to detect a denominator.

At each bounded degree the coefficient bound at \(M\le2\) gives a finite set and the constant two is a competitor.
At a strict decrease at or below \(1/5\), nonunit leading modulus or content, a zero root and a proper positive-measure factor are all excluded by the cost or minimality.
The nonzero constant term is a unit by the root product.
Smyth gives reciprocity since \(e^{1/5}<5/4<\theta_0\), and the absence of the roots \(1,-1\) gives even degree.
For \(K=\mathbb Q(\alpha)\) and \(L=\mathbb Q(\alpha^n)\), all extensions of an embedding of \(L\) give the same modulus on \(\alpha\).
Thus for \(\gamma=N_{K/L}\alpha\) one has \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper degree drop gives a lower-degree integral competitor of positive measure even if the measures are equal.
Also \(\sum (|\alpha|-1)_+\le e^{m(P)}-1<1\), so integrality gives \(|T_1(P)|\le d\).
These arguments use strict minimality alone, without assuming failure of a gap.

I verified the degree-ten trace substitution and obtained \(-1,3/32,-1,3,-1\) at the five ordered test points.
The four trace intervals give eight circle roots.
The signs \(P(1)=-1\) and \(5^{10}P(6/5)=6762031\) give an exterior root in \((1,6/5)\) and reciprocity gives its inverse.
This exhausts the degree and puts the minimum below \(1/5\) by degree ten.
All later strict decreases contribute monic records after a possible sign change.
Hence finitely many records are equivalent to eventual constancy at an attained positive minimum.
Infinitely many records have unbounded degrees, so (11) rules out a uniform cost bound, whereas each individual cost is finite.
This proves all three implications.

The exact negation of the proposed bound requires, for every integer \(K\ge1\), a record defeating every allowed repetition, padding and direction at that \(K\).
It is equivalent here to nonattainment.
A positive unattained infimum is not excluded by that negation.
The argument supplies neither a sequence tending to zero from above nor a uniform gap, and it gives no divergence conclusion for a selected exterior factor or the separate stopped test.

### Evidence and limits

I found the source evidence adequate for these uses.
I checked the published BMZ07 field convention on p. 2 and Theorem 4.1 on pp. 20–21, and the Eve99 author manuscript, (1.1), the theorem and (2.1) on pp. 1–3.
I accept these statements at their application scope without a new audit of the source proofs.
I also checked the cited polynomial ring results, the height formulas and the rational series normalization at the passages bound below.
I used the remaining source inspections at their recorded scopes.
The [Fuchs and Zannier abstract](https://ems.press/journals/jems/articles/4246) concerns composition with bounded term counts and serves only as a comparison.
No higher \(abc\) inequality, fixed-support gap, catalogue completeness or effective polar search is needed.

The mathematical texts before assessment in C934 v13, v14 and v17, C933 v4 and v35 and C910 v16 match the corresponding review digests.
Removing only the subsequent BR10 attribution line from the pre-assessment text of C147 v201 in memory recovers the digest in R1477.
The cited Fatou normalization is proved directly there.
The current full C147 v199 matches the digest recorded for it in R1938.
I checked its present argument directly through the collision and used R1473 only for the corresponding reasoning, since its earlier candidate digest does not match the present pre-assessment text.
The previous findings concern inputs only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_G0147_v217.md#statement) | Exact hypotheses (1), the two forms (2) and (3), the pole conclusion and the converse including coincident poles. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v217.md#limit) | Countability, stabilized relations (4), Laurent gcd, base cases, greatest width and (5). |
| [Finding](#finding) | [Choice of point](../../claims/Yin_C_G0147_v217.md#point) | All requirements of (6), minimal blocks, torsion translates, bounded widths and exclusions for other factors. |
| [Finding](#finding) | [Nontorsion case](../../claims/Yin_C_G0147_v217.md#nontorsion) | Gcd estimate, multiplicities, height choice, codimension, bounded character and simplicity of the selected pole. |
| [Finding](#finding) | [Varying fields](../../claims/Yin_C_G0147_v217.md#planes) | Equations (7) and (8), height after the shift, embedding rank, finite kernel bases and their use in (6). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0147_v217.md#direction) | Derivative rank, primitive coordinate, rational descent in (9), rational residues, whole-factor subtraction and induction. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0147_v217.md#moments) | All of (10), characteristic and length bounds including no exterior terms, integrality, powering, finiteness and the example. |
| [Finding](#finding) | [Polar cost](../../claims/Yin_C_G0147_v217.md#polar) | All hypotheses and quantifiers in (11), the ordinary minimizer and the full list of distinct roots with actual weights. |
| [Finding](#finding) | [Three assertions](../../claims/Yin_C_G0147_v217.md#attainment) | Bounded cost, finiteness of strict records and attainment over all nonzero integer polynomials, with both directions and limits. |
| [Finding](#finding) | [Scope and comparisons](../../claims/Yin_C_G0147_v217.md#origin) | Full arithmetic recovery, selected prior inputs, source roles, comparison with composition and limits for G0001. |
| [Finding](#finding) | [C934 v14 selection](../../claims/Yin_C_G0934_v14.md#decision-mixed-grids) | Selection of the proof containing the exact relation construction and R1950. |
| [Finding](#finding) | [Exact relations](../../claims/Yin_C_G0934_v14.md#limits) | Diagonal selection, saturation, finite generation and simultaneous passage to the quotient. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selection of the passages below and R1951. |
| [Finding](#finding) | [Measure convention](../../claims/Yin_C_G0934_v13.md#statement) | Exterior roots, total logarithm and removal of the leading term in the exterior sum. |
| [Finding](#finding) | [Laurent factorization](../../claims/Yin_C_G0934_v13.md#proof) | Polynomial unique factorization after inversion, rational gcd and geometric intersection only. |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Adopted bounded character input, geometric descent and R562 v236. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | Untwisted specialization of Theorem 4.1 on each fixed algebraic component. |
| [Finding](#finding) | [Intersection](../../claims/Yin_C_G0345_v236.md#descent) | Galois normalization, absence of common geometric divisors, codimension and rank one. |
| [Finding](#finding) | [C147 v126 selection](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | Selected torsion comparison and the scope of its Evertse reference. |
| [Finding](#finding) | [Torsion comparison](../../claims/Yin_C_G0147_v126.md#torsion) | Complex coefficients and normalized minimal blocks only. The determinant construction is unused. |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Selection of the place conventions and R1818 only. |
| [Finding](#finding) | [Absolute heights](../../claims/Yin_C_G0933_v4.md#weights) | Height of a scalar, field extension, product formula and arithmetic inequalities before (5). |
| [Finding](#finding) | [C147 v201 selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Selection of the analytic estimate, short relation, normalization and R1477. |
| [Finding](#finding) | [Earlier moment domain](../../claims/Yin_C_G0147_v201.md#moments) | Distinction between the nonempty exterior list in the earlier gap theorem and the estimate used here. |
| [Finding](#finding) | [Transform estimate](../../claims/Yin_C_G0147_v201.md#transform) | Reflection, constant, positive pieces, half-power mean and pole cost after (4). |
| [Finding](#finding) | [Integral meromorphic series](../../claims/Yin_C_G0147_v201.md#poles) | Radial hypothesis (2), limiting pairs, integer separation, short relation and primitive normalization before common-factor descent. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selected supporting argument and earlier review for the short relation. |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G0147_v199.md#height) | Form of (2) and lack of a coprimality or degree restriction. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Real square-summable coefficients and first nonzero coefficient test as transferred in v201. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | The two estimates in (4), the zero case and the parameter order in (5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Bounds (6) and (7), finite cutoff choices and energy of the intermediate band. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Strict entropy deficit, uniform restoration error, both nonzero differences and the length bound. |
| [Finding](#finding) | [C934 v17 selection](../../claims/Yin_C_G0934_v17.md#decision-least-total-cost) | Selected reduction to ordinary differentiation, trace normalization and R1957. |
| [Finding](#finding) | [Minimum cost](../../claims/Yin_C_G0934_v17.md#statement) | Hypotheses, admissible inputs, (1), divisibility (2) and equality of the minima. |
| [Finding](#finding) | [Direction change](../../claims/Yin_C_G0934_v17.md#proof) | Expansion at infinity, (7) and (8), two additional multiplicities and divisibility at two. |
| [Finding](#finding) | [Record domain](../../claims/Yin_C_G0934_v17.md#limits) | Strict records, complete coefficient recovery and exact negation of the total test. |
| [Finding](#finding) | [Polar convention](../../claims/Yin_C_G0934_v13.md#polar) | Definitions in (2), allowance of direction zero and distinction between the whole polynomial and a factor. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0934_v13.md#valuations) | Monic gcd, preservation of content and leading coefficient in (11). |
| [Finding](#finding) | [First power sum](../../claims/Yin_C_G0934_v13.md#records) | Record cutoff, separability, repeated factors, padding and the integral trace bound. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0934_v13.md#calibration) | Trace expansion, five signs, exterior inverse pair and the positive measure below the cutoff only. |
| [Finding](#finding) | [Other tests](../../claims/Yin_C_G0934_v13.md#transfer) | Scope of the individual exterior factor and stopped derivative alternatives, for comparison only. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected argument for records and R1890 only. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Equation (9) over all competitors, threshold, irreducibility, reciprocity and the degree-drop contradiction. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the norm argument and the actual self-review relationship. |
| [Finding](#finding) | [Retained proof](../../claims/Yin_C_G0231_v1.md#argument) | Location of the norm calculation within the complete argument bound by R515. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree loss and total Mahler measure with embedding multiplicities. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Adopted rank comparison and R1668. |
| [Finding](#finding) | [Observation threshold](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal domain, degree preservation and deficient rank limitation for comparison. |
| [Finding](#finding) | [Linear data](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbation space. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0910_v16.md#rank) | Equality of trace and coefficient prefixes and full recovery at half the degree. |
| [Finding](#finding) | [R1950](Yin_R_G1950_v1.md#finding) | Independent check of the exact subgroup and lattice argument in C934 v14. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent checks of factorization, content, trace bound, factor distinction and the degree-ten root calculation. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent review of C345 v236 at the geometric coprimality and bounded character steps. |
| [Finding](#finding) | [Field convention](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Algebraic components, dependence of the bound and unrestricted points on the variety. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | The earlier Evertse comparison for complex coefficients and the normalization up to proportionality. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of the local signs, multiplicities and field normalization in C933 v4 only. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent review of the meromorphic and moment arguments, including the normalization attribution subsequently supplied. |
| [Finding](#finding) | [Radial passage](Yin_R_G1477_v1.md#from-the-radial-hypothesis-to-separation) | Real bounded pair, coefficientwise limit, energy and separation. |
| [Finding](#finding) | [Length estimate](Yin_R_G1477_v1.md#uniform-length-of-the-exact-relation) | Transfer of v199 through the two nonzero polynomials. |
| [Finding](#finding) | [Normalization](Yin_R_G1477_v1.md#reduction-torsion-and-the-pole-sum) | Only the primitive denominator and elimination of primes in the integral series. |
| [Finding](#finding) | [Kernel estimates](Yin_R_G1477_v1.md#the-moment-function-and-its-range-of-application) | Distinct poles, reflected kernels and constants in the variation estimate. |
| [Finding](#finding) | [Attribution](Yin_R_G1477_v1.md#source-completeness-and-inspection-limits) | Scope of Cantor and the BR10 attribution issue. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Earlier independent entropy, shift and collision reasoning at the matching mathematical scope. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Current v199 digest and direct check through the short relation only. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Corroboration of the v201 radial and normalization interface in the earlier integral case only. |
| [Finding](#finding) | [R1942](Yin_R_G1942_v1.md#finding) | Transform estimate, identification of the added attribution and boundary-root source qualification. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | Comparison of the earlier v201 digest, radial proof and reflected kernel bound only. |
| [Finding](#finding) | [R1957](Yin_R_G1957_v1.md#finding) | Independent reduction of all directions, Laurent expansion, content, total cost and its negation. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent review of strict minima and norm descent in C933 v35, separate from the code argument. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm multiplicity and existence descent in C231 v1. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rational observation space and trace-prefix comparison. |
| [Finding](#finding) | [BMZ07 edition](../literature/BMZ07/readme.md#yins-source-edition) | Published article and correspondence of printed and PDF pages. |
| [Finding](#finding) | [BMZ07](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1 on pp. 20–21 and the field convention on p. 2, checked directly. |
| [Finding](#finding) | [Eve99 inspection](../literature/Eve99/Yin_U001.md#eve99-u001) | Fixed complex coefficients, nondegeneracy and equivalence under common torsion scaling. |
| [Finding](#finding) | [Eve99](../../literature/pdf/Eve99.pdf#page=2) | Author manuscript pp. 1–3, (1.1), theorem and (2.1), checked directly. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content and polynomial unique factorization before inverting variables. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Definition, degree, integrality and irreducibility over the rationals on pp. 3 and 6–7. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, total logarithm, absolute height and coefficient finiteness. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, printed pp. 322–323, (1)–(2), Jensen identity and bounded-degree finiteness. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with boundary zeros after removal of monomials. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithm and the local one-variable convention only. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Preprint version and page correspondence for the height lemma. |
| [Finding](#finding) | [Height identities](../../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1, pp. 8–9, normalized places, conjugation, powers, products, inversion and sums via differences. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Quotient convention on p. 362 for the v201 attribution. |
| [Finding](#finding) | [Rationality](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 on p. 365 identifies the classical rationality step only. |
| [Finding](#finding) | [Fatou normalization](../../literature/pdf/BR10.pdf#page=134) | April 2010 manuscript, Chapter 7, Corollary 1.2, printed p. 122, checked as attribution. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion, Theorem 4.1, pp. 3–4, applied at two. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the retained article inspection and endpoint qualification. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, algebraic integer exclusions, multiplicative threshold and reciprocity. |
| [Finding](#finding) | [Newton identities](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), p. 2, general variables and signs of the elementary symmetric coefficients. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | Entries for the cited works, including FZ12 and its [publisher abstract](https://ems.press/journals/jems/articles/4246) on composition only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction, unrestricted alternatives and completion limits. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer inputs and the two alternatives against which attainment is compared. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 question on arbitrary padding and the requirement to retain the original arithmetic data. |
