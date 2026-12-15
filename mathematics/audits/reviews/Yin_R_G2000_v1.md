---
author: Yin
---

# Translated norm fibers and empirical costs on returns in C933 v59

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T23:32 UTC I found [C933 v59](../../claims/Yin_C_G0933_v59.md#statement) mathematically supported throughout, including Theorems 1–4, the extension of (12) and (13) beyond shrinking inputs and the equivalence concerning (15).
The uniform saving in (15) remains unproved.
This review makes no Claim or Task decision.

Sheng Yin is the human record author.
I reviewed in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the assignment, fixed path and digest, Task and strategy limits, points to scrutinize and the authorization concerning SharpHigherABC.
Before opening the candidate I verified SHA-256 `586623F10B705FBC2D5D1949473AA80471BC8773E7712D7892C28BFE0E6C7722` for its 28,058 working bytes.
This finding covers lines 1–500 before any decision append.
I read the applicable rules and Task materials, the complete candidate with its own references, the necessary mathematical arguments and the relevant source statements.
I formed first findings before consulting prior project verdicts.
I then compared the selected dependency decisions, relationships and review bindings with these uses and checked the source passages and evidence below.
I found no local erratum affecting the inputs.

### Translates and factor multiplicities

Reciprocity and irreducibility give the unit and the field involution, including for torsion roots of degree at least two.
Since \(Q(\alpha)=1\), multiplying by \(\alpha^{-a}\) replaces the translate freely for either sign of \(a\).
The degree condition makes evaluation injective, including at \(t=1\).
In (7) the cross terms have coefficient row \((\iota(W(\alpha)),W(\alpha))\).
If the rank is below two, ratios to a nonzero difference lie in the fixed field, and the leading coefficient on that line is a nonzero field norm.
There are at most two parameters, with the singleton case covering rank zero.

At rank two the two determinants have the displayed signs and \(E(\alpha)\ne0\).
The two summands in \(C+EV\) have coefficient lengths at most \(8A^3t^3\) each and supports in \([-s,2s]\).
Multiplication of the norm equation by \(Q(E(\alpha))\) removes the translate from the comparison.
The autocorrelation difference is supported in \([-3s,3s]\), so clearing its negative exponents gives degree at most \(6s<d\).
Thus (8) holds in the Laurent ring.
Multiplication by nonzero \(E\) is injective there, and zero autocorrelation forces the polynomial to vanish.

Over the rationals conjugation fixes the coefficients.
A factor associated to its own reverse has twice its multiplicity in the product, while either member of a distinct pair has the sum of their multiplicities.
This leaves \(m_i+1\) allocations per pair, even when only one member occurs initially.
Exact equality fixes the square of the remaining scalar for each allocation, and the least exponent has at most \(3s+1\) choices.
After removing monomials the primitive representatives have integral content one up to sign.
Each factor in a distinct pair has measure at least \(\theta\) by its leading coefficient or Smyth's theorem, with \(X\) a Laurent unit and \(X-1\) associated to its reverse.
Multiplicativity and the circle bound give \(\theta^{\sum m_i}\le16A^3t^3\).
Using \(m_i+1\le 2^{m_i}\) and \(3s+1\le3t+1\) gives (1) without a height cost for \(\xi\).

### Independent segments and the empirical law

On disjoint fresh digit strings the difference law is \((1/4,1/2,1/4)\) in increasing order.
The \(r\)-th mass sum of a length-\(h\) string is \(q_r^h\).
Grouping strings by final norm multiplies this bound by at most \(D(h,1)^{r-1}\), since \(6(h-1)<d\).
Zero carry has at most one string and mass at most \(2^{-h}\).
Hölder across \(r\) laws with possibly different starts gives (10) after multiplying over disjoint classes.
This includes singleton classes and allows extra equalities.
Merging two ordinary classes removes positive off-diagonal terms from \(q_rq_s\), and joining the zero class replaces \(q_r\) by the smaller \(2^{-r}\).
Finiteness at fixed \(k\) gives the strict uniform increment and the unique maximum \(k\log2\).

On a return the prefix controls expanding embeddings and the suffix controls contracting ones, with either bound available on the circle.
The carries are integral because the root is a unit.
In each half-unit cell a difference has modulus below one also at complex places, contradicting its nonzero integral norm if distinct.
Thus the logarithmic cost of listing starts is at most \(kd\log(4N+1)\).
For each deterministic list the original independent segments drive the processes without imposing the endpoints.
The union contains the true paths without assuming that conditioning on their actual starts or on a return preserves independence.

Removing \(h\) columns loses at most \(kh\log2\) in total cost.
In the selected residue class the windows \([j-h,j)\) are disjoint, and earlier observations are measurable before each new window.
Iterating the conditional estimate costs \(O_k(\lceil n/h\rceil\log(2h))\) in the exponent beyond the specified costs.
The lists and the \(h\) residues add at most \(\lceil n/h\rceil\log|\mathcal P|+\log h\).
These losses together are \(o(n)\) since \(h\asymp d\), \(d\to\infty\) and \(d\log(4n)=o(n)\).
They do not depend on the real threshold in (3) or on \(\mu\).

For the reverse estimate the initial records agree exactly when zero labels have equal bits across words and all digit differences agree within each remaining class.
This gives (11) before any refinement.
The centered cells in C281 give at most \((4l)^d\exp((l-1)\mu)\) evaluations for a nonempty piece, counting each complex place twice.
With at most \(k|\mathcal P|\) pieces of total length \(kn\), the logarithm of the extra label count is \(o(n)\) when \(\mu\to0\) and \(\log|\operatorname{im}\chi|=o(n)\).
Splitting a class of mass \(p\) into at most \(L\) parts retains collision mass at least \(p^2/L\).
This permits arbitrary dependence of a word's color on its digits.
The equal piece evaluations reset each boundary carry to zero, so the actual partitions can only coarsen the prescribed ones.

A fixed positive fraction \(\epsilon\) of strict coarsenings costs at least \(\epsilon\Delta_k n\) extra by (3), even with rounding in the varying threshold.
Outside this event the empirical vector changes from the rounded schedule by at most \(2\epsilon\) in \(\ell^1\).
The diagonal has mass \(2^{-kn}\), negligible at each strictly submaximal target cost.
Around each target in the open set choose an \(\ell^1\) ball relative to the simplex with room for \(2\epsilon\) and the eventual rounding error.
At the sole maximal-cost point, mixtures with singleton mass approach it inside every such open set, including when \(k=1\).
This uses continuity of \(I\) and asserts no positive mass at the deleted diagonal.
The closed-set bound follows from (3) by the infimum, with empty sets covered by the stated conventions.
Taking the whole simplex gives \(\log\Pr(\mathcal E)=o(n)\) and eventual positivity, so conditioning preserves both bounds.

### The arithmetic input and its application

I checked the moving-binomial part of v56 through (3) and its selected evidence.
Here \(n\ge n_*(d,3)\ge4^d\) allows a fixed positive \(\kappa\) in \(n\ge d^{1+\kappa}\).
For \(H=n\mu/d\), Voutier and the embedding determinant bound \(\delta_E\le\log [E:\mathbb Q]+4\mu\) for two conjugates make both \(\log(2n)\) and the field cost with exponent \(\kappa/4\) negligible compared with \(H\).
Indeed the field degree is at most \(d^2\), and the row bound uses a basis selected from integral products, whose index can only increase the determinant.
For nonzero \(a,b\) of the stated heights, \(h(a/b)=o(H)\) excludes \(\alpha^n=a/b\).
In v45 the triple \((\alpha^n b,-a,-z)\) has height at least \(H-T\) and radical at most \(2T+R_K(z)\), with \(T\le h(a)+h(b)\).
The equal-field triple theorem has exceptional polynomial one.
Sending its tolerance to zero after the limit and using the upper norm bound gives \(R_K(z)\sim L_K(z)\sim H\), including at fixed degree.

The equal and inverse embeddings in v56 compare ratios by a determinant and by inversion respectively.
For the remaining pairs a multiplicative dependence forces equal absolute exponents by height and then a forbidden identification of powers, possibly after inversion.
For \(j\ne0\), AV12 on \(\xi,\xi^i\psi^j\) gives the lower bound \(1/(d(33600\log(3d^2))^{36})\) for the second height.
After multiplication by \(n\) this dominates the moving coefficient costs, as does \(|i|H\) when \(j=0,\ i\ne0\).
Thus the monomial divergence used in v56 holds for every fixed nonzero exponent pair.

The field generated by the two moving quotients in the ultraproduct has evaluations respecting each fixed sum and product eventually.
Nonzero denominators survive and the usual height inequalities give the required bound for each fixed rational expression.
In transcendence degree one the two singleton charts give determinants \(1,J\) with \(J\ne0\) by separability.
Placewise maximization costs only the nonunit supports of the moving coefficients, of weight \(o(H)\).
It forces \(h(J)=o(H)\).
A transcendental \(J\) would give a fixed equation for \(X\) with specialized coefficient heights \(o(H)\) and nonzero leading term, contrary to \(h(X)\sim H\) by the root bound.
For algebraic \(J\), differentiating a shortest relation divided by a term forces each remaining monomial to have zero differential, contradicting divergence.
In dimension two the complementary chart has determinant \(XY/((1-X)(1-Y))\).
At common positive orders \(s,t\) the single charge leaves \(s+t-1\ge\min(s,t)\).
The original chart elsewhere and the factors restoring the integral binomials cost \(o(H)\).
A violating subsequence would preserve a positive relative loss along its ultrafilter.

For (3) in v56 the degree is fixed first.
In the normal closure the absolute ramification index in the denominator of each transported order cancels against the same factor in the weight of the averaged minimum.
Off the finitely many discriminant primes inertia fixes all roots, so the orders are integers there.
The ideal excess pays for repetitions, the pair comparisons exclude unrelated simultaneous entries, and the mean absolute difference of inverse entries is \(o(H)\) in the self-dagger case.
These discards cost \(o(n\mu)\) for fixed \(d\), including the bounded truncated mass at the omitted primes.
Uniformity over moving pairs follows by the subsequence criterion.
Finiteness at each degree then permits a common threshold at tolerance \(2^{-3d}\).
This use requires the actual ineffective threshold.
The lower bound \(4^d\) alone would not justify (12).

For every returning pair, \(B_j=\alpha^n y_{n+j}-y_j\) with integral carries of height at most \(\log(2n)\).
A zero carry leaves norm at most \((2n)^d\), including the case of two zeros under the score convention.
Otherwise take \(a=y_j,\ b=y_{n+j}\) in v56.
The prescribed order is \(e=2\) precisely when \(Q(a)=Q(b)\), since \(Q(a/b)=1\) is the self-dagger condition.
All other such pairs have \(e=1\).
The difference between \(\log\operatorname{rad}W_j\) and \((\log W_j)/e\) is bounded in absolute value by the entire weight of the wrong orders.
Together with the norm error this is within the stated \(E_d(n)\) after normalization and comparison with \(1/e\).
The bound is simultaneous over all returns and starts, with no union loss or largest-fiber assumption.

The intervals in Theorem 3 eventually separate the three cases uniformly.
On returns their frequencies are a continuous linear image of the partition frequencies.
The cheapest preimages are respectively one zero label, a nonzero pair and distinct nonzero labels, with costs \(\log2,\log(8/3),0\).
Mixtures attain the projected minimum, and open and closed inverse images give (5) with both probability conventions.
The mean deficit is \(a+b/2+o(1)\).
Since \(\log(8/3)>(\log2)/2\), its least cost above level \(x\) is approached with \(b=0,\ a\downarrow x\).
The closed minimum agrees, and levels \(\lambda\pm\epsilon\) absorb the uniform error.
Likewise the second event has common open infimum and closed minimum \(\lambda\log(8/3)\) for \(0<\lambda<1\).
This verifies both limits in (6) for the individual block scores.

### Positive measure and strict records

For (13) the proof uses \(0<\mu<\log\theta\), all the other arithmetic conditions of (12), and \(\log|\operatorname{im}\chi|=o(n\mu)\).
It allows \(\mu\) bounded away from zero.
Voutier gives \(1/\mu=O(\log^3(3d))\), so \(E_d(n)/\mu\to0\) uniformly for \(n\ge4^d\) by the eventual decrease of \(\log(2n)/n\).
The per-\(n\) loss in (3) is also \(o(\mu)\), including the list term \(O(\log(2d)/d)\).

The common prefix has \(s/n=\lambda+o(\mu)<1\) eventually and forces at least \(s\) columns into the first case.
Thus the mean is at most \(1-s/n+E_d(n)\).
Conditional on each common prefix the suffix words remain independent and uniform.
Bounding their joint evaluation and color support costs at most \((2n-s)\mu+d\log(8n)+\log|\operatorname{im}\chi|\) in logarithm.
After adding \(s\log2\), the difference from \(2n\log2\) still has a positive linear margin since \(\log\theta<\log2\).
Removing identical pairs therefore preserves the lower probability estimate and gives the right inequality of (13).

A double zero costs two digit charges in \(I\) but accounts for one column in the deficit.
This gives the direction \(z+b/2\ge\lambda-E_d(n)\) in (14).
For \(b\ge c_1\mu\), the excess slope is at least \(c_1(\log(8/3)-(\log2)/2)\) by (3).
For the other case I checked the all-length step of v55 separately.
At multiplicity one C345 v570 gives an absolute positive lower density \(c\min(1,\mu)\) of dissociated positions.
Its contracting quotient has one singular value \(e^{-\mu}\) below one in the indicated metric.
The ordered invertible Gaussian scales and independent tail give the single-digit gain, and lexicographic replacement makes every shattered set admissible.
The binomial count at logarithmic measure at least one and the first dyadic crossing of \(q\mu/e_q\) in \([1,2)\) give the absolute constant, using the extension basis for the \(e_q\) copies.
Restricting a mask of length \(jl\) to \(j\) intervals proves \(a_l/l\ge D_1(P)\) for each fixed \(P,l\).
Once the other bits are fixed each evaluation determines at most one assignment on the mask.
Hence the collision mass is at most \(A(l)/2^l\le 2^{-a_l}\), giving a common \(0<c_1\le1\) at every gap length without any uniform limit in \(P\).

Zero times at distance at most \(d\) force agreement throughout by minimal degree.
Including \(y_{2n}=0\) gives \(r\le1+2n/d\) runs and \(s'=zn+1-r\) forced digit positions.
The two endpoint subsets cost \(O(n\log(2d)/d)=o(n\mu)\) in logarithm.
For a fixed list the remaining gaps require equal evaluations on disjoint pieces.
Dropping the nonvanishing restrictions permits multiplication under the original independent digit law.
Thus \(s'/n\ge\lambda-c_1\mu/2-o(\mu)\), and for \(s'\le3n/2\) the complementary length contributes at least \(c_1\mu/2\) per \(n\).
The excess coefficient \(c_1(1-\log2)/2\) exceeds \(c_1/10\).
For \(s'>3n/2\) the cost already exceeds \(\lambda\log2+(c_1/10)\mu\).
The endpoint sum and the two cases preserve the left inequality of (13).

The bounded-degree coefficient bound at \(M\le2\) gives attainment among all integer competitors.
Strict decrease forces degree \(d\) and rules out a removable zero or any lower-degree factor of positive measure.
Below \(\log\theta<\log2\) the leading and constant coefficients have modulus one, so Smyth applies after monic normalization and gives reciprocity.
For a proper \(L=\mathbb Q(\alpha^j)\) the extensions of any embedding of \(L\) agree in modulus on \(\alpha\).
Their product gives \(\gamma=\mathrm N_{K/L}\alpha\) of lower degree with \(m(\gamma)=\mu/[L:\mathbb Q(\gamma)]>0\), contradicting strict decrease even at equality.
The input retains the whole original \(P\).
In its power basis the final multiplication column recovers every nonleading coefficient up to sign, of rank \(d/2\) on reciprocal directions, including the middle coefficient.
No such recovery is inferred from the three frequencies alone.

For a fixed \(\lambda\), one color and the chosen \(n_*(d,3)\), the gap gives (15) by (13), vacuously if eligible degrees are bounded.
Failure of the gap supplies strict records with \(\mu\to0^+\), contradicting (15) by the other side of (13).
The exact negation of the proposed saving requires, for every \(\epsilon>0\) and every \(d_0\), an eligible record at \(d\ge d_0\) with \(P_\lambda>\exp(-n(\lambda\log2+\epsilon))\).
It would force shrinking measures by (13).
Neither that negation nor a uniform saving follows from these estimates.
The restriction to records in (15) therefore leaves the full Task open.

### Source completeness and extent of reliance

I found adequate identification and support for the inputs used.
I checked the reciprocal allocation against KRW25, arXiv v3, Theorem 1.1 and §3, and the primitive factorization against Hun74, III.6.
KRW25 allows proportional autocorrelations and counts associate classes.
The exact scalar, support and translate bounds were checked in v59 itself.
I used the recorded measure, height and Gaussian source inspections within their stated limits, including the qualitative BV20 bounds with the recorded qualifications.
The finite probability inequalities here use only finite sums.
The mathematical prefixes of C933 v35, v45, v55 and v56 match the digests in R1890, R1978, R1995 and R1996 respectively.
I used only the indicated interfaces of those reviews.
R515 and R535 are self-reviews, and I checked the norm descent and support argument directly.

I accept the equal-field triple theorem and (J) in Ope26u-U001 as external mathematics at statement and applicability depth for revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The unit digest is `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`.
I checked the direct declaration, defining interfaces and its invocation by the solution for relative Theorem B.
Equal fields give degree one and zero relative charge.
A constant rate \(\kappa/4\) meets the cost hypothesis for each function \(C\) since its value at that rate is fixed.
Both lists in v56 are fixed and finite with nonzero determinants, and the eventual bound allows every subsequent place selection.
The generated-field height agrees after extension by the degree sum.
The weight \(ef/[E:\mathbb Q]\) turns a finite logarithm into \(-v_{\mathfrak p}(x)\log\mathrm N\mathfrak p/[E:\mathbb Q]\) and the penalty into one such positive step if any selected coordinate is a nonunit.
Archimedean multiplicities are one or two and there is no infinite-place penalty.

The retained judge and Comparator evidence concerns the solution of SharpHigherABC.
The configuration specifies only the final theorem and the placeholder belongs to the challenge.
There is no distinct challenge comparison for (J) in that evidence.
I made no local replay, transitive Lean audit or independent proof check of the external theorems.
Only the rational prime conclusions and their applications use this input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Translated fibers](../../claims/Yin_C_G0933_v59.md#statement) | Theorem 1, all parameters in (1), including zero, arbitrary height and every integer shift. |
| [Finding](#finding) | [Partitions](../../claims/Yin_C_G0933_v59.md#partitions) | Word law, return, recurrence, zero class, labels, frequencies, costs and scale in (2). |
| [Finding](#finding) | [Empirical rates](../../claims/Yin_C_G0933_v59.md#rates) | Theorem 2, both regimes, variable thresholds, arbitrary colors and both forms of (4). |
| [Finding](#finding) | [Prime scores](../../claims/Yin_C_G0933_v59.md#radicals) | Theorem 3, inputs, windows, zero convention, intervals, (5) and both limits in (6). |
| [Finding](#finding) | [Two differences](../../claims/Yin_C_G0933_v59.md#proof) | Shifts, ranks, (7), Cramer determinants, lengths, support, injection and the exact identity (8). |
| [Finding](#finding) | [Factor count](../../claims/Yin_C_G0933_v59.md#allocation) | Laurent units, content, paired and fixed multiplicities, signs, shifts and the measure bound. |
| [Finding](#finding) | [One observation](../../claims/Yin_C_G0933_v59.md#cost) | Strict coarsening, digit masses, translated fibers, (9) and the uniform conditional bound (10). |
| [Finding](#finding) | [All columns](../../claims/Yin_C_G0933_v59.md#upper) | Integral starts, deterministic union, discarded columns, fresh windows, lists and the error in (3). |
| [Finding](#finding) | [Schedules](../../claims/Yin_C_G0933_v59.md#lower) | Rounding, (11), refinement, return boundaries, coarsenings, diagonal, relative neighborhoods and conditioning. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0933_v59.md#projection) | Uniform (12) also at positive nonshrinking measure, three costs, inverse images and the open and closed optimizations. |
| [Finding](#finding) | [Theorem 4](../../claims/Yin_C_G0933_v59.md#records) | Exact hypotheses, unconditional probability, all of (13), extension beyond strict records and both error estimates. |
| [Finding](#finding) | [Prefix bound](../../claims/Yin_C_G0933_v59.md#prefix) | Ceiling, deficit, conditional support and color count, removal of identical words and the right side of (13). |
| [Finding](#finding) | [Zero runs](../../claims/Yin_C_G0933_v59.md#runs) | Double zeros, (14), all-length bound, both cases for the nonzero pairs, endpoints, disjoint gaps and the absolute saving. |
| [Finding](#finding) | [Uniform criterion](../../claims/Yin_C_G0933_v59.md#test) | Both directions concerning (15), thresholds, one color, vacuity, negation and remaining question. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v59.md#origin) | Motivation from earlier incidence and relative norm estimates, distinct from the proof premises. |
| [Finding](#finding) | [Source limits](../../claims/Yin_C_G0933_v59.md#scope) | Attribution, actual uses of v55 and v56 and boundary of formal evidence. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention, total logarithm and unrestricted scope. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the two alternatives compared with (15). |
| [Finding](#finding) | [Route scope](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation for the original polynomial and simultaneous returns. |
| [Finding](#finding) | [Rank setting](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and degree preservation in the record application. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank, middle coefficient and the limit of compressed observations. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation boundary only. |
| [Finding](#finding) | [v4 dependence](../../claims/Yin_C_G0933_v4.md#binomials) | Torsion quotient and inverse partner only. |
| [Finding](#finding) | [v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Dependence argument only. |
| [Finding](#finding) | [v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict minima, all competitors, power degrees and shrinking sequences. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the strict-record argument only. |
| [Finding](#finding) | [v45 heights](../../claims/Yin_C_G0933_v45.md#statement) | Nontorsion units, scale and sequential uniformity. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v45.md#weights) | Normalized principal weight, radical and excess. |
| [Finding](#finding) | [Extension formulas](../../claims/Yin_C_G0933_v45.md#proof) | Generated ideal, averaging and extension by local degrees. |
| [Finding](#finding) | [v45 (4)–(6)](../../claims/Yin_C_G0933_v45.md#field) | Equal-field triple, two-generator determinant, Voutier and domination of the logarithmic errors. |
| [Finding](#finding) | [v45 (8)–(9)](../../claims/Yin_C_G0933_v45.md#difference) | Nonzero moving difference, triple radical and lower and upper norm estimates. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected field and difference estimates for v56 and (12). |
| [Finding](#finding) | [v48 inertia](../../claims/Yin_C_G0933_v48.md#ramification) | Distinct reductions and inertia order via The26b, Tags 09EC, 09ED and 09EE. |
| [Finding](#finding) | [v48 selection](../../claims/Yin_C_G0933_v48.md#decision-prime-orders-of-three-terms) | Inertia calculation only. |
| [Finding](#finding) | [v51 evaluation](../../claims/Yin_C_G0933_v51.md#proof) | Cofinite extension, representatives, height of fixed expressions and differential rules. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Specialization and Jacobian interface only. |
| [Finding](#finding) | [v54 degree convention](../../claims/Yin_C_G0933_v54.md#degrees) | Containing degree in AV12 before powering. |
| [Finding](#finding) | [v54 field cost](../../claims/Yin_C_G0933_v54.md#field) | Two-generator case of (15). |
| [Finding](#finding) | [v54 prime cost](../../claims/Yin_C_G0933_v54.md#shared) | Comparison of simultaneous vanishing with one penalty only. |
| [Finding](#finding) | [v54 selection](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Field bound and comparison scope only. |
| [Finding](#finding) | [v55 incidence rates](../../claims/Yin_C_G0933_v55.md#color-cost) | Context of (27) and provenance only. |
| [Finding](#finding) | [v55 (29)](../../claims/Yin_C_G0933_v55.md#largest) | Absolute lower bound on the loss from the largest mass, including the argument at every positive length. |
| [Finding](#finding) | [v55 selection](../../claims/Yin_C_G0933_v55.md#decision-incidences-on-one-return) | Selected largest-fiber argument only. |
| [Finding](#finding) | [v56 binomials](../../claims/Yin_C_G0933_v56.md#statement) | Moving nonzero integral coefficients, height, all powers, (1) and the embedding comparisons in (2). |
| [Finding](#finding) | [v56 (3)](../../claims/Yin_C_G0933_v56.md#long) | Common threshold at C equal to three, exceptional rational orders, norm error and radical. |
| [Finding](#finding) | [v56 norms](../../claims/Yin_C_G0933_v56.md#proof) | Nonvanishing, extension, normalized excess and comparisons at equal and inverse embeddings. |
| [Finding](#finding) | [v56 quotients](../../claims/Yin_C_G0933_v56.md#escape) | Monomial divergence, one-dimensional Jacobians and escape from fixed curves. |
| [Finding](#finding) | [v56 common orders](../../claims/Yin_C_G0933_v56.md#gcd) | Two complementary functions, one penalty and the passage back to binomials. |
| [Finding](#finding) | [v56 rational primes](../../claims/Yin_C_G0933_v56.md#rational) | Transported orders and weighted identities (7) used at fixed degree. |
| [Finding](#finding) | [v56 threshold](../../claims/Yin_C_G0933_v56.md#threshold) | Unramified orders, inverse pairs, uniformity in moving coefficients and order of limits. |
| [Finding](#finding) | [v56 selection](../../claims/Yin_C_G0933_v56.md#decision-rational-prime-orders-on-sliding-blocks) | Adopted binomial proof through (3) and its external inputs. |
| [Finding](#finding) | [v56 product](../../claims/Yin_C_G0933_v56.md#words) | Comparison with (4) only, including its different sampling law and counting across blocks. |
| [Finding](#finding) | [v56 relative norm](../../claims/Yin_C_G0933_v56.md#relative) | Earlier conditional estimate (10) as motivation only. |
| [Finding](#finding) | [C281 statement](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer, every positive length and total measure. |
| [Finding](#finding) | [C281 setup](../../claims/Yin_C_G0281_v1.md#argument) | Binary sums in the original degree. |
| [Finding](#finding) | [C281 (1)](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Strict cell injection and absolute centered support bound used twice. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Support bound and self-review only. |
| [Finding](#finding) | [C231 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit norm, degree drop and embedding multiplicities in (17)–(19). |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Relative norm descent and self-review only. |
| [Finding](#finding) | [C345 v570 density](../../claims/Yin_C_G0345_v570.md#statement) | Existence and absolute lower bound at multiplicity one. |
| [Finding](#finding) | [Contracting quotient](../../claims/Yin_C_G0345_v570.md#matrix) | Defect, ordered scales, finite word entropy and qualitative gain. |
| [Finding](#finding) | [Dissociated positions](../../claims/Yin_C_G0345_v570.md#shattering) | Minimal representatives, section induction and binomial bound. |
| [Finding](#finding) | [Power transfer](../../claims/Yin_C_G0345_v570.md#powers) | Field multiplicity and dyadic crossing for the absolute linear bound. |
| [Finding](#finding) | [Density selection](../../claims/Yin_C_G0345_v570.md#decision-unrestricted-density-reviewed) | Selection of the lower estimate and its review. |
| [Finding](#finding) | [C345 v567 classes](../../claims/Yin_C_G0345_v567.md#period) | Basis over the powered field and disjoint copies at multiplicity one. |
| [Finding](#finding) | [Class selection](../../claims/Yin_C_G0345_v567.md#decision-ternary-mask-density-reviewed) | Selection of the powered basis argument only. |
| [Finding](#finding) | [R1996](Yin_R_G1996_v1.md#finding) | Independent coverage of v56 through (3), including moving coefficients and source limits. |
| [Finding](#finding) | [R1996 Jacobians](Yin_R_G1996_v1.md#heights-and-the-two-uses-of-the-jacobian-inequality) | Both dimensions, specialization, poles and one charge. |
| [Finding](#finding) | [R1996 threshold](Yin_R_G1996_v1.md#rational-orders-and-the-threshold) | Rational order discards and common eventual bound. |
| [Finding](#finding) | [R1996 evidence](Yin_R_G1996_v1.md#records-and-evidence-limits) | External checks and limits for the direct Jacobian theorem. |
| [Finding](#finding) | [R1995](Yin_R_G1995_v1.md#finding) | Independent binding to the all-length part of (29). |
| [Finding](#finding) | [R1995 largest mass](Yin_R_G1995_v1.md#the-exact-coloring-rate) | Dissociation, conversion to natural logarithms and every finite length. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of v35 (9). |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Strict decreases, descent and preservation for every power. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent coverage of v45 ideal weights, field estimates and (8)–(9). |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the C281 support count. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 norm descent. |
| [Finding](#finding) | [R562 v707](Yin_R_G0562_v707.md#finding) | Independent evidence for C345 v570 at multiplicity one, including Gaussian and dyadic steps. |
| [Finding](#finding) | [R562 v704](Yin_R_G0562_v704.md#finding) | Independent coverage of the powered basis argument. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent observation and rank scope. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent evidence for the unique inverse partner. |
| [Finding](#finding) | [R1988](Yin_R_G1988_v1.md#finding) | Independent evidence for unramified primes off the discriminant. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent coverage of evaluations and the external Jacobian statement. |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent checks of the containing degree, determinant and single penalty. |
| [Finding](#finding) | [KRW25 edition](../literature/KRW25/readme.md#edition) | Preprint version and page correspondence. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable integral, leading coefficient and invariance under Laurent monomials. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, hypotheses and strict reciprocal threshold for factors and records. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithm, total measure, multiplicativity and absolute height. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [BV20 qualitative bound](../literature/BV20/Yin_U001.md#bv20-u001) | ArXiv v4, qualitative positivity and monotonicity at two. |
| [Finding](#finding) | [BV20 Gaussian scales](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9 for independent convolution at invertible ordered scales. |
| [Finding](#finding) | [BV20 qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | Product truncation, small smoothing parameter and absence of a certified numerical constant. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer orders, residue degrees and normalized valuations. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Degree sum for separable extensions, decomposition and inertia in number fields. |
| [Finding](#finding) | [AV12 edition](../literature/AV12/readme.md#published) | Published pagination for the height product. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision, direct Jacobian input and final statement. |
| [Finding](#finding) | [Equal-field theorem](../literature/Ope26u/Yin_U001.md#equal-field) | Triple with degree one over the base, exceptional polynomial one and no relative charge. |
| [Finding](#finding) | [Heights and radicals](../literature/Ope26u/Yin_U001.md#normalization) | One degree divisor, finite orders and embedding multiplicities. |
| [Finding](#finding) | [Theorem B evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external comparison, challenge and solution distinction. |
| [Finding](#finding) | [Jacobian statement](../literature/Ope26u/Yin_U001.md#jacobian) | All hypotheses of (J), quantifier order and applicability to both lists in v56. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Constant rate, evaluation laws, height, weights and single penalty. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Direct use in the solution and lack of a separate challenge comparison. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | Identification of the available judge and Comparator records. |
| [Finding](#finding) | [KRW25 Theorem 1.1](../../literature/pdf/KRW25--arxiv-v3.pdf#page=5) | Rational Laurent associates and the unpaired count in its equation (2). |
| [Finding](#finding) | [KRW25 §3](../../literature/pdf/KRW25--arxiv-v3.pdf#page=13) | Pages 13–14, proportional products, paired exponent totals and conjugate classes. |
| [Finding](#finding) | [Hun74 III.6](../../literature/pdf/Hun74.pdf#page=188) | Printed pp. 162–164, Lemmas 6.11–6.13 and Theorem 6.14 for the integers and rationals. |
| [Finding](#finding) | [AV12 Corollary 1.6](../../literature/pdf/AV12--published.pdf#page=5) | Printed p. 359, product at rank two in a containing field. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, determinant bound through v45 and its reviewed calculation. |
| [Finding](#finding) | [Sut21c principal norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 via the checked v45 interface. |
| [Finding](#finding) | [Sut21c extension](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 via v45 and R1978. |
| [Finding](#finding) | [Sut21c absolute norms](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 via the same recorded evidence. |
| [Finding](#finding) | [Jacobian declaration](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, theorem and immediate proof term. |
| [Finding](#finding) | [Jacobian proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, field cost and quantifiers over evaluations, bases, tuples and selections. |
| [Finding](#finding) | [Local charge](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, evaluation laws, step and penalty. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, scaling of the differential. |
| [Finding](#finding) | [Generated field](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, joint degree and absolute height after adjoining one. |
| [Finding](#finding) | [Local norms](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values and weights. |
| [Finding](#finding) | [Relative terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Field discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, degree normalization. |
| [Finding](#finding) | [Tuple normalization](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, projective height and unequal valuations. |
| [Finding](#finding) | [Theorem B proposition](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field, quantifiers and estimate. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, immediate interface with the Jacobian theorem. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, theorem statement and invocation of the direct proof input. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 50–64, separate specification with placeholder. |
| [Finding](#finding) | [Comparator scope](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Theorem name and permitted axioms. |
| [Finding](#finding) | [Judge evidence](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported solution kernel checks and exit. |
| [Finding](#finding) | [Comparator evidence](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, separate exports, solution acceptance and exit. |
