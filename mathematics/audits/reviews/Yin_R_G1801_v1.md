---
author: Yin
---

# Independent review of shifted powers and recovery on a dyadic orbit

<a id="finding"></a>
## Recovery, the height comparison and both conditional tests

At 2026-12-15T05:35 UTC I found the full [C0917 v183 argument](../../claims/Yin_C_G0917_v183.md#statement) mathematically supported, including (1)–(8), with the reciprocity convention used in its proof.
The human record author is Sheng Yin.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, author defenses or a prior verdict on v183.
Before inspection I verified the working file's SHA-256 as `EEBF8D64A228530785899FF99D8479E592C571FB9888C619E782DE7010549A33`.
The finding covers lines 1–250 before any assessment append.

I read the assignment, rules, contracts and allocation, then the fixed statement and proof and the mathematical inputs needed for the two tests.
An extract of the auxiliary C0231 v1 also displayed its historical assessment table.
I formed my own findings on v183 before opening prior review files, then compared the applicable findings, checked their bindings and examined the relevant source and erratum issues.
This is a mathematical review without proof-assistant verification or a decision on the Claim or Task.

### Finite places and the height error

The field calculation in C0917 v42 requires only a dyadic exponent for the facts used here.
In particular it works at \(n=4\) and with \(nT\) in place of \(n\).
The translate of \(X^n+1\) by one is monic Eisenstein at two.
The norm of \(1-\zeta\) is two, and for each positive odd \(u\) the quotient \((1-\zeta^u)/(1-\zeta)\) reduces to one modulo \((1-\zeta)\).
Thus each conjugate of \(1-\zeta\) generates that same prime of norm two.
Multiplying all conjugates gives \((2)=\mathfrak t^n\).
The power basis has absolute discriminant \(n^n\), excluding odd index factors.
In the translated basis the nonzero terms of an expansion with rational coefficients have distinct valuation classes modulo \(n\) at \(\mathfrak t\).
Thus an integral element has no dyadic coefficient denominator either.
The odd exponents give all embeddings, and complex conjugation fixes precisely \(K\) by the quadratic equation for \(\zeta\).

Every conjugate of \(w\) is nonreal, so the shifted powers never vanish.
At a pole the valuation of the difference is exactly \(T v_{\mathfrak p}(x)\), and a positive valuation of \(x\) gives a unit difference.
At a dyadic unit both \(x-1\) and \(x+1\) vanish in the residue field, so \(x^T-1\in\mathfrak t^2\) locally, whereas \(1-w\) has valuation one.
This verifies (4) even for fractional inputs.

At an odd supporting prime, \(x\) is a local unit and \(w^n=-1\) gives exact order \(2n\).
The order of \(x\) divides \(2nT\) and fails to divide \(nT\), hence equals \(2nT\).
This determines \(T\), and the reduction of \(\zeta\) also has order \(2n\), determining the class of \(k\).
Disjointness is prime by prime in \(L\).
For the least \(f>0\) with \(p^f\equiv\pm1\bmod 2n\), the automorphism of exponent \(p^f\) fixes \(x\).
On a locally integral fraction it reduces to the \(p^f\)-power map since this holds on the power basis and a denominator chosen to be a local unit stays a unit.
Thus \(2nT\mid p^f-1\).
The order modulo signs is a power of two.
If \(f>1\), one of \(p^{f/2}\pm1\) has valuation one at two and the other is divisible by \(nT\), hence by \(2n\), contradicting minimality.
With \(f=1\) both cyclotomic polynomials split into distinct linear factors modulo \(p\), also at conductor \(2nT\).

For (1), take \(s=(\sigma x)^T>0\) and \(e^{i\theta}=\sigma w\).
The imaginary parts before and after rotation give the two lower bounds \(|\sin\theta|\) and \(s|\sin\theta|\).
The upper bound follows from \(1+s\).
The products of the distances from \(1\) and from \(-1\) are both two, giving product \(2^{2-n}\) for the sines in absolute value.
The finite part of the absolute height is \(\log N\mathfrak b(x)/n\) since the ramification index in the local weight cancels the valuation denominator.
Taking the absolute norm in (4) therefore bounds \(\log ND_{T,k}-nTh(x)\) between \(-(n-2+\epsilon(x))\log2\) and \((n-\epsilon(x))\log2\).
This includes empty odd support and is uniform in all three parameters.

### Uniqueness and coefficient recovery

Put \(s=x^T\) and \(t=y^T\) as in the uniqueness proof.
Equal pairs (2) leave only a power of the conjugation-invariant prime \(\mathfrak t\) in the ideal of \((s-w)/(t-w)\).
Dividing by its conjugate gives an integral unit \(U\) of modulus one at every embedding.
The average of \(\sigma(\zeta)^{i-j}\) is zero for \(0<|i-j|<n\) by the geometric sum on the rotated grid.
Thus the integral coefficient vector of \(U\) has squared length one, so \(U=\pm\zeta^i\).

Since \(k\) is invertible modulo \(2n\), an embedding sends \(w\) to \(\zeta^{n-1}\).
Each positive real \(v\) gives an argument strictly between \(-2\pi/n\) and zero for the ratio in the proof.
The difference of two such arguments stays strictly inside \((-2\pi/n,2\pi/n)\), with no wrapping, even for \(n=4\).
The three grid possibilities pull back to \(1,-w,-w^{-1}\).
The first forces \(s=t\), giving exactly the sign ambiguity because \(T\) is even and \(x,y\) are real.

Interchange the inputs for the inverse exceptional value.
For \(U=-w\), expansion and division by \(1+w\) give \(st-(w+w^{-1}-1)s-t+1=0\), precisely (5).
Here \(s\ne1\).
A prime of positive valuation on \(1+x^2\) makes \(x\) a unit and \(y\) integral by the common denominator.
Since \(4\mid T\), the polynomial divisibility in the proof and (5) give
\[
  0<v_{\mathfrak p}(1+x^2)
  \le v_{\mathfrak p}(1-s)
  \le v_{\mathfrak p}((1-w)(1-w^{-1})).
\]
The numerator norm is at most four.
Its denominator is exactly \(\mathfrak b(x)^2\) by strict valuation dominance at every pole.
Writing \((x)=\mathfrak a/\mathfrak b(x)\) in lowest terms, the product of \(1+(\sigma x)^2\ge2|\sigma x|\) gives numerator norm at least \(2^n N\mathfrak a\,N\mathfrak b(x)>4\).
This excludes both exceptional values without knowing \(\epsilon(x)\).

The polynomial assertions use \(X^dQ(1/X)=Q(X)\), as in line 184 and C0910 v16.
The broader survey convention allowing a minus sign would fail here, since \(X^2-1\) gives the nonreal \(\zeta-\zeta^{-1}\).
With the stated proof convention the centered value is real and nonzero by \(d<n\).
Multiplication by \(\zeta^g\) is an integral unit operation, and the power basis recovers the rational coefficients with their integrality.
The leading coefficient fixes the sign, including for the constant one.
For \(d>0\) the linear evaluation of differences is injective on the entire \(g\)-dimensional perturbation space.
The evaluation therefore has rank \(g\) even for dyadic \(d\), where \(n\) must still exceed \(d\).
The nonlinear pair of ideals retains this information on monic inputs.
The scalar norm alone has no such recovery assertion.

For integral \(Q\), evaluation of the second resultant entry at \(\zeta\) gives \(\zeta^{gT}(x^T-w)\), unchanged on replacing \(k\) by a positive representative.
The first polynomial is monic and reduction of \(x\) at \(\mathfrak t\) is \(Q(1)\bmod 2\), giving exactly (3).
At each odd split prime the derivative \(na^{n-1}\) is invertible, so each lift has one next digit.
The evaluation kernel contains \(\mathfrak p^h\) and both have index \(p^h\), proving equality.
Thus (6) holds at exactly the first \(v_{\mathfrak p}(x^T-w)\) positive levels for that label, including zero levels at an unsupported label.

### Two polynomials and the order of the limits

Both centered values are nonzero algebraic integers even with repeated or common roots, since both degrees are less than \(n\).
The valuation of \(\mathfrak g\) is the minimum of the two, so the denominator of \(a/b\) is \((b)/\mathfrak g\).
The term \(-\log|N_{L/\mathbb Q}b|\) from the embeddings cancels the contribution of \((b)\) to the denominator term, leaving
\[
  h(a/b)=H_n(A,B)-n^{-1}\log N\mathfrak g,\qquad
  0\le n^{-1}\log N\mathfrak g\le V_n(B)\le m(B)+(d_B/n)\log2 .
\]
Here \(V_n\) is the signed grid mean, nonnegative for each polynomial by its nonzero integral resultant.
With \(d_*=\max(d_A,d_B)<n\), the two inequalities of C0147 v202 give
\[
 H_n-H\le (d_*/n)\log2,\qquad H-H_n\le m(A)+m(B)+C_0d_*/n .
\]
I checked the upper comparison by the pencil \(A+yB\), where a zero polynomial occurs for at most one phase and a common upper bound permits integration in either order.
For the reverse comparison the positive interpolation error of a single log factor integrates to \(O(1/n)\).
With mesh \(b_0=2\pi/n\) and angular distance \(\Delta\) from a nonzero root's direction, the near contribution is bounded by the integral of \(\log(1+\pi b_0/\Delta)\) up to \(2b_0\), and the far contribution by integrating \(O(b_0^2/\Delta^2)\).
Both bounds are uniform in the root radius.
The opposite error adds the signed difference \(m-V_n\), and convexity bounds the interpolated maximum from below by the maximum of the interpolants.
Common circle zeros have only integrable logarithmic singularities.
Combining these estimates with (1) gives (7) with an absolute constant, including \(A=B=1\).
The common ideal term matters for pairs, which can lose common factors.

For \(B=1\), \(2H=m(Q)+\|\log|Q|\|_1\) by the positive-part identity.
On the bounded-measure family the error in (7) is uniform, so a bound with one admissible choice per input is equivalent to a bound for every choice.
Boundedness of the logarithmic norm is the fourth bound in C0147 v200 and hence equivalent to all five.
I checked the removal argument at the required scope.
The bounded-height presentation uses the first nonzero integer coefficient for separation, an entropy deficit on the finite retained bands and a discarded tail smaller than the separation margin.
Each step of the descent has finitely many choices and preserves both original specializations until the residuals have no common nontorsion root.
Then the prescribed nontorsion parts survive with full multiplicity, and the bounded signed binomial count controls the whole torsion divisor in \(L^1\).
Here \(Q\) and its full square polynomial are coprime by irreducibility and unequal measures.
Their equal half-degree phases compare the doubling integral with the pair height to within \((\log 2)/2\).

Under failure of the unrestricted gap, removing content and zero roots and using the leading and nonzero constant coefficients gives a positive-measure unit factor below \(\log2\).
Norm descent through a proper power subfield lowers degree and divides the positive log measure by the index of the field generated by the norm in that subfield, since extensions of each embedding have equal moduli.
The endpoint preserves degree under all powers and is reciprocal below Smyth's strict threshold.
For fixed \(u>0\) the least dyadic multiplier \(r\) meeting \(r\mu\ge u\) eventually satisfies \(u\le r\mu<2u\) and tends to infinity.
The full powered polynomial remains a minimum.
For each fixed powered polynomial C0147 v58 gives \((\log S_m)/m\) tending to its doubling integral as the auxiliary dyadic grid size \(m\) grows.
Since \(S_m\ge I_m\), the floor for \((\log I_m)/m\) in v56 gives a lower bound of \(v_2(r)\log2\) less a term tending to zero.
This proves the required lower bound before \(\mu\to0\), without assuming a common rate of root separation.
Thus the bound on first entries in one window suffices.

For (8), maximality gives \(M_0/3<j\mu\le2M_0/3\), so eventually \(j\ge2\) and \(j\to\infty\).
Inversion pairs the full conjugates, giving monic reciprocal \(F_e\) with \(m(F_e)=e\mu\).
The two measures are distinct, so the difference is nonzero.
C0917 v111 (1) holds at \(p=2\) with sum \(3j\mu/2\le M_0<(\log2)/8\).
I checked the fixed-prime implication of its first assertion in (2).
With its normalization \(b'=j/2\), empty selected prime subset and trivial corrections, the compressed Euler list is integral and there are no omitted harmonics.
The negative exterior labels square to positive ones, with unweighted depth \(3j\mu/2\) and signed depth \(j\mu/2\).
The positive signed depth leaves a pole inside the disk in the generating function of the exterior coefficients multiplied by their indices.
Finite Euler support would bound the harmonic sum and hence the exterior coefficients at this input, since the reflected logarithm is integrable.
Such boundedness excludes that pole.
If the difference cost divided by \(b'\) were bounded, at the \(l\)-th occupied index \(N_l\) the radial and reflection estimates would bound one interpolation cost through \(2N_l\) by
\[
 O\left(\frac{m(F_j-F_{j/2})+(1+M_0)(1+l)^2}{b'}\right).
\]
One common bound works eventually for each fixed \(l\), allowing the starting input to depend on \(l\).
Take \(l\) above the resulting uniform mass bound of v110 (2), then \(b'\) large enough for its trimmed endpoint to include \(N_l\).
This contradicts integral mass at least \(l\).
The fixed factor \(j/b'=2\) preserves divergence.
Now (7) and the circle triangle inequality give
\[
 \frac{\log ND_{T,k}(a/b)}{nTj}
 \ge \frac{m(A-B)-\log2-C(1+M_0)}{j}\longrightarrow+\infty .
\]
The lower bound holds simultaneously for all admissible \(n,T,k\).
After fixing \(n\), choosing \(2nT\) above every listed rational prime excludes the entire finite list by splitting, with \(T\) still in the denominator.

At a specified window, failure of the proposed uniform bound means that for every finite bound some eligible first entry has cost above it for **all** allowed choices.
Failure of the existence of a successful window requires this for every \(u>0\).
Divergence on a larger family or failure at one window does not settle that assertion.
At fixed \(M_0\) the negation of the bounded-subsequence test requires an actual shrinking sequence on which the infimum of the normalized cost over the admissible choices tends to infinity.
Equation (8) proves this divergence conditionally and constructs no shrinking sequence.
The required upper estimate and both alternatives of G0001 remain open.

### Sources and limits of reliance

I used the source records below at statement and applicability depth, without a new audit of external proofs or a priority search.
The field attribution in C0917 v42 agrees with the recorded checks of Milne, *Algebraic Number Theory* v3.08, Propositions 3.53 and 6.2.
The power basis verifies the monogenic hypothesis of Sutherland's Theorem 6.14, and the lift in (6) is the simple-root case of Conrad's Hensel theorem, Theorem 4.1.
Both calculations are supplied locally.
The Claim should link these two attributions and the absolute-height convention at their uses.
The shifted ideal \(D_{T,k}\) and its normalized logarithm \(B_{T,k}\) are defined at the statement but lack a marked definition and a concept-index entry at the time of review.
For Jensen's formula a zero at the center can first be factored out, leaving the boundary modulus unchanged.
The total measure and the field-normalized height are distinct throughout.
I found no unresolved mathematical reliance.

I checked the current field calculation and sampling inequalities directly.
For C0917 v42, C0147 v202 and C0147 v199 the current proof prefixes differ in digest from the candidates in R1565, R1478 and R1473 respectively.
I compared the actual arguments at the used scopes, including the later field and grid checks in R1573 and R1798.
The C0147 v200 proof matches R1474.
These comparisons use the proof bodies before assessment history, with LF line endings and one final newline.
The C0917 v111 proof through line 283 matches the digest in R1763 and includes R1693's qualification on earlier mass.
For the fixed prime the omitted term vanishes identically.
I reused the deeper reviewed estimates only at the recorded interfaces.

The torsion-average objection in `mathematics/erratum.md` does not enter (7).
The current DH24b account distinguishes \(1/\bar w\) from \(1/w\), retains coefficient height in the signed estimate and requires admissibility for varying polynomials.
No signed equidistribution bound is used for a positive logarithm.
Neither the padding assertion nor the tensor normalization and characteristic issues supply any premise.
This review leaves the separate strategy and source corrections open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Shifted powers](../../claims/Yin_C_G0917_v183.md#statement) | Full domain, both ideals, coprimality, splitting, (1) and uniqueness from (2). |
| [Finding](#finding) | [Polynomial statement](../../claims/Yin_C_G0917_v183.md#polynomial) | Fixed degree, monicity, rational coefficients, integrality, (3) and scope of comparisons. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0917_v183.md#valuations) | Local fractions, dyadic exponent, (4), exact orders and the two splitting fields. |
| [Finding](#finding) | [Archimedean error](../../claims/Yin_C_G0917_v183.md#height) | All embeddings, product of sines and both normalized bounds. |
| [Finding](#finding) | [Unit ambiguity](../../claims/Yin_C_G0917_v183.md#uniqueness) | Integral orthogonality, strict sector, (5), local divisibility and both norm bounds. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0917_v183.md#recovery) | Sign, coefficient rank, parity, resultant, labelled lifts and multiplicities in (6). |
| [Finding](#finding) | [Pair and limits](../../claims/Yin_C_G0917_v183.md#pair) | All of (7)–(8), constants, choices, both sufficient tests, finite exclusions and loss of common factors. |
| [Finding](#finding) | [C0917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Degree, integer basis, real subfield, ramification and normalization at two only. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | Both inequalities in (1), signed means, nonvanishing and integrated pencil. |
| [Finding](#finding) | [C0147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | One-sided error, boundary zeros and sign of the reverse comparison. |
| [Finding](#finding) | [C0147 v200 window](../../claims/Yin_C_G0147_v200.md#window) | All five bounds, first dyadic entry, degree preservation and conditional divergence. |
| [Finding](#finding) | [C0147 v200 removal](../../claims/Yin_C_G0147_v200.md#removal) | Coprime nontorsion parts, arbitrary torsion factors, multiplicities and uniform length. |
| [Finding](#finding) | [C0911 v1 reduction](../../claims/Yin_C_G0911_v1.md#digits) | Extraction of shrinking units, all-power descent, threshold and full powered measures. |
| [Finding](#finding) | [C0917 v111 divergence](../../claims/Yin_C_G0917_v111.md#statement) | Hypothesis (1) and the first assertion of (2) at prime two without corrections. |
| [Finding](#finding) | [C0917 v111 products](../../claims/Yin_C_G0917_v111.md#data) | First assertion of (5), empty selected prime subset and scale equal to half the exponent. |
| [Finding](#finding) | [C0917 v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integral divisor list, full signs, reflected terms, positive depth and surviving pole. |
| [Finding](#finding) | [C0917 v111 harmonics](../../claims/Yin_C_G0917_v111.md#missing) | The omitted part vanishes for this specialization. |
| [Finding](#finding) | [C0917 v111 difference](../../claims/Yin_C_G0917_v111.md#radial) | Radial estimate, fixed ranks, common cost and order of limits. |
| [Finding](#finding) | [C0917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Return from the half exponent to the full exponent for fixed prime two. |
| [Finding](#finding) | [C0231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Only (17)–(19), preservation of units and termwise reduction. |
| [Finding](#finding) | [C0147 v199 pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) and bounded integer presentation (2) for arbitrary nonzero integral pairs. |
| [Finding](#finding) | [C0147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Boundary zeros, coefficient energy and separation by the first nonzero coefficient. |
| [Finding](#finding) | [C0147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding and both entropy bounds in (4). |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Finite shift sets, choice of thresholds and the low-energy band. |
| [Finding](#finding) | [C0147 v199 relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, restored tails and the two nonzero bounded-length entries. |
| [Finding](#finding) | [C0147 v154 descent](../../claims/Yin_C_G0147_v154.md#descent) | Preservation of specializations through the finite descent to no common nontorsion zero. |
| [Finding](#finding) | [C0147 v126 divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Bounded signed binomial count for all multiplicities, including short supports. |
| [Finding](#finding) | [C0147 v58 limit](../../claims/Yin_C_G0147_v58.md#limit) | Doubling integral, reciprocal phases and the digit floor at each fixed input. |
| [Finding](#finding) | [C0147 v56 norm](../../claims/Yin_C_G0147_v56.md#gram) | Common phase and full square list for the auxiliary conductor. |
| [Finding](#finding) | [C0147 v56 ideals](../../claims/Yin_C_G0147_v56.md#ideals) | Reduced conjugate ideals and normalization of the finite norm only. |
| [Finding](#finding) | [C0147 v56 digits](../../claims/Yin_C_G0147_v56.md#digits) | Product-formula floor (4) and the vanishing loss after division by the conductor parameter. |
| [Finding](#finding) | [C0345 v206 congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Mazur–Petrenko Theorem 1.1(ii), p. 184, for the companion matrix at two and full multiplicities. |
| [Finding](#finding) | [C0917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral Euler coordinates for a constant-one series. |
| [Finding](#finding) | [C0917 v24 estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer version of (1) at the occupied index, without a restriction on degrees or gaps. |
| [Finding](#finding) | [C0917 v26 coefficients](../../claims/Yin_C_G0917_v26.md#reflection) | Reflected bases and a single real even interpolant in (2)–(4) through twice the index. |
| [Finding](#finding) | [C0917 v95 coefficient](../../claims/Yin_C_G0917_v95.md#cutoff) | Earlier-column removal and fixed-rank bounds (3)–(5) with no extra list. |
| [Finding](#finding) | [C0917 v110 setup](../../claims/Yin_C_G0917_v110.md#statement) | One-measure implication (2), strict unweighted depth limit and uniform constants. |
| [Finding](#finding) | [C0917 v110 signs](../../claims/Yin_C_G0917_v110.md#powers) | Prime set consisting of two, squaring of each negative occurrence and the logarithmic budget. |
| [Finding](#finding) | [C0917 v110 first implication](../../claims/Yin_C_G0917_v110.md#single) | Trimmed endpoint and fixed-rank argument of (2) only. |
| [Finding](#finding) | [C0910 v16 reciprocity](../../claims/Yin_C_G0910_v16.md#statement) | Positive reversal convention and comparison with rational linear data. |
| [Finding](#finding) | [C0910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Dimension of the perturbation space and full evaluation rank, without using the perturbation theorem. |
| [Finding](#finding) | [C0917 v44 quotient](../../claims/Yin_C_G0917_v44.md#statement) | Earlier rotated real quotient and field of definition, for comparison. |
| [Finding](#finding) | [C0917 v44 splitting](../../claims/Yin_C_G0917_v44.md#support) | Real-field splitting up to sign, for comparison only. |
| [Finding](#finding) | [BGH21 §2](../literature/BGH21/Yin_U001.md#normalization) | Integer valuations, absolute prime norms and field extension weights for height. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height with all places and the measure-one characterization. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral and integrable circle zeros, excluding the height wording. |
| [Finding](#finding) | [Hayman (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary roots for nonzero polynomials after removing zero roots. |
| [Finding](#finding) | [Conrad, irreducibility](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4 for the monic dyadic translate. |
| [Finding](#finding) | [Sutherland, Lecture 6](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, p. 9, for the factor ideals and residue degrees with an integral power basis. |
| [Finding](#finding) | [Conrad, Hensel's lemma](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 4.1, p. 6, for attribution of lifting at a unit derivative. |
| [Finding](#finding) | [Smy08 nonreciprocal bound](../literature/Smy08/Yin_U002.md#smy08-u002) | The reduction's cited survey input at statement depth. |
| [Finding](#finding) | [Smy08 §5.1](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Equation (15) for nonreciprocal algebraic integers and the survey's sign convention. |
| [Finding](#finding) | [Smyth, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold at the nonzero nontorsion endpoint, using the recorded original-source check. |
| [Finding](#finding) | [DH24b edition](../literature/DH24b/readme.md#edition) | Preprint version and page convention for the comparison. |
| [Finding](#finding) | [DH24b signed mean](../literature/DH24b/Yin_U001.md#dh24b-u001) | Erratum scope for reflection, coefficient height and signed averages only. |
| [Finding](#finding) | [DH24b Theorem 8.8](../literature/DH24b/Yin_U001.md#admissibility) | Varying-polynomial restrictions and motivational role only. |
| [Finding](#finding) | [Field decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field input, clarification of source locators and selection of R1565. |
| [Finding](#finding) | [Grid decision](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | The two sampling arguments and selection of R1478. |
| [Finding](#finding) | [Window decision](../../claims/Yin_C_G0147_v200.md#decision-remove-corrections) | Removal and first entries, with the selection of R1474. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Norm descent, nonreciprocal gap and selection of R1126. |
| [Finding](#finding) | [Difference decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Fixed-prime difference, earlier-mass clarification and selection of R1693. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier field calculation and Milne attribution, excluding the separate determinant comparison. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Subsequent check of the v42 field argument independent of polynomial size, including the small conductor. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Earlier grid proof and its absolute interpolation error, compared against the current proof. |
| [Finding](#finding) | [R1474](Yin_R_G1474_v1.md#finding) | Matching v200 removal and window arguments, including the scope of the deeper source inputs. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Earlier bounded-pair proof through the exact relation, compared with the current passages. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Geometric coprimality, bounded character with trivial twists and finite descent. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Minimal blocks and complete torsion multiplicities. |
| [Finding](#finding) | [R1311](Yin_R_G1311_v1.md#finding) | Fixed-polynomial conductor limit and the resulting dyadic floor. |
| [Finding](#finding) | [R1309](Yin_R_G1309_v1.md#finding) | Dyadic valuation, product-formula normalization and loss term. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the passage from unrestricted gap failure to shrinking degree-preserving reciprocal units. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm descent only, also checked directly here. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Earlier v111 difference proof, fixed-rank qualification and clarified v110 input. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Current v111 difference argument with fixed prime and trivial corrections within the reviewed range. |
| [Finding](#finding) | [R1798](Yin_R_G1798_v1.md#finding) | Both grid inequalities, the fixed prime two application and limits of the signed-mean comparison. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Euler recursion for integral series, without the separate determinant criterion. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Uniform radial bound at a finite endpoint for integral inputs. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reflection and interpolation through twice the endpoint, without a concentration hypothesis. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Pole clearing and recovery of the first remaining integer coefficient. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate and its uniform trimmed range, excluding the separate-measure argument. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial normalization and limits of the two sufficient tests. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives for comparison only, without completion review. |
| [Finding](#finding) | [Allocation of 15 December 2026](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation requirement and separation of sufficient tests from the objective. |
| [Finding](#finding) | [S4](../../strategies/Yin_S_G0004.md#arithmetic-resultant-route) | Context of the torsion comparison only. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Pair-height motivation only, with no route assessment. |
