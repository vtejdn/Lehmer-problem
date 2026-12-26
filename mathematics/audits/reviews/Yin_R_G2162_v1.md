---
author: Yin
---

# Real and integral padding at a fixed neutral conjugate

## Finding

At 2026-12-26T12:28 UTC I found no mathematical gap in the entire [C345 v957 working candidate](../../claims/Yin_C_G0345_v957.md#statement), lines 1–416, SHA-256 `C77FD0A973072BE376ED0C45B40E855CE9F22989F64910787945F5611AB55AA9`.
Both (1) and (2) follow, as does the uniform divergence for monic integral inputs of bounded total logarithmic Mahler measure.
The linear lower bound uses the bound on \(H\).
This finding concerns the intermediate Claim only and makes no adoption or Task decision.

Sheng Yin is the human author of this record.
I was the separate Codex reviewer in a fresh context and had no role in developing or repairing the proof.
I received the fixed input, the review scope including the question about the v199 digest, the human requirements and the main agent's startup facts.
I formed my initial findings from the candidate and the relevant mathematical texts before comparing decisions, source inspection evidence and earlier reviews.
I received no proposer discussion or defenses.

### Hypotheses and real factors

The symmetric Laurent expansion and the triangular basis \(1,D_1,\ldots,D_n\) give a unique real trace of degree \(n\), integral for integral \(F\), with the same leading coefficient.
I read the statement about multiples at line 65 within (2), including even degree and the height bound.
For example, the product \((X+1)P\) with the Salem minimum is reciprocal of odd degree and has no representation of the indicated form.
Line 69 retains integrality, reciprocity, even degree, fixed \(\xi\) and fixed \(\delta>0\).
The distinction matters since (1) itself gives monic real examples with a fixed nontorsion root and bounded \(m\).

The Salem minimum is separable, with one inverse pair off the circle and \(g-1\ge1\) distinct pairs on it.
A root of unity among these conjugates would force every conjugate to be torsion by irreducibility.
Twice the positive difference of the two pigeonhole indices gives even \(N\) with all errors at most \(2\pi/L\).
A bounded subsequence of \(N\) would make each angle a rational multiple of \(\pi\).
Consequently the selected grid indices are eventually distinct and interior, with displacement \(o(1/N)\) in trace.
The double lifted zeros of \((X^N-1)^2\) give simple endpoint traces and double interior traces because of the quadratic ramification at \(1,-1\).
Removing one copy at \(2\) and at each selected interior point leaves every \(x_j\) for \(j\ge1\) as a zero, with \(\lambda\) supplied by \(Q\).

For every midpoint the sine of the half-sum of the two angles stays uniformly positive for each fixed selected angle, and the half-difference has absolute sine at least \(1/N\).
Thus the product of the \(g-1\) replacement ratios differs from one by \(o(1)\) uniformly over all gaps.
Writing \(a=(\lambda-2)/4>0\), the remaining ratio is at least \(1+a\).
A product error below \(a/(1+a)\) makes every midpoint value strictly less than \(-4\), including in the first gap with upper end \(\lambda\).
The endpoints of each gap have value zero, so even \(c=-4\) gives two distinct crossings per gap.
The \(N\) distinct roots exhaust the degree and hence are simple for every indicated \(c\).

Both lifted factors are monic with all roots on the circle, including the double endpoint lifts.
The product identity gives additivity for \(m\) and costs at most \(2\log 2\) from the binomial square in \(H\).
The negative logarithmic integral of \(E_N^\#\) equals its positive one since its mean logarithm is zero, and its \(2g\) linear factors cost at most \(2g\log 2\).
All these comparisons hold off finite zero sets with integrable logarithms.
Integral \(B_N\) would give integral \(E_N\) by monic division.
At fixed degree the coefficient bounds would force \(b_1\) into a finite set of torsion traces, excluding convergence to the nontorsion trace \(a_1\).

### Integral presentation and pair height

Negating (2) at \(\kappa=1/j,\ n_0=j\) fixes \(\xi,H_0,\delta\) while allowing both \(F_n\) and the real level to vary and gives \(s_n/n\to0\) along increasing degrees.
All subsequent constants may depend on the extracted subsequence.
Since \(\xi\) is nonreal and the coefficients are real, conjugation permits the upper semicircle choice.
The primitive reversal of \(p\) shares the root \(\xi\) with \(p\) and has the same degree, hence equals \(\pm p\).
Primitivity gives integral division even in the nonmonic case.
Indeed a prime dividing the least denominator of a rational quotient would make the product of two nonzero polynomials zero modulo that prime.
Division by this one fixed factor costs at most \(\int\log^-|p|\,d\omega\), so the pair \((C_n,1)\) has uniformly bounded height for probability arclength.

I verified the current C147 v199 pair estimate directly.
For a pair \(P,Q\), the pointwise maximum of their two logarithms gives (1) there by the absolute difference identity.
The maximum is even and integrable, including at common zeros.
In the primitive coprime converse, cross multiplication gives a common rational polynomial multiplier, integral by the same denominator argument, with nonnegative logarithmic measure.
For an interior root \(\alpha\), reflection increases the squared modulus in the disk by \((1-|\alpha|^2)(1-|z|^2)\).
Exterior factors have harmonic logarithms, and for boundary roots the radial logarithm series converges in \(L^2\) by square summability.
Exponentiating the analytic Poisson integral of the maximum gives real Taylor coefficients and value \(e^h\) at zero for pair height \(h\).
Positivity of the Poisson kernel makes the modulus of this exponential dominate both polynomial moduli.
Orthogonality on increasing radii gives joint coefficient energy at most two.
The first nonzero coefficient of an integral combination is multiplied by \(e^{-h}\) on division, giving separation at \(c_0=e^{-H}\) when \(h\le H\).

For digit bound \(M\), weight energy \(v\) and mesh \(q=c_0/4\), centering and independence give second and fourth moments at most \(M^2v\) and \(3M^4v^2\).
A nonzero rounded output requires \(|Z|\ge q/2\), so its second moment is at most both \(4(M/q)^2v\) and \(48(M/q)^4v^2\).
Comparison with discrete Gaussian masses by concavity of the logarithm gives the two entropy bounds in v199 using \(t=M^{-2}\) and \(t=\log(1+1/v)\), with zero cost at \(v=0\).
One can choose \(M\) first, then the small energy budget.
Polynomial growth of the iterated sumsets forces a step of ratio at most \(3/2\) with size bounded in terms of the number of generators.
The thresholds can therefore be fixed before the input pair.
The disjoint bands have total energy at most two, so one of more than \(2/\epsilon\) bands has energy at most \(\epsilon\).
Only retained terms from that band can contribute off \(S+\Lambda\), with total shifted energy at most \(\epsilon |S|\).
Subadditivity makes the rounded list's entropy strictly smaller than the input entropy.
For a collision the coefficient error after restoring the tails is at most \(q+4M|S|t_{j+1}<c_0\).
Separation forces the relation, with both differences nonzero and both lengths bounded solely in terms of \(H\).

The invocation of v203 uses that separation at \(H=h\) and the digit estimates.
The doubled box is covered by \(2^l\) translates for \(l\) generators.
A step of ratio at most \(3/2\) follows since \((3/2)^J>2^D\).
Each failure outside \(T\) adds mass greater than \(\epsilon\) disjoint from the previous collection by \(S+B_b\subseteq T\).
The enlarged box contains this new translate, so total mass at most two bounds the number of enlargements and hence \(|S|\) independently of the exponents.
For \(R=M/q\), the choices \(t=R^{-2}\) and \(t=\log(1+v^{-2})\) give costs \(\log R+O(1)\) and \(O(R^4v^{3/2})\) for \(0<v\le2\).
The latter uses boundedness of \(\sqrt v\log(1+v^{-2})\).
Off \(T\) the total cost is \(O(R^4\sqrt\epsilon\,|S|)\) since \(\sum_x v_x\le2|S|\).
Choosing \(M\) as in v203 first and then \(\epsilon\) a sufficiently small multiple of \(R^{-8}\) gives the strict entropy deficit.
For each input the unrounded output coefficients tend to zero by finite convolution with square summable lists, so the finitely many rounded outputs have a common finite support.
A collision now costs at most \(q\) per coefficient with no tail error.
The relation \(PX'+QY'=0\) gives \(U=-Y'\), \(V=X'\), each of length at most \(2M|S|\).
Only this length consequence is needed.

### Compression, multiplicities and zeros of the denominator

For \(U_n-C_nV_n\), a term starting at \(a\) contributes only in \([a,a+2n]\).
Every component therefore gives a separate identity with both sides nonzero, since \(C_n\ne0\).
There are at most \(2K\) terms and successive gaps in the component are at most \(2n\), giving span at most \(2n(2K-1)\) after translation.
Only this part of v158 is used.
Bounded integer lengths allow fixed coefficient lists, then successive gaps either fixed or tending to infinity on one common subsequence.

In (4) earlier divisible blocks can be deleted and the common shift removed since \(p(0)\ne0\).
For monic \(p\), Kronecker and reversal supply a nonzero conjugate of modulus below one.
The bounded length of the later terms makes their shifted evaluation tend to zero, forcing the first exceptional block to vanish at that conjugate.
For nonmonic \(p\) a prime \(q\) divides \(|p(0)|=\operatorname{lc}p>1\).
In \(\mathbb Q[[X]]\) each fixed coefficient of \(B_j/p\) eventually equals the corresponding coefficient of an integral quotient in (4).
If \(p\nmid B_j\), clearing a rational Bézout identity thus puts \(W=m_0/p\) in \(\mathbb Z[[X]]\) for \(m_0\ne0\).
The constant term forces \(q\mid m_0\), and reduction in \(\mathbb F_q[[X]]\) forces \(q\mid W\) coefficientwise since \(p\) remains nonzero.
Repeating after division contradicts \(m_0\ne0\).

Division of the fixed blocks preserves the separated shifts, so the implication iterates for every fixed power.
The minimum denominator block multiplicity \(r\) is finite and may be zero.
It gives \(p^r\mid V_n\), hence \(p^r\mid U_n\), and the iterated implication applies to every numerator block as well.
After division both lengths are bounded by sums over fixed quotients and degrees do not increase.
One denominator block survives at \(\xi\), which suffices for \(W_*(\xi)>0\) even if blocks cancel numerically.
Other common factors are harmless, and \(F_n\) may have repeated roots.

For each limiting shift ratio, the error from replacing \(e^{b_{j,n}w/n}\) by \(e^{\lambda_j w}\) and \(B_j(ze^{w/n})\) by \(B_j(z)\) tends uniformly to zero on \(|w|\le2,\ |z|=1\).
The vector of grouped coefficients for \(W_n(z)\ge\eta\) lies in a fixed compact annulus.
Distinct limiting ratios give an invertible Vandermonde matrix, also for one group.
Each resulting nonzero entire sum has only finitely many zeros in the closed disk, hence a positive minimum on some circle with radius in \([1,2]\).
The best such minimum changes by at most the uniform change of the function.
Compactness thus gives a common positive lower bound while the chosen radius may depend on \(n,z\).
On that circle the actual denominator is eventually bounded below by \(\gamma/2\) and the numerator above by \(K_1e^{2D_1}\).
The center value of the entire function \(C_n(ze^{w/n})\) is its circular average there.
This proves (6) even for a zero denominator at the center or elsewhere inside.

### Angular distribution and the level count

Differentiating the lift gives (7), with leading and constant coefficients \(a_n,-a_n\).
The product identity with \(Y_n=pU_n\) holds polynomially across all denominator zeros.
The lengths of \(XY_n'/n\) and \(XV_n'/n\) stay bounded by the degree estimates.
Thus \(\ell(V_n^2L_n)=O(1)\), and \(m(V_n)\ge0\) bounds the integrated division loss by \(2\log K_1\).
This gives \(H(L_n)=O(1)\) even though \(L_n\) need not be integral.
Since \(|a_n|\ge1\) and the root moduli multiply to one, both \(\|\log|L_n|\|_1\) and \(\sum_\beta|\log|\beta||\) are bounded.

With the \(z^{-k}\) convention, v130 (5) at \(\gamma=1/\beta\) has reflected base \(1/\beta\) for \(|\beta|\ge1\) and \(\bar\beta\) otherwise.
The radial \(L^2\) limit justifies the formula at equality.
Replacing the radial weights by one costs at most \(|k|\sum_\beta|\log|\beta||\), so (8) holds simultaneously at every nonzero frequency after division by \(2n\).
Within each group the shift differences are \(o(n)\), while every off-diagonal difference escapes in absolute value.
Fixed block degrees preserve both properties and convolution bounds the Fourier coefficient sum by \(M_0\).
For a fixed trigonometric test \(P_0\) of degree \(h\) the integration error for \(P_0 W_n\) is at most a constant times
\[
  M_0\|\widehat P_0\|_1(h+d_n)/n .
\]
The constant mode cancels by equality of masses.
Against arclength the cross terms eventually contribute zero.
The convolution kernels in v957 have integral one and mass tending to zero away from \(1\), giving uniform approximation of each continuous test.
Both weighted approximation errors are controlled by \(M_0\) times the uniform error.
Thus (9) applies without treating a changing test as fixed.

On the fixed upper arc, (6) and \(M_1|p|<\delta\) exclude both signs of every allowed level on \(\Omega_n\).
The test in (10) gives \(\liminf\sigma_n(\Omega_n)\ge (2\eta/M_0)\int\psi\,d\omega>0\).
The bound \(2d_n+1=o(n)\) counts components even for constant \(W_n\), including the empty strict superlevel set.
The map \(2\cos\theta\) preserves the component count there.

There are eventually real roots of \(T_n\).
Their inherited derivative copies and one Rolle mark per successive gap on the whole real line give \((n-s_n-l_n)+(l_n-1)=n-s_n-1\) marks.
All nonreal derivative roots occur among the \(s_n\) unmarked copies, so their lifts contribute at most \(2s_n\) directions counted with multiplicity.
The extra factors at \(\pm1\), double endpoint lifts and lifts of exterior real traces all miss the arc.
Each interior real trace contributes exactly one upper lift per copy.
Hence \(J_n\) contains at least a positive multiple of \(n\) roots of \(R_n'\), counted with multiplicity.
Each component avoids real zeros of \(T_n\), so lies in one gap or an exterior ray and contains at most one mark, even for a multiple critical point.
At most \(2d_n+1+s_n=o(n)\) copies can occur there.
This contradiction proves the joint eventual bound in (2) for the fixed data.

### Transfer to bounded total measure

I checked (1) of v954 in both cases.
With a real level root in \([-12,12]\), every interval has a real root within its scale \(h_I\), including when only an endpoint occurs in \([-2,2]\).
The distant nonreal terms cost at most \(4^{1-k}M_I\le1/4\) for \(k\ge k_0\).
The \(b\le4M_I\) nearby terms have a nonnegative power sum among the first \(b+1\), since strict negativity throughout would give a positive coefficient beyond the degree of the product.
Cutting at the zeros of the nonzero numerators gives \(O((1+K)^3)\) pieces and a fixed even order \(r\le2K\) per piece.
The derivative lower bound \(3(r-1)!/(4h_I^r)\) and interpolation at \(r+1\) separated points give length \(O(rh_Iv^{1/r})\) per piece.
The two inverse square root weights bound relative arcsine mass by a constant times the square root of relative length.
Integrating the resulting tail capped at one costs \(O(K\log(2+K))\) in conditional mean, hence \(O(\Phi(M_I))\).
The reverse triangle inequality then costs at most \(\log^-|c|\) in addition to that loss, and the interval probabilities sum to one.
Without such a real root, Rolle with multiplicities on the two rays gives at least \(n-s-2\) derivative roots beyond radius \(12\).
The bound \(n3^{n-1}e^{m(F)}\) for the derivative on the circle and its leading coefficient \(n\) give \(n\log4\le(s+2)\log12-\log3+m(F)\).
The bound \(4^ne^{m(F)}\) on the trace interval suffices in this case.

Consequently any failure of uniform divergence would give arbitrarily large degrees with \(s\le S\) for some fixed \(S\).
Monicity and the other hypotheses let us apply v954 with \(\log^-|c|\le\log^-\delta\) and \(\Phi(s)\le\Phi(S)\).
This supplies a single \(H_0\) for that sequence, contradicting (2) once \(\kappa n>S\).
There is no upper restriction on the levels.
The argument supplies no linear rate from bounded \(m\) alone, no uniformity in a varying conjugate and no unrestricted conclusion on Lehmer's problem.

### Source evidence and earlier reviews

I accept the centered Jensen formula in Hay59, TIFR electronic edition, Part I §1.2, (1.2), printed pp. 1–4, as documented in the source unit.
Reversal gives a nonzero center value equal to the leading coefficient and converts exterior roots to interior ones.
This also handles zero roots of the original polynomial.
The logarithmic singularities on the boundary are integrable, and the defective general display flagged in the unit is unnecessary.
I used the Salem definition in Smy08, arXiv:math/0701397v2, §8, and accept the Kronecker implication in MV226, version 1.0 at `25cfec7`, §3, for monic integral \(p\) with \(p(0)\ne0\).
Indeed repeated squaring of roots confined to the closed disk gives finitely many possible monic integer polynomials by the coefficient bounds, so every nonzero root has only finitely many such powers.
I found no missing substantive source input at these interfaces.
I reused the indicated local source inspections without a new audit of the originals.

I checked the selected decisions and the relevant reasoning, relationships and bindings of R1473, R1480, R1412, R1728 and R2160 after my initial mathematical review.
The byte prefixes through the last mathematical line including its line feed match R1728 for C917 v130 and R2160 for C345 v954.
For C147 v199 the corresponding prefix through line 165 has SHA-256 `4F66D256A5C10EE64A861A1EBF380A75C87D14671735031CC169FAFAA9F34507`, different from the undecided candidate digest in R1473.
My direct check of the present pair argument covers lines 7–122, independently of that historical identification.
For v203 the prefix through line 108 has SHA-256 `17AB14E09E20A552E21C081B9584DBCDE6D70BCD2363B64213AC328D7A99031C`, also different from the earlier working digest in R1480.
The present text explicitly uses normalized arclength, as required by that finding and by the proof checked above.
I rely on the current arguments for both interfaces and infer no identity of uninspected historical text.
The second moment in v203, the applications in v199 and the general descent in v154 are unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v957 statement](../../claims/Yin_C_G0345_v957.md#statement) | Trace normalization, multiplicity, fixed data, both assertions and the monic consequence. |
| [Finding](#finding) | [Real padding](../../claims/Yin_C_G0345_v957.md#real-padding) | Simultaneous approximation, endpoint and interior multiplicities, strict margin at −4, simplicity, both means and eventual nonintegrality. |
| [Finding](#finding) | [Integral cofactor](../../claims/Yin_C_G0345_v957.md#integral) | Negation of the uniform assertion, reversal, division, joint height and compression to linear degree. |
| [Finding](#finding) | [Separated blocks](../../claims/Yin_C_G0345_v957.md#blocks) | Both cases of (4), fixed powers, common cancellation and the surviving block in (5). |
| [Finding](#finding) | [Local bound](../../claims/Yin_C_G0345_v957.md#denominator) | Frequency groups, compactness of the exponential sums and (6) across denominator zeros. |
| [Finding](#finding) | [Angular distribution](../../claims/Yin_C_G0345_v957.md#derivative) | Polynomial identities, height of the derivative, radial loss and (8)–(9) for the varying weights. |
| [Finding](#finding) | [Critical point count](../../claims/Yin_C_G0345_v957.md#count) | Positive angular mass, component bound, all lifted roots and marks with multiplicity. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G0345_v957.md#measure) | Uniform transfer via v954, fixed conjugate and limits of the result. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2), sign, reversal and integrability of boundary zeros. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree and conjugate configuration in the definition of a Salem number. |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 implication for a monic integer polynomial with nonzero constant coefficient. |
| [Finding](#finding) | [C147 v203 estimate](../../claims/Yin_C_G0147_v203.md#estimate) | Length part of (1) for the cofactor paired with one in probability arclength. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | Box growth, disjoint mass and size independent of the locations. |
| [Finding](#finding) | [C147 v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Two entropy bounds, finite rounded support, exact relation and length. |
| [Finding](#finding) | [C147 v203 decision](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Selection and normalization for the length bound. |
| [Finding](#finding) | [C147 v199 pair height](../../claims/Yin_C_G0147_v199.md#height) | Current identity (1) and forward presentation estimate (2). |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Analytic denominator, square sums and first nonzero coefficient used in v203. |
| [Finding](#finding) | [C147 v199 digit bounds](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding moments and Gaussian comparison used in v203, and the qualitative bounds. |
| [Finding](#finding) | [C147 v199 supports](../../claims/Yin_C_G0147_v199.md#supports) | Current qualitative proof, sumsets and the small energy band. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Current qualitative proof, entropy deficit, restored tails and exact short relation. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Pair bound and inputs to v203 only. |
| [Finding](#finding) | [C147 v158 compression](../../claims/Yin_C_G0147_v158.md#linear) | The disjoint support argument and exponent span before the pole estimates. |
| [Finding](#finding) | [C147 v158 decision](../../claims/Yin_C_G0147_v158.md#decision-implicit-power-equations) | Selection of the component argument. |
| [Finding](#finding) | [C147 v154 comparison](../../claims/Yin_C_G0147_v154.md#descent) | Scope of the stated length conclusion only, without invoking this descent. |
| [Finding](#finding) | [C917 v130 conventions](../../claims/Yin_C_G0917_v130.md#moments) | Probability arclength and negative sign in the Fourier test exponent. |
| [Finding](#finding) | [C917 v130 single factor](../../claims/Yin_C_G0917_v130.md#linear) | Equation (5) for complex factors, reflection and the radial boundary limit. |
| [Finding](#finding) | [C917 v130 decision](../../claims/Yin_C_G0917_v130.md#decision-deletions-and-dyadic-residues) | Selection of the linear factor calculation only. |
| [Finding](#finding) | [C345 v954 level bound](../../claims/Yin_C_G0345_v954.md#statement) | Global (1) for monic integral reciprocal inputs and arbitrary nonzero real levels. |
| [Finding](#finding) | [C345 v954 derivatives](../../claims/Yin_C_G0345_v954.md#derivatives) | Local scale, power sums, partition and lower bound in (5). |
| [Finding](#finding) | [C345 v954 sublevels](../../claims/Yin_C_G0345_v954.md#sublevel) | Interpolation, endpoint weights and integration of the logarithmic loss. |
| [Finding](#finding) | [C345 v954 comparison](../../claims/Yin_C_G0345_v954.md#comparison) | Arcsine average, reverse triangle inequality and the distant real roots case. |
| [Finding](#finding) | [C345 v954 decision](../../claims/Yin_C_G0345_v954.md#decision-trace-level-intersections) | Exact accepted bound used in the bounded measure transfer. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Historical pair argument, bindings and digest limitation for v199. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Normalized arclength, separation, translates and length in v203. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Component support and span in v158. |
| [Finding](#finding) | [R1728](Yin_R_G1728_v1.md#finding) | Fourier coefficient of one factor at all radii in v130. |
| [Finding](#finding) | [R2160](Yin_R_G2160_v1.md#finding) | Global estimate (1) of v954 in both real root cases. |
