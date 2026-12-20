---
author: Yin
---

# Independent review of interpolation costs and forced cofactor multiplicities

## Finding

At 2026-12-20T19:56 UTC I found Theorems 1 and 2, the iteration and the dyadic assertions through (15) in [C147 v249](../../claims/Yin_C_G0147_v249.md#statement) supported with their stated quantifiers and constants.
I found no mathematical gap or unresolved source dependency in this scope.
I checked the entire 495-line working file before any later decision, with SHA-256 `34A0F3FC8B796CA41728E889B11D23626BE9F1D5AEE5830EFDA4E2F88A390765`.

I reviewed for Sheng Yin in a separate isolated Codex context with no role in developing or repairing the proof.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical arguments before consulting earlier assessments and review conclusions.
I then compared the source records, selected decisions, findings, relationships and bindings with the uses below.

### Interpolation under a strict degree bound

The cofactor one gives finite upper bounds for every price, and integrality gives nonnegative heights.
The largest integer strictly below the available degree is exactly \(M_a(t)\), including when \(aW\) is integral.
Multiplication by nonzero \(U\) defines a norm whose bounded closed sets are compact in the indicated finite dimension.
The normalization applies to the interpolant itself, so the positive minimum persists when \(Q\mid U\).

Reduction modulo every prime proves primitivity of products, so division of an integral polynomial by a primitive integral polynomial over the rationals yields an integral quotient whenever the remainder vanishes.
For a first polynomial \(Q\) of degree \(n\), the shifted copies of \(Q\) in the Sylvester map contribute \(c_Q^{\deg V}\) in absolute value.
The remaining block is multiplication by \(V\) modulo \(Q\), with eigenvalues \(V(\beta)\) for the distinct roots, including the case of constant \(V\).
In (10) the normalized interpolant for the smaller vector costs the new norm divided by \(|L(\beta)|\).
The difference of allowances supplies \(c_Q^{\deg L}\), so multiplying over the roots and dividing the logarithm by \(an_Q\) gives exactly the increments in (4) at a common exponent.
The restriction \(v_Q=0\) guarantees every denominator is nonzero and the absolute integral resultants are at least one.

At zero the evaluation estimate costs \((ad+M_a(0))m(Q)\) in the logarithm of the product after including both powers of \(c_Q^{-1}\).
Since \(Q\ne F\) and \(m(Q)\ge0\), this gives the finite lower bound in the proof.
For (11) a division of order \(l\) at current degree \(N\) uses only inverse coefficients through \(N-l\), whose absolute sum is at most \(\binom Nl\) by the displayed binomial sum.
Reversal through \(N\) gives the same estimate inside the circle, including at zero.
This calculation applies to complex coefficients, and removing positive integral leading coefficients and enlarging the old allowance both favor the upper estimate for the old cost.
There are \(n_R\) divisions with \(l=av_R\) for each positive increment, giving the stated error by \(N<adx\).
This bound allows increments at \(Q\) itself.

The constant interpolant and (11) from zero bound the costs on each fixed finite box, since \(z\log(\mathrm e dx/z)\) tends to zero at zero.
Adding admissible exponents leaves room for the product of interpolants and can only improve the leading coefficient factor.
The subadditive numerator on denominator multiples therefore gives the infimum as the limit by division with bounded remainder, also on any further progression of multiples.
This justifies taking the limit in (10) and splitting exponents in any fixed rational proportion for convexity.
Bounding the absolute values by \(C\) on the enlarged box gives a convexity bound of \(2C\|v\|_\infty/\eta\) for the forward difference on the original box for the indicated small nonnegative increments.
The opposite difference is bounded by (11), and comparison through coordinatewise minima covers arbitrary pairs up to and including zero faces.
Density on each box and its intersections now gives the unique continuous extensions, convexity and (4) on each finite set of coordinates.

### Both directions of the finite minimum

Primitivity, sign and exact multiplicity of \(F\) give \(H_0=\prod_{Q\in T}Q^{a_0w_Q}\), so \(D(G_0,a_0)<x\) yields \(|w|_d<W\).
The minimum of the two normalized multiplicities at every coordinate clears at a common multiple of the exponents.
For each tested \(Q\) one may select a different witness attaining that coordinate.
Removing the common factors leaves an integral \(V\) of degree at most \(M_a(t)\) with \(Q\nmid V\).
Thus the extra factor in (12) is at most one by the sign of \(\deg V-M_a(t)\) and the nonzero integer resultant.
This proves the upper bound on the minimum in (5), gives \(\Phi_Q(w)\le h_0\) and allows arbitrary extra factors or content in the competitor.
The closed box with the required zero coordinates is nonempty and compact.

For the converse, fix a rational \(t\) and first choose \(a\) to meet the finitely many bounds with error \(\delta\).
The initial strict degree margin gives \(M\ge k\) and \(UK=G_0^{a/a_0}\) gives \(\ell(UK)\le Z\).
When \(K=1\) the initial witness realizes \(t=w\), including the empty support case.

For \(k>0\), interpolation at the simple roots gives a real basis from the first \(n\) monomials in the conjugation-compatible space.
Each further monomial generates a quotient of order exactly \(c\) by the shifted relation and integral primitive division.
Hence the covolume through degree \(sM+n-1\) is \(v_Qc^{-sM}\).
Counting the two real coordinates of a nonreal pair separately gives volume \(A^nc^{-sM}\) for the box since conjugate minima agree.
The strict excess over the covolume forces a repeated class by integrating the translate count, with modulus loss at most \(\sqrt2\) in each complex coordinate.
Irreducibility prevents any zero entry of the nonzero difference.
Coordinatewise multiplication by that tuple is therefore invertible, giving the shifted basis even for the linear factor \(X\).

Conjugate choices and averaging at real roots give real Lagrange representatives with the same evaluations as the integral shifts.
The \(p_\beta^s\) from the weighted norm cancels the inverse power in the lattice estimate, leaving a fixed multiple of \(P_Q^s\).
Division by the prefix before evaluation gives precisely the next kernel even for repeated factors or \(Q\mid U\).
Both representatives fit since \(jk+sM\le NM\) and \(\deg A+n\le k\).
The real weighted norm is bounded by a fixed multiple of \(\ell(UK)^jP_Q^{N-j}\le Z^N\) over the finite list of prefixes within one copy.
There are \(Nk\) quotient directions and \(m_N-Nk+1\) final shifts, also when \(M=k\).
Each integral representative differs from its real counterpart only in later directions.
Successive integer subtractions preserve the diagonal one and leave all later coefficients bounded by \(1/2\), giving (14) and a real basis of integral polynomials.

The two end coefficients and the determinant rows involving \(V\) give the total degree bound \(2+2m+\sum_{Q\in\mathcal E}n_Q\).
The real basis suffices for the test \(X^m+c\) with \(c>1\) outside finitely many exceptions, since \(m>0\) and the reversed roots have different modulus.
Successive interpolation on the grid then supplies an integral choice with both formal degrees attained.
A common root would force a zero Sylvester determinant, so the list of positive-degree factors and all factors reciprocal up to sign are avoided by the additional cofactor.
This fixes the multiplicities on \(T\) exactly and covers the finitely many nonreciprocal exclusions outside \(T\).
The norm bound follows from \(m+1\) coefficients at most \(l\) multiplying the bounds in (14).
With \(a\) and the finite list fixed, \(l=O(m+1)\), so the logarithm of the prefactor divided by \(aN\) tends to zero.
The excess \(2k\) is eventually smaller than \(N(adx-\lceil adx\rceil+1)\).
Choosing \(\delta\) below the requested error and taking \(N\) sufficiently large proves realization, and rational approximation preserving the zero coordinates gives the remaining direction of (5).

### Least multiplicities and exclusion prices

For each \(Q\), forming a coordinatewise minimum leaves the smaller \(Q\)-coordinate fixed and decreases only other coordinates from the corresponding vector.
By (4) its \(Q\)-constraint survives.
Taking the minimum of finitely many coordinate minimizers proves leastness, with the zero vector for empty \(T\).
For \(h>h_0\), (12) bounds the least coordinates by every competitor below \(h\).
Mixing the least vector with \(w\) gives slack at least \(\epsilon(h-h_0)\) in every constraint.
Rational approximation followed by realization within the remaining slack proves the converse infimum in (6), and \(H_0\) itself witnesses zero outside \(T\).
At \(h=h_0\) the equivalence about zero coordinates still follows from attainment in (5) for a singleton.
It does not require a witness of height strictly below \(h_0\).
Removing content, adjusting sign and increasing \(a\) to the exact multiplicity cannot increase either charge, so witnesses with \(h_0<h\) exist for every \(h>b\) and (6) makes the result independent of that choice.

At \(h=b_P>h_0\) the initial cofactor must contain \(P\) and the least vector has zero \(P\)-coordinate.
If the \(P\)-constraint were slack, mixing as above and resetting that coordinate to zero would retain strict inequalities for the others by (4) and for \(P\) by continuity.
Since \(h_0<h\), (5) would then give \(b_P<h\).
Thus the constraint is tight and (6) identifies exactly the strictly higher prices in the increment from zero in (7).
Ties contribute no coordinate.
For a highest price above \(b\) this leaves the zero vector, while at price \(b\) the normalized evaluation of an avoiding cofactor already gives \(A_P(x)\le b\).

For each individual nonreciprocal exclusion, reversal removes its copies without increasing degree, including \(X^*=1\).
Monomial orthogonality and the unchanged circle modulus bound the Euclidean coefficient norm of the new \(k\)-th power by \(\ell(G)^k\).
The extra factor \(\sqrt{k\deg G+1}\) for the coefficient sum has vanishing logarithmic cost per \(ak\).
Hence \(b_Q=b\) there, and (12) at zero for any avoided factor gives \(A_Q(x)\le b_Q\).
The upper bound from \(t=0\) in (5) is uniform in the singleton, so letting \(h_0\) approach \(b\) gives (8) in both directions.
The possible extra cost in (7) concerns the effect of prescribed other factors as quantified by (4).
The argument gives no unconditional strict separation from \(\max(b,A_P(x))\) for an arbitrary lower price.

For the use of v246 (2), any odd resultant excludes \(\mathcal S_2\) by multiplicativity.
Conversely, above the infimum for avoiding \(\mathcal S_2\), the finitely many remaining bad factors of a primitive initial cofactor are individually avoidable by reversal after taking the exact \(F\)-exponent.
Common powering and primitive gcd extraction leave a common divisor with odd resultant and residual factors with no common root.
In the v246 span argument, reduction modulo a maximal-degree member of degree \(m\) against a coprime real combination gives \(m(k+1)\) independent product shifts for \(m>0\), and a last shift gives degree \(km+m\).
Rounding one modulo two in an integral real basis preserves that residue, and the extra degree \(m\) and polynomial norm prefactor disappear in the normalized limit.
For \(m=0\) one may take the remaining cofactor one.
This verifies equality of infima without identifying the two sets of witnesses.

Zeroing the forbidden coordinates in \(w\) preserves feasibility for the allowed list.
Taking the least vector for that list can only improve the omitted tests with forbidden coordinates fixed, proving (9) by (5).
For each simultaneous update \(w_Q\) is admissible and continuity gives a smallest admissible value.
Increasing the other coordinates shrinks the admissible set by (4), so the update preserves order without any monotonicity assumption in the tested coordinate itself.
Iteration from zero increases and stays below every feasible vector.
The old and new iterates have the same limit, so continuity gives each constraint at the limit and hence leastness.
This includes either list being empty and implies no finite termination bound.

### Dyadic levels and the mixed terms

Degree preservation through \(j\) gives the full simple conjugate lists, inverse pairing and doubling of total logarithmic measure.
The positive entry separates all the minima.
Only the finite portion of v225 (9) is used.
The full squaring map on monic coefficient vectors has entries \(c_t^2+2H_t(c)\) with integral \(H_t\), so it fixes residues modulo two and gains one digit from any positive congruence exponent.
Telescoping gives the stated modulus, and the norm of the nonzero integral difference quotient at a root gives the factor \(2^{d(i+1)}\) for \(i<k\).
This gives membership in \(\mathcal S_2\) for every earlier level and the stated contribution in (7) in either order of the pair.

After extraction of all earlier levels, \(H_1\) contributes a nonzero integer resultant.
At a root of \(P_i\) the coefficient at order \(r=as_i\) uses the linear term in each copy of \(P_i\), with no factorial.
The product of absolute derivatives is the absolute polynomial discriminant by monicity.
The binomial expansion bounds each coefficient by the stated expression since every contributing monomial has degree between \(r\) and \(N\).
After multiplication and division of logarithms by \(ad\), the terms from \(F\) and the other levels give at least
\[
  (i+1)\log 2+\log 2\sum_{0\le k<j,\ k\ne i}(\min(i,k)+1)s_k .
\]
Their sum is at most \(h+(D-s_i/d)m(P_i)+a^{-1}\log\binom Nr-(s_i/d)\log|\operatorname{disc}P_i|\).
Replacing \(D-s_i/d\) by \(D\) enlarges this bound.
For \(r>0\) the binomial term is at most \(s_i\log(\mathrm e dD/s_i)\), so replacing the combined discriminant difference by its positive part gives (15).
At \(r=0\) both the binomial logarithm and the derivative contribution vanish.

### Source coverage and limits

The mathematical prefixes of C147 v225, v245, v246 and v247 through lines 605, 497, 366 and 303 respectively match the SHA-256 digests in R2033, R2065, R2063 and R2067 with LF endings and a single terminal newline.
I checked the relevant argument passages and the earlier independent coverage only for the uses below.
The linear cofactor in v247 is a comparison, and no price asymptotic from that example enters the proof.
I checked the cited conventions in the local source units and the strict volume attribution in the edition record.
I compared the power congruence with the retained Mazur–Petrenko statement and the local arguments.
I found the source support sufficient at these scopes without a new audit of the original publications.
I did not inspect strategy material or verify assignment history.

This is an independent key-step review and makes no adoption or completion decision.
The proof gives no bound on the repetitions needed in (3).
Neither the required initial multiple nor uniform control of the coupled costs on towers from shrinking records follows here.
The argument settles neither alternative for positive total logarithmic Mahler measure over all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted alternatives and separate key-step and full-chain review requirements only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question about forced cofactor divisors and powers. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure with leading coefficient and multiplicities, unrestricted degree and coefficients, and both completion alternatives for scope comparison. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v249.md#origin) | Opening claims and mathematical comparisons with v245, v246 and v247 only. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v249.md#statement) | All hypotheses and definitions in (1)–(3), the limit and extension, (4) and (5), including the allowable infinite sets and empty maximum. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v249.md#least) | Leastness, strict heights, equality at the threshold, choice of witness, (6)–(9) and the highest price. |
| [Finding](#finding) | [Dependence](../../claims/Yin_C_G0147_v249.md#proof) | Primitive division, determinant, (10)–(11), both uniform bounds on fixed boxes, subadditivity, convex combinations and extension on zero faces. |
| [Finding](#finding) | [Intersection](../../claims/Yin_C_G0147_v249.md#intersection) | Common exponent, separate choices of witness, integral quotients, nonmonic factor in (12), attainment and the first direction of (5). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0147_v249.md#lifting) | Simultaneous choice in (13), exact prescribed exponents, degree budget, exponential rate and constant quotient. |
| [Finding](#finding) | [Integral basis](../../claims/Yin_C_G0147_v249.md#basis) | Covolume, strict volume, conjugate representatives, repeated factors, filtration, triangular rounding and uniformity in (14). |
| [Finding](#finding) | [Avoidance](../../claims/Yin_C_G0147_v249.md#avoidance) | Formal degrees, nonzero grid test, both lists, exact multiplicities, degree excess, norm overhead, order of limits and completion of (5). |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0147_v249.md#threshold) | Compactness, coordinatewise minima, strict approximation, off-support coordinates, the distinction at the endpoint in (6) and normalization of the initial witness. |
| [Finding](#finding) | [Exclusion price](../../claims/Yin_C_G0147_v249.md#correction) | Tightness after resetting one coordinate, strict support, resultant increments, reversal and both bounds for the supremum in (7)–(8). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0147_v249.md#iteration) | Allowed and forbidden inequalities, equivalence (9), existence of updates, monotonicity, comparison and passage to the limit. |
| [Finding](#finding) | [Earlier levels](../../claims/Yin_C_G0147_v249.md#tower) | Tower hypotheses, pairwise congruence and resultant, contribution to (7), every mixed term, constants and zero case in (15) and final limits. |
| [Finding](#finding) | [C147 v245 formula](../../claims/Yin_C_G0147_v245.md#statement) | Interpolation quantities (3) and their normalization only, without invoking the optimized prime formula. |
| [Finding](#finding) | [C147 v245 polynomial facts](../../claims/Yin_C_G0147_v245.md#proof) | Primitive factorization, integral division, Sylvester determinant, multiplicativity and symmetry in absolute value. |
| [Finding](#finding) | [C147 v245 lattice](../../claims/Yin_C_G0147_v245.md#lattice) | Evaluation indices and the two representatives in (9)–(10), including nonmonic and shared factors. |
| [Finding](#finding) | [C147 v245 rounding](../../claims/Yin_C_G0147_v245.md#rounding) | Repeated prefix spaces, common degree allowance and weighted norms, with the new basis construction checked in v249. |
| [Finding](#finding) | [C147 v246 fixed degree](../../claims/Yin_C_G0147_v246.md#statement) | Theorem 1 with the same \(F,x,D,h\), (2) at modulus two and the single nonreciprocal price. |
| [Finding](#finding) | [C147 v246 individual exclusions](../../claims/Yin_C_G0147_v246.md#proof) | Reversal including \(X\), powers, exact exponent, finite witnesses and primitive gcd for the odd-resultant identity. |
| [Finding](#finding) | [C147 v246 span](../../claims/Yin_C_G0147_v246.md#spanning) | Product span, residue rounding and strict margins for (2), and the earlier perturbation used for comparison. |
| [Finding](#finding) | [C147 v246 division](../../claims/Yin_C_G0147_v246.md#division) | Truncated inverse, reversal, binomial estimate and validity over complex coefficients in (11). |
| [Finding](#finding) | [C147 v246 tower](../../claims/Yin_C_G0147_v246.md#tower) | First nonvanishing coefficient and monic derivative product, with all additional cross factors checked in v249. |
| [Finding](#finding) | [C147 v247 example](../../claims/Yin_C_G0147_v247.md#statement) | One degree-preserving squaring in (1)–(2) as context only. |
| [Finding](#finding) | [C147 v247 multiple](../../claims/Yin_C_G0147_v247.md#bounded) | The displayed cofactor \(1-X\) is linear, independently of the asymptotic price estimates. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | Degree hypothesis compared with the finite range through \(j\) in v249. |
| [Finding](#finding) | [C147 v225 congruence](../../claims/Yin_C_G0147_v225.md#proof) | Full powered lists, telescoping and integral norm in (9) at two for each pair through \(j\), without the rest of the determinant estimate. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for powers of two only. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient polynomials and the gain of one digit, including repeated residues. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Adjacent congruence for the integral companion by closed walks and exterior powers. |
| [Finding](#finding) | [Mazur and Petrenko](../../literature/pdf/MP10.pdf#page=2) | Printed p. 184, Theorem 1.1(ii) for prime two and exponent parameter \(i+1\), statement and applicability only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded Section 1 convention in v1 for the one-variable total logarithm, with leading coefficient, all multiplicities and circle zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions in v1 as made explicit in the unit, with the nonmonic determinant verified locally. |
| [Finding](#finding) | [DGB16 U003](../literature/DGB16/Yin_U003.md#dgb16-length-function) | Primitive principal ideal contraction in the height-one case cited by v245 only. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | Spring 2019 notes, §1.3, Theorems 1.3.1–1.3.2 for attribution only, with the needed strict volume comparison proved locally. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 of v2 for the ordinary polynomial discriminant in degree at least two, without any discriminant estimate. |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent coverage of the v245 definitions, primitive division, determinant, lattice and prefix arguments. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of v246 Theorem 1, individual avoidance, span, division and earlier tower calculation. |
| [Finding](#finding) | [R2067](Yin_R_G2067_v1.md#finding) | Independent coverage of the v247 squaring and linear cofactor comparison only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the powered lists and (9) in v225. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coverage of C911 v1 (3) and the norm calculation. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coverage of the universal coefficient contraction in C904 v244. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Independent coverage of the matrix congruence in C345 v206 and recorded MP10 attribution. |
