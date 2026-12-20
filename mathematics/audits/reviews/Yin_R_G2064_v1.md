---
author: Yin
---

# Independent review of the Salem trace construction and the spectral comparison in C147 v244

## Finding

At 2026-12-20T19:27 UTC I found the full argument of [C147 v244](../../claims/Yin_C_G0147_v244.md#statement) supported at its stated scope, including (1)–(14).
I found no mathematical gap and no unresolved source requirement for these conclusions.
The strict separation for positive marked mass in (5) concerns the specified late record families and the positive reflected term of (10.14).
It supplies no upper bound for \(J\) and settles neither alternative for the positive total logarithmic Mahler measures of all nonzero integer polynomials.
This is a key-step review without an adoption or Task completion decision.

I reviewed for Sheng Yin as a separate Codex agent in an isolated context with no role in developing or repairing the proof.
I checked the entire working file through line 634 before any later decision, with SHA-256 `29C2F37C98E26700941D7892AABA54A4109784A4394D9E2F861F09C9C03EAD95`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed initial findings from the candidate, the necessary mathematical bodies and original spectral passages before consulting previous findings.
I then checked the applicable source units, decisions and review bindings.
The predecision texts of C147 v238, v229 and v226 match the digests in R2058, R2046 and R2040 respectively.
I used prior coverage for the unchanged inputs only and checked the new applications here.
I treated the strategy reference as provenance outside the assigned mathematical inputs.

### Simultaneous construction and splitting group

Inversion on the simple roots of \(F\) has no fixed point, and the quadratic over each trace together with irreducibility gives \(h\) distinct conjugate traces.
The identity class for the fixed Galois field \(D\) in the counting formula of KW22 permits excluding the finitely many forbidden primes when choosing \(\ell\).
Separability of \(\bar f\) at \(q,r\) puts all its roots in unramified local extensions, so \(D\) and every subfield are unramified there.
For the auxiliary unramified extension, a monic lift of a residue generator's irreducible polynomial gives a root whose residue degree already reaches the degree bound for the field extension.
Thus the ramification index is one, with the rational prime as uniformizer.

With \(F,Q\), the sign and unit congruence conditions and the three primes fixed, \(S=he\log\ell\) tends to infinity.
The positivity of \(A(Q)\) in v238 uses the strict reversed comparison at an exterior root and the nonzero integer resultant, allowing repeated factors of \(Q\).
Comparison with \(k+4h\) bounds the amplitude between \(\exp(-b m(F)/(2h))k^9\) and \(\exp(2A(Q)-b m(F)/(2h))(k+4h)^9\), where \(b\) is the offset of v238.
The target logarithms still sum to \(S\), and the same finite-index unit lattice balances them with the prescribed real signs and fixed reduction.
The interpolation bounds depend on the fixed nodes and the bounded logarithms, independently of the offset.
Hence the offset can be fixed in \(4h\mathbb Z\) above the degree and spanning thresholds, with \(p-1=(kn+b)/2\) divisible by \(2h\).
This preserves the signs at real nodes and makes \(p\) odd.

The power-basis representative \(A\) is coefficientwise divisible by \(\ell\) and invertible modulo \(f\) after reduction at either other prime because \(\epsilon\) is a unit of \(\mathbb Z[\theta]\).
For \(b=q,r\), coprimality with the fixed modulus gives exactly \(b^{-2i}\) as the fraction divisible by a specified square of an irreducible of degree \(i\) when the combined degree fits.
Otherwise counting all multiples gives at most \(b^{d_0-2i}\), including zero possibilities when \(2i>N\).
The resulting first geometric sum is at most \(1/(b-1)<1\) and the tail tends to zero uniformly for fixed \(b,d_0\).
At \(q\) the choice of \(a_0\) is possible by the degree bound, the two residue requirements on \(B_q\) are coprime unit conditions, and varying \(V\) by a constant times \(q\) changes \(g_0(a_0)/q\) modulo \(q\) with nonzero slope.
At \(r\) a single sufficiently large odd \(t\) works for every possible \(A\).
The second modulus has fixed degree \(h+t\) even as \(\bar B\) varies.
The condition on \(\bar S\) separates its roots from both other factors, and monic quotient lifts preserve \(S^2B\equiv A\bmod f\) exactly, with \(S\) now denoting the auxiliary polynomial at \(r\).
At a lifted root of \(S\), the congruence modulo \(r^2\) gives exact valuation \(\log r\) since \(f\) evaluates to a unit there.

All three requirements prescribe the lower coefficients of the same monic quotient of degree \(p-h\) over pairwise coprime moduli.
The reciprocal difference still vanishes at zero and at every root of \(F\), and its coefficient of degree \(2p\) is zero.
Dividing by \(\ell q^2r^2 XF\) leaves the same real symmetric space as in v238.
The triangular trace transformation preserves the full composite congruence.
At every torsion point some member of the symmetric list has nonzero evaluation because the central monomial belongs to its span.
The excluded fraction is \(O(k^4)/(k^6+1)\), and the circle error remains \(O(k^7)|Q|^k\) for the fixed modulus, independent of the chosen representative.
The normalized error on the circle is therefore \(O(k^{-2})\).
The alternating signs give \(p-1\) interior trace zeros and monicity gives the last one above two.
Integral factors must keep both off-circle roots together by their constant terms, and torsion exclusion rules out every remaining factor.
The phase derivative, midpoint errors including the cyclic gap, and the linear coefficient estimate in v238 retain (4)–(5) there and its score limit (10).
This gives outputs for every sufficiently large exponent without requiring every large degree to occur.

I count the residue roots geometrically, over a splitting residue field as in the local argument.
Simple roots lift by the unit-derivative case of Conrad's Theorem 9.1.
At each double root the two-factor correction map is bijective by division modulo the first factor, and the quadratic error at precision \(j\ge1\) vanishes modulo \(b^{j+1}\).
Completeness therefore gives the quadratic factor even over the enlarged unramified integers.
Its complement is a unit at the chosen center, so the constant coefficient in the centered quadratic has valuation \(\log b\) and the linear coefficient has valuation at least \(\log b\).
Since \(b\) is odd, completing the square gives a ramified pair of difference valuation \((\log b)/2\).
At \(q\) all other roots and \(D\) lie in the unramified field after enlargement, so the sign change restricts to a transposition over \(D\).
No independence of the quadratic extensions at \(r\) is required.

At \(\ell\) the full Frobenius orbit of length \(p-h\) exists by the proper-subfield count in v238 and is disjoint from the \(h\) linear roots.
Distinct reductions and the decomposition-group lift give the claimed cycle on the actual roots.
A block containing a fixed point is preserved by the cycle and cannot meet its long orbit of size greater than \(p/2\) in a proper block system.
The common block size would divide both \(h\) and \(p\), forcing singletons.
The action over \(D\) is normal in the absolute action by Galois restriction.
Consequently it contains the edge transpositions of the conjugate graph, whose components are blocks and cannot all be singletons.
Path conjugation now gives every transposition and proves both symmetric group assertions.

### Places, heights and the coefficient frame

The norm identity gives \(\log|\operatorname{Res}(f,g)|=hc\), whence the stated \(J\) and \(2J<\Theta<3J\) in the strict record window.
At each place the sum over \(j\) of the nonnegative valuations of \(\theta_i-y_j\) is \(c\) over \(\ell\) and zero elsewhere.
Exactly one term can be positive over \(\ell\) by squarefreeness, and it must take the full value.
The local degrees in \(E\) sum to its degree over each rational prime and are equal by Galois conjugacy, so transport of a fixed place is uniform with weights \(n_v\).
For a fixed restriction to \(D\) the extensions form a coset of a group surjecting onto \(S_p\) on the \(y_j\).
This gives \(1/p\) for any specified match and the inclusion probabilities \(h/p\) and \(h(h-1)/(p(p-1))\) for one and two distinct labels.
The same transport at \(r\) puts a fixed label among the paired roots with probability \(1-t/p\).

I compared (2) and the displayed difference with the original (10.6), (10.7) and (10.14) of Ope26w.
The source coefficient field is \(K\), possibly nonnormal, and \(\delta_{v,\sigma}\) is the valuation with \(\nu_v(b)=\log b\) of the different of the completed image of \(\sigma K\) over \(\mathbb Q_b\).
The finite height term vanishes for each integral row with first entry one.
A single real metric makes the height invariant under conjugacy, so the mark sum is \(H_L(y_1)R_1\).
The source uses \(b_\sigma^2 C_{P_\sigma}(a)=C_{P_\sigma}(a_\sigma)\) for positive factors, with zero factors omitted.
All conjugations induce the same involution on the orbits since their pairwise products belong to the normal subgroup defining those orbits.
The positive reflection integrates over the full square with factor \(1/4\), and the orbit sum is multiplied by \(1/(2m)\).

The masses use \(\gamma^{-1}P_{\gamma|K}\) before evaluation with divisor \([E:\mathbb Q]\), while the flags contribute \(n_v w_v\) to their own lines.
If \(K\subseteq D\), varying the extension of a fixed embedding on the right by the subgroup fixing \(D\) distributes its inverse images uniformly over the \(p\) conjugates.
These lines are disjoint from the flags, and each marked line has mass \(R_1/p\).
For general \(K\) stability remains a separate hypothesis of the source theorem, with equality allowed.
The candidate bounds the expressions without invoking that theorem.

At the slot \(u=b^jz\) the two evaluations act by \(\vartheta\varphi^j\) and the chosen local image of \(\sigma\).
The flag matrix has determinant one, and multiplying by its inverse gives the row \((1,Y_\sigma-\sigma\alpha_v)\) after evaluation.
The two brackets give shifts \(\pm uw_v/2\) there, and the discount satisfies \(b^{-j}dR(z)=dR(u)\).
The algebraic lifts are unique in the localized thickenings by separability and successive square-zero lifting.
Regularity of the kernel generator makes the layer output unambiguous after the earlier layers vanish.
Lemma 10.3 gives independence of the sum of discounted pivots under admissible interleaving, although individual pivots can depend on it.
Monotonicity and common translation give continuity for real shifts.
For each fixed test, at all sufficiently large primes there is at most one active shift per orbit, the fields are unramified and all weights vanish.
The separate Witt components then admit an integral change to the first coordinate, so the successive kernel powers give zero pivots, with no pair contacts and with different of valuation zero.

The product of one generator per earlier layer kills every earlier request on either test column.
The current division removes its own previous factors, and the remaining discounted valuations count each unordered pair of layers at distinct slots once.
Thus the scalar cost is \(C_v^K\), and subtracting it from \(V_v^K\) before division by \(m\) gives exactly the upper bound (7).
Here \(U_v\) is a scalar substitution and can differ from the zero-weight gain, as (10) shows for a paired mark of order two.
For the \(h\) normalized flag rows, Cauchy–Binet and trace two bound the Gram determinant by one.
Averaging with edge weights \(2/(h(h-1))\) gives \(4H_L(\theta)\ge\log(2(h-1)/h)+2\log|\operatorname{disc}f|/(h(h-1))\).
The discriminant is a nonzero integer and \(h\ge3\), giving the positive \(s_h\) uniformly in \(L\).

### The moment and scalar terms

Away from \(\ell\) the minimum in (7) is \(-uw_v/2\).
Over \(\ell\) it is at most \(\min(uw_v,c)/2\) on a match.
Splitting at \(c/w_v\) gives \(\int\min(uw_v,c)^2\,dR=2cw_v\) for positive \(w_v\), and both sides vanish at zero.
Cauchy–Schwarz then gives a bound of the form \(A\sqrt{w_v}-s_hw_v\) with \(A^2=(c/2)\int H_v^2\,dR\), yielding (8).
For each choice of the flag the matching fiber for label \(j\) occupies at most \(I_j(v)/h\) of the embeddings by equal extension counts.
Cauchy–Schwarz on that fiber gives the diagonal bound, and the full first moments bound the mixed terms.
The \(M_{i,j}\) are independent of \(v\), so (6) applies to these bounds even for place-dependent flags.
Using \((\sum_j M_{1,j})^2\le\mathbb E_\sigma a_\sigma^2\) gives (3) with the stated \(\eta\).
For \(p\ge h^2\) the parenthesis in \(\eta\) is at most two and \(R_2\le(\max a_\sigma)R_1\).
Averaging separate flag choices preserves the bound.
With common marks and orders the matching fraction is at most \(1/h\), and with exchanged roles and common orders it is at most \(h/p\).
Both are below half, so the nonmatches cancel the possible positive part in each case.

The component of a slot is determined by the place of \(K\) and the residue embedding corrected by inverse Frobenius to the power \(j\).
There are \(e_0\) embeddings per component at a fixed shift.
Over the unramified part the conjugate differences of a uniformizer multiply to its polynomial derivative.
The interpolation trace identity gives a unimodular pairing of the power basis with the same basis divided by the derivative, and reduction to the residue trace gives the perfect pairing for the unramified part.
Thus the equal-shift row sum including zero orders as potential partners is \(b^{-j}\delta_{v,\sigma}\).
The pair inequality \(2ab\le a^2+b^2\) gives exactly the allowance from the different in (2) for \(C_v^K/2\), including wild ramification.
On an interval of ratio at most three, only consecutive dyadic shifts can contribute at distinct shifts on a set of positive measure.
For the larger shift \(j\) the normalized cross matrix has entries \(1/e_0\) within each component and zero elsewhere, with both marginal sums one.
Proportionality factors out \(a(u)a(u/2)\), so the remaining pairing costs at most \(\sum_\sigma b_\sigma^2\).
Conversion to \(dR(u)\) and summation of the weights at places over \(2\) give (9).

### The loss at the paired roots

Since \(r>3\) and \(K\) is unramified there, each active slot is alone in its component, the contact sum is zero and the different has valuation zero.
Frobenius transport changes the base shift to the evaluated shift, with the discount already absorbed in \(dR(u)\).
The unramified constants include the flag image, and \(y=z_1+\pi\) is a unit since the trace differences are units away from \(\ell\).
I checked the computation with both signs for every order \(a_*\) directly.

In \(A\), the numerator \(rd_1-Z^2\) is in \((\xi)\) by evaluation.
Modulo \(r\) its valuation in the tilt equals that of \(\xi\), so the quotient is a unit.
Consequently \(S'/(\xi_\pm)=A/(\xi)\), both generators are regular by their product in the free algebra, and the evaluated parameter ratios have valuation \(\delta=\nu_v(2\pi)\).
The ring \(S'\) is local since it is finite over local \(A\) and the residual polynomial is \(T^2\).
A unit after evaluation therefore lifts to a unit.
The first column times the required generator powers supplies a nonzero layer value, and elimination on a free kernel gives a principal fractional image and the next free kernel.
For two available opposite layers the increase after imposing the first is the minimum of \(\delta\) and the valuation of the normalized two-row determinant at the second evaluation.
Indeed after clearing the first row the first column acquires the first generator and the second entry of the other row is the determinant up to a unit.
The two evaluations agree modulo \(2\pi\), so this truncated value is symmetric.
The common outgoing kernel is the intersection, which proves invariance under the swaps used here.

At each sign the lifted scalar row maps to the row with \(z_1\pm T\) by uniqueness, since the sign of the evaluation changes as well.
At level \(i\) the matrix in the proof is invertible over \(\mathbb C_r\) and maps two independent copies of the scalar image to the joint image.
Its determinant valuation is \(2i\delta+\nu_v(2\pi)=(2i+1)\delta\).
Elimination over the valuation ring gives a pivot sum equal to twice the scalar pivot plus this determinant valuation.
Invertibility leaves two copies of the next scalar kernel after both requests.
Summation gives \(V'=2V+\delta a_*^2\).
In the other order the second column costs at most \(-x/2\) at each positive layer.
The proposed negative test column kills the positive row exactly and after division gives \(2\pi\) times a bracket of valuation \(x/2\) at the negative evaluation.
The input lies in the lattice since \(x\ge0\), with inverse shifts acting in the localized thickenings.
Thus \(V'\le a_*\delta\), proving (10) also after continuous extension.
For unpaired roots (7) gives a nonpositive contribution.
The fixed-label probability at \(r\) applies separately at each embedding and frequency and the flag height is positive, giving (11) with coefficient \((1-t/p)\log r/4\).

### The archimedean forms and the limits

In (2.3) unequal marks increase the pair contribution relative to equal marks, and \(D_+\) is nonnegative.
All terms in (12) scale by \(1/u_0\) under dilation.
In the reciprocal variable \(dR\) becomes length and the difference kernel with its measures becomes \(ds\,ds'/|s-s'|\).
Since \(H'(T)=-\log T/(T-1)^2\), left compression cannot increase the diagonal cost, and decreasing pair distances can only lower the constant-mark form.
The subdivision formula includes touching intervals with finite pair integrals.
For an indicator of length \(l\), compression therefore gives the stated interval bound.
The overlap and its double are disjoint subsets of the support, with lengths in ratio one to two, so the overlap has length at most \(\min(1/6,l/3)\).
For \(l>0\) the resulting upper bound for \((C_2^0-C)/(2l)\) increases on both sides of \(1/2\), with derivative \(\log((1+3l)/2)/(12l^2)\) above it.
At \(2/3\) this gives \(K_3\).

For general orders the integral of the single-interval logarithm is \(w\log w-v\log v-(w-v)\log(w-v)\) on \([v,w]\).
Subtracting half the outside kernel integral gives the logarithm for the full interval, leaving coefficient \(1/4\) on each unordered squared difference.
That logarithm is nonnegative, and integral orders dominate the indicator differences in square.
The diagonal loss compared with the support indicator is at most \(3\Gamma_0/4\) times the factorial moment by \(i^2-1\le3i(i-1)/2\) for \(i\ge1\).
The overlap costs at most \(\log 2\) times the same moment by the stated product bound, disjointness and the Jacobian \(1/2\).
After division by two the sum of these constants is less than two.
The indicator length is at most the first moment and \(K_3>0\), proving (12) including the empty support case.
Combining the local bounds subtracts \(\eta R_2\) and adds the loss in (11) to the lower bound for the difference.
Since \(U_v=0\) at \(r\), there is no double counting, and separating \(R_2=R_1+(R_2-R_1)\) gives (4).

The unchanged record input uses the first dyadic power with total logarithm in \([1,2)\), preserving the full degree \(2h\) of each strict record.
Under gap failure both \(h\) and the crossing index \(j\) tend to infinity.
The product bound in v229 (8) yields \(T_1(F)\ge B_1(F)\gg\sqrt j\).
The degree tail in v226 allows the \(T_1(F)/5\) choice in v238 with \(n_0\ge jd\).
The factor of degree \(\lceil j^{1/4}n_0\rceil\) retains the strict measure band, dilutes the density error to \(O(j^{-1/4})\) and leaves the score limit \(\gg j^{1/4}\) by additivity of the maximizing side.
For each fixed record all prime choices, the comparison, \(t\) and the offset can precede the exponent limit.
The fixed extra rounding factor merely changes its threshold, so the score, all gaps, \(p\ge h^2\) and \(t/p\le1/4\) can be required simultaneously.

For (13) the truncated angular logarithm has two monotone arcs and variation \(O(\log N)\) on the fixed annulus.
The sum of oscillations on the cyclic gaps is bounded by that variation.
Smearing gives relative density \(1+O(\Delta)\), and the truncated absolute means are uniformly bounded by the bounded positive parts and Jensen's nonnegative mean.
The arclength bound \(O(\rho)\) integrated against \(d\rho/\rho\) up to \(1/N\) costs \(O(1/N)\), including points on the circle.
Each inner trace occurs twice and the two inverse factors together contribute their total positive logarithms, giving \((p-1)m(F)/(hp)\) in the upper bound for \(c/p\).
The exterior term is at most \((\log\tau+O(1))/p\) by the same annulus bound.
Thus \(\eta=o(1)\) in the stated limits, without the extra factor \(h\) needed for \(\Theta\).

The same gap comparison on continuous functions gives the nonatomic cosine law for the inner trace roots.
Along a subsequence where the largest singular value tends to infinity, a limiting expanding direction annihilates at most one row of this law.
After passing to that direction's convergent subsequence, at least two thirds of the transformed rows eventually have norm at least a fixed positive multiple of that singular value, and the rest have norm at least its reciprocal.
The mean logarithm therefore diverges along this subsequence.
For bounded matrices compactness and uniform convergence on the inner interval apply, and the exterior row costs at worst \(O(1/p)\) in the lower bound.
In the upper half-plane coordinates of page 14, with the horizontal parameter negated, the limiting integral is \(\log|w|-\tfrac12\log v\) by the two Jensen factors.
The inequality \(v\le |w|-|w|^{-1}\) is sharp on the imaginary axis.
Differentiating \(\operatorname{arsinh}(v/2)-\tfrac12\log v\) gives the unique minimum at \(2/\sqrt3\), with the value in (14).

I checked the harmonic remainder by summing \(1/(2(k+1)^2)\) from \(k=10\) and the four logarithmic bounds by the indicated rational series and tail.
The stated decimal bounds give \(H_*-K_3>0.02275>1/50\).
A failure of the first coefficient bound arbitrarily late at unbounded constructed degrees for each offending record would give a diagonal sequence contradicting (14) and \(\eta=o(1)\).
The second coefficient exceeds \(3-2-1=0\) once \(t/p\le1/4\) and \(\eta<1\).
Integer orders give \(R_2\ge R_1\), proving (5) uniformly in all permitted tests, with strict separation only asserted for \(R_1>0\).

### Source coverage and limits

I checked the specialized spectral definitions and comparisons in the retained 14 December 2026 edition at the passages bound below, including the local calculations beyond the previous source unit's general coverage.
I used the scalar Witt and evaluation facts at their stated scope and checked the passage to the two signs and all layer orders in v244.
I found no missing source support for these uses.
I did not undertake a proof audit of the global spectral inequality, the foundational external theorems or the full earlier record chain, and did not perform proof-assistant verification.
No result here excludes wider frequency ranges with growing orders, ramification of \(K\) at \(r\), other flag or mark families, varying metrics by embedding or a stronger reflection rule.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap or arbitrarily small positive total logarithms and the separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the record question in this assignment. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full domain including content, leading coefficients and multiplicities, with no degree normalization. |
| [Finding](#finding) | [Question and inputs](../../claims/Yin_C_G0147_v244.md#origin) | Opening mathematical assertions, provenance of the construction and limited role of the spectral theorem. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v244.md#statement) | All trace and prime hypotheses, (1), the score, spectral data, (2), (3) and the bounded-order consequence. |
| [Finding](#finding) | [Comparison window](../../claims/Yin_C_G0147_v244.md#window) | Coefficient restriction at the paired prime, proportional integer orders, entire difference, masses, orbits, constants and quantifiers of (4)–(5). |
| [Finding](#finding) | [Three reductions](../../claims/Yin_C_G0147_v244.md#proof) | Parity, balanced interpolation, uniform squarefree counts, both lifts, simultaneous congruences, rounding and torsion exclusion. |
| [Finding](#finding) | [Splitting group](../../claims/Yin_C_G0147_v244.md#galois) | Unramified base changes, exact pair valuations, single transposition, long cycle, primitivity and normality over the trace splitting field. |
| [Finding](#finding) | [Place counts](../../claims/Yin_C_G0147_v244.md#places) | Valuations at and away from the prescribed prime, transport probabilities (6) and paired fraction at the other prime. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_G0147_v244.md#pivots) | Layer conventions, support, (7)–(8), metric lower bound, moment estimate, mixtures and common-order comparisons. |
| [Finding](#finding) | [Scalar contacts](../../claims/Yin_C_G0147_v244.md#scalar) | Corrected residue components, trace dual, equal-shift cancellation and the dyadic pairing in (9). |
| [Finding](#finding) | [Quadratic pairs](../../claims/Yin_C_G0147_v244.md#quadratic) | Isolation, parameter ratio, interleaving, joint determinant, both column bounds and averaging in (10)–(11). |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_G0147_v244.md#kernels) | Dilation, compression, overlap, integer estimates in (12), reflected sign and assembly of (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v244.md#limits) | Uniform truncation in (13), score scale, all metrics in (14), numerical margin and simultaneous thresholds for (5). |
| [Finding](#finding) | [Consequence](../../claims/Yin_C_G0147_v244.md#scope) | Conditional large score, exclusion for the printed expressions and remaining limits. |
| [Finding](#finding) | [Selected Salem construction](../../claims/Yin_C_G0147_v238.md#decision-salem-trace-prescription) | Selection of the fixed construction and R2058, excluding the separate ray class applications here. |
| [Finding](#finding) | [Trace order](../../claims/Yin_C_G0147_v238.md#statement) | Reciprocal substitution, degree, power basis and total measure. |
| [Finding](#finding) | [Salem prescription](../../claims/Yin_C_G0147_v238.md#salem) | Root configuration, denominator at price one, unit signs and fixed congruence in (2). |
| [Finding](#finding) | [Expanding comparison](../../claims/Yin_C_G0147_v238.md#spacing) | Arbitrary monic expanding comparison and fixed-input rates and cyclic gaps in (4)–(5). |
| [Finding](#finding) | [Balancing](../../claims/Yin_C_G0147_v238.md#proof) | Norm, strict positivity, scale and weighted unit targets with the changed step size. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v238.md#interpolation) | Uniform degree and disk bounds, parity, offset and prescribed values. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v238.md#kernel) | Real span, triangular trace substitution, bounded error and simultaneous increments with the new modulus. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G0147_v238.md#angles) | Sign count, irreducibility, phase spacing and exterior size after the added congruences. |
| [Finding](#finding) | [Score and residue](../../claims/Yin_C_G0147_v238.md#cost) | Limit (10) and the finite-field full orbit for the irreducible residual factor. |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G0147_v238.md#records) | Conditional hypothesis, diluted comparison, absolute errors and ordered choices for (11). |
| [Finding](#finding) | [R2058](Yin_R_G2058_v1.md#finding) | Independent coverage of the unchanged v238 construction and record implication before the new prescriptions. |
| [Finding](#finding) | [Earlier costs](../../claims/Yin_C_G0147_v229.md#statement) | The two charges and the comparison of the one-polynomial and two-row costs at price one. |
| [Finding](#finding) | [Product bound](../../claims/Yin_C_G0147_v229.md#records) | Strict records, degree preservation and (8) as used by v238. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent support for the unchanged cost comparison and product obstruction. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0147_v226.md#statement) | Hypotheses, strict radii, density and unbounded-degree lower bound (1)–(2) used by v238. |
| [Finding](#finding) | [Dyadic entry](../../claims/Yin_C_G0147_v226.md#records) | First crossing, all power degrees and reciprocity, excluding the proposed avoidance condition. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the fixed-input annular realization and record hypotheses. |
| [Finding](#finding) | [Factor lifts](../../claims/Yin_C_G0345_v216.md#lifts) | Coprime correction map only, checked here over the enlarged residue field. |
| [Finding](#finding) | [R562 v216](Yin_R_G0562_v216.md#simultaneous-lifts) | Earlier independent check of coefficient corrections over the original local integers. |
| [Finding](#finding) | [Transpositions](../../claims/Yin_C_G0345_v309.md#two-exterior) | Generation by paths within a connected component only. |
| [Finding](#finding) | [R562 v309](Yin_R_G0562_v309.md#prime-conjugation-quotient-review) | Earlier independent transposition graph argument, with connectivity proved separately in v244. |
| [Finding](#finding) | [Chebotarev](../literature/KW22/Yin_U001.md#kw22-u001) | Identity class for a fixed finite Galois field over the rationals, with finitely many exclusions. |
| [Finding](#finding) | [Kadiri and Wong](../../literature/pdf/KW22--arxiv-v2.pdf#page=1) | Preprint v2, Section 1 first display, counting statement only. |
| [Finding](#finding) | [Simple roots](../literature/Con26e/Yin_U001.md#con26e-u001) | Complete nonarchimedean extensions and the unit-derivative specialization. |
| [Finding](#finding) | [Conrad](../../literature/pdf/Con26e.pdf#page=18) | Theorem 9.1 at statement depth for the simple roots of the reductions and of the auxiliary factor. |
| [Finding](#finding) | [Hensel factorization](../../literature/pdf/The26b/03QD--20261117.html) | Section 59.32, item (f) before Definition 59.32.2, for the rational local integer ring only. |
| [Finding](#finding) | [Local Galois facts](../literature/The26b/Yin_U001.md#the26b-u001) | Residue Frobenius lift and separable degree sum, without imposing global unramifiedness on the ambient field. |
| [Finding](#finding) | [Decomposition group](../../literature/pdf/The26b/tag-09EC-20261015.html#09EC) | Definition 15.114.3 for a chosen maximal ideal over the rational prime. |
| [Finding](#finding) | [Residue action](../../literature/pdf/The26b/tag-09ED-20261015.html#09ED) | Lemma 15.114.4, surjectivity in the finite Galois setting with finite residue fields. |
| [Finding](#finding) | [Degree sum](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6, all places and the complete local case at statement depth. |
| [Finding](#finding) | [Jensen mean](../literature/Hay59/Yin_U001.md#hay59-u001) | Integrable boundary zeros and the real logarithm for the linear factors in (13) and (14). |
| [Finding](#finding) | [Hayman](../../literature/pdf/Hay59--tifr17.pdf#page=8) | Electronic edition, printed pages 1–4, centered (1.2) with the boundary argument and the unit's display qualification. |
| [Finding](#finding) | [Spectral edition](../literature/Ope26w/readme.md#edition) | 14 December 2026 preprint with coincident printed and PDF page numbers. |
| [Finding](#finding) | [Spectral unit](../literature/Ope26w/Yin_U001.md#ope26w-u001) | Identity and recorded extent of the local and coefficient-field inspection. |
| [Finding](#finding) | [Height and layers](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | Height, scalar shifts, measures and the two forms checked against the original. |
| [Finding](#finding) | [Algebraic flags](../literature/Ope26w/Yin_U001.md#algebraic-flags-and-cm) | Coefficient different and scope of the common-order and selected-embedding comparisons. |
| [Finding](#finding) | [Inspection limits](../literature/Ope26w/Yin_U001.md#audit-scope) | Conditional deductions and limits on global proof coverage. |
| [Finding](#finding) | [Ope26w height](../../literature/pdf/Ope26w.pdf#page=7) | Finite-place normalization, common row metric, measures and step partitions. |
| [Finding](#finding) | [Ope26w scalar frame](../../literature/pdf/Ope26w.pdf#page=8) | Tilt, evaluation, Frobenius, kernel, signed shifts, (2.1)–(2.2), interval ratio and diagonal function. |
| [Finding](#finding) | [Ope26w forms](../../literature/pdf/Ope26w.pdf#page=9) | Signs, unordered pairs, full reflected square, reciprocal coordinates and subdivision in (2.3)–(2.4). |
| [Finding](#finding) | [Ope26w algebraic lifts](../../literature/pdf/Ope26w.pdf#page=10) | Pages 10–11, localized layers, elimination, interchange (2.6), continuity and the unramified single-slot calculation. |
| [Finding](#finding) | [Ope26w metric](../../literature/pdf/Ope26w.pdf#page=14) | Upper half-plane expression for a determinant-one real metric. |
| [Finding](#finding) | [Ope26w determinant](../../literature/pdf/Ope26w.pdf#page=15) | Edge constraints and lower-bound direction of (3.2) by the normalized Gram matrix. |
| [Finding](#finding) | [Ope26w column test](../../literature/pdf/Ope26w.pdf#page=17) | Lemma 3.2, product of preceding parameters only, with the coefficient-field calculation checked anew. |
| [Finding](#finding) | [Ope26w components](../../literature/pdf/Ope26w.pdf#page=73) | Pages 73–74, (6.2), unramified constants, decomposition, integral kernel generators and regularity. |
| [Finding](#finding) | [Ope26w contact](../../literature/pdf/Ope26w.pdf#page=74) | Equation (6.3) for distinct components, equal shifts and unequal shifts as specialized on page 196. |
| [Finding](#finding) | [Ope26w pair sum](../../literature/pdf/Ope26w.pdf#page=90) | Equation (6.17) counts unordered pairs with layer multiplicity and base measure. |
| [Finding](#finding) | [Ope26w pivot rules](../../literature/pdf/Ope26w.pdf#page=91) | Pages 91–93, Definition 6.17 and Lemma 6.18(a), free kernels, discounts and extension of the shifts. |
| [Finding](#finding) | [Ope26w joint layers](../../literature/pdf/Ope26w.pdf#page=167) | Signed fractional calculation and Lemma 9.1 for the determinant of the simultaneous image. |
| [Finding](#finding) | [Ope26w parameter](../../literature/pdf/Ope26w.pdf#page=168) | Pages 168–169, (9.5), derivative and different, change of parameter and joint-layer summation. |
| [Finding](#finding) | [Ope26w flags and stability](../../literature/pdf/Ope26w.pdf#page=195) | Pages 194–195, (10.1), Definition 10.1, primitive representatives and the line before evaluation. |
| [Finding](#finding) | [Ope26w coefficient field](../../literature/pdf/Ope26w.pdf#page=196) | Equation (10.6), completed images, corrected residue embeddings, source uniformizers and lifts of marks outside the field. |
| [Finding](#finding) | [Ope26w gain](../../literature/pdf/Ope26w.pdf#page=197) | Equation (10.7) and Lemma 10.3 through page 198, shift signs, discounts, independence of order and relative layer calculation. |
| [Finding](#finding) | [Ope26w unramified frame](../../literature/pdf/Ope26w.pdf#page=198) | Example 10.4 with Frobenius acting on the constants when the shift changes. |
| [Finding](#finding) | [Ope26w positive reflection](../../literature/pdf/Ope26w.pdf#page=200) | Definition of the all-positive form following (10.11), separate from the sharper common-mark option. |
| [Finding](#finding) | [Ope26w flag splitting](../../literature/pdf/Ope26w.pdf#page=201) | Proposition 10.6 concerns finite flag mixtures, while the local bound here follows by averaging. |
| [Finding](#finding) | [Ope26w fixed-field comparison](../../literature/pdf/Ope26w.pdf#page=202) | Theorem 10.9 and (10.14), including stability, proportionality, zero factors, conjugation orbits and the exact printed comparison. |
| [Finding](#finding) | [Ope26w orbit count](../../literature/pdf/Ope26w.pdf#page=203) | Restriction multiplicity and positive reflection coefficient in the proof of Theorem 10.9 only. |
| [Finding](#finding) | [Witt source](../literature/Ope26x/readme.md#edition) | 14 December 2026 edition for the scalar construction underlying Ope26w. |
| [Finding](#finding) | [Compatible roots](../../literature/pdf/Ope26x.pdf#page=7) | Pages 7–9, tilt, valuation and multiplicative Witt lifts in the rational local case. |
| [Finding](#finding) | [Witt evaluation](../../literature/pdf/Ope26x.pdf#page=10) | Pages 10–12, Definitions 2.4–2.6 and Lemma 2.7 for scalar evaluation, the principal kernel and the different convention, with higher layers checked in Ope26w. |
