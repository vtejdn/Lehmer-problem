---
author: Yin
---
# Independent review of the radial prime comparison in C147 v272

## Finding

At 2026-12-20T22:20 UTC I found both theorems and all stated consequences of [C147 v272](../../claims/Yin_C_G0147_v272.md#statement) mathematically supported under the stated hypotheses.
I found no proof gap or unresolved mathematical premise.
The local proof of positivity omits an explicit attribution to Kronecker, as detailed below.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context, without participating in proof development or repair.
I inspected the entire 259-line working file before any later decision, with SHA256 `5EE5E1D0C4C8FC184FB2903D89C48F52B5245A4406212AB4E11E51DC0F2A6ADF`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial mathematical findings from the candidate, the needed mathematical bodies and source statements before consulting prior Claim assessments or project review findings.
I then checked the applicable decisions, review relationships, bindings and source evidence at the scopes below.

### Power lists, signs and arithmetic terms

Since the norm of \(\alpha\) has absolute value one, \(\sum_i\lambda_i=0\), so each sign contributes \(\mu\) in absolute value and the mean absolute logarithmic radius is \(2\mu/d\).
If \(\mu=0\), every powered list lies on the circle and its monic integral polynomial has coefficients bounded by \(2^d\).
The resulting finite set of roots cannot contain all positive powers of a nontorsion unit.
The diagonal contributes \(2\mu\) to \(2d\mu D\), and each row with a fixed strict sign contributes at most \(\mu\), proving \(1/d\le D\le1/2\).
Among \(bd\) or more indices with \(|\lambda_i|\ge c\mu/d\), the sum of the squares of the two sign counts is at least \(b^2d^2/2\).
Each of those ordered pairs contributes at least \(c\mu/d\), giving \(D\ge b^2c/4\).

For every exponent the extension over the field of the power has degree one, so restriction gives all \(d\) distinct powered roots without lost multiplicities.
In C231 (1)–(3) evaluation of both power bases at the embeddings expresses the determinant of the integral coordinate matrix as a quotient of Vandermonde determinants.
Its absolute value is the index of the two full-rank monogenic orders, so the polynomial discriminant acquires the factor \(I_a^2\), with \(I_1=1\).
Distinct exponents give distinct measures \(a\mu\) and thus coprime irreducibles with nonzero integral resultants.
For a prime \(p\), each elementary symmetric function of the powered roots reduces modulo \(p\) to the \(p\)-th power of the corresponding original symmetric function, an integer fixed by Frobenius.
Restoring the same coefficient signs gives \(P_p\equiv P_1\bmod p\), including at \(p=2\).
Consequently \(P_p(\alpha)/p\) is a nonzero algebraic integer whose absolute norm is \(\lvert\operatorname{Res}(P_1,P_p)\rvert/p^d\).
This proves the prime lower bound without an unramifiedness assumption and makes every summand of \(\mathcal R\) nonnegative.

### The two energies and inequality (4)

At fixed input the absolute series in (3) is bounded by \((dC)^2\sum_{k\ge1}e^{-2kv}/k\).
For equal strict signs the integral term of (7), including \(2k\), equals \(e^{-k(|x|+|y|)}(e^{2k\min(|x|,|y|)}-1)\).
For opposite signs or a zero argument it vanishes, and the formula also holds on the diagonal.
Each part of the kernel gives a squared modulus or an integral of squared moduli after summation over the ordered pairs.
The first part has exactly the moments of v268 (7), since reflection sends \(\alpha_i^a\) to \(e^{-a|\lambda_i|+\mathrm i a\theta_i}\) and smoothing multiplies its \(k\)-th moment by \(e^{-avk}\).
This checks domination with positive frequencies counted once, even for roots on the circle or coincident reflected points.

For distinct labels the original powered roots differ, so \(\lvert1-z\rvert>0\) even when the radii agree.
Factoring out the larger modulus gives the stated distance identity in either order, since reversing the angle preserves the modulus.
The difference of squares \((1-r)(1-r|z|^2)\) gives the upper bound on the negative logarithm with depth cost \((s_A+s_B)/2\).
The full depth sum divided by \(d\) is \((dC)(dvH)/d=dvCH\).
The omitted diagonal of the maxima sums to zero by the unit norm, so using \(\max(x,y)=x^++y^+-J(x,y)\) retains the full \(\mathcal J\) and gives \(2\mu CH-\mathcal J\).

Within one exponent the ordered log distances sum to the log absolute discriminant, and between two exponents both orders give twice the log absolute resultant.
The base weight one therefore separates exactly \(2\sum_p c_p\log p\) in addition to \(\mathcal R\) and \(N(\log d-\delta)\).
Concavity gives \(1-e^{-2u}\ge u/2\) for \(0\le u\le1\), so the diagonal kernel contributes at most \(N\log(2/v)-\sum_a c_a^2\log a\) after division by \(d\).
Dropping this saving gives (4), also when only the base has positive weight.

### Uniform prime sums and optimization

The minimum of the two positive parts and that of the two negative parts each scale from below by \(\min(a,b)\).
Omitting the base terms gives (8) with all ordered prime pairs, including \(p=q\).
With (5), \(pv\le2Tt/d\) on the support and the base depth also tends to zero.

Kedlaya's Theorem 4 with \(q=a=1\) and error exponent two gives the prime count asymptotic and \(\psi(y)\sim y\).
Higher powers cost at most \(O(\sqrt y\log^2(2y))\) by counting possible bases and exponents and bounding each weight by \(\log y\).
For each fixed \(b>0\) the estimates at \(b\rho Z\) hold uniformly because the lower endpoint \(bZ\) tends to infinity and \(\log(b\rho Z)/\log Z\to1\) uniformly.
The two measures have zero mass at zero and uniformly bounded total mass.
Subtraction at fixed endpoints, products on rectangles and uniform approximation therefore apply to the continuous integrands, including the minimum on the square.
A prime at the upper cutoff has weight zero.

For \(f(x)=3(T-x)/2\), the integrals of \(f,xf,f^2\) are \(3T^2/4,1/9,1/3\).
Using \(Z/\log Z\sim3/(2t^2)\) gives \(N-1\to1/2\), \(C\sim9T^2\sqrt\rho/(8t)\) and \(H\sim\rho^{3/2}L/(6\mu)\).
After division by \(T^2M\), the prime logarithms and the cost in (9) give \(3\sqrt\rho/2\) and \(3\rho^2/8\) up to uniform vanishing errors.
For (10) the integral is \(\int_0^T(T-u)^4\,du/4=T^5/20\) before the factors \(3/2\).
The corresponding coefficient after the same division is \((9/40)(9/4)T^3\rho^2=9\rho^2/40\).
Thus division by \(N\) yields \(\sqrt\rho-(1-3D/5)\rho^2/4\), since \(D\) is bounded and \(L+\log(2L)=o(M)\).
Writing \(h=1-3D/5\in[7/10,1]\), the derivative \((\rho^{-1/2}-h\rho)/2\) gives the maximum \(3h^{-1/3}/4\) at \(h^{-2/3}\in[1,2]\).
Uniformity permits this input-dependent choice, and the nonzero integral discriminant gives \(\delta\le\log d\), proving (11).

### Scaling and the equality conditions

The coefficient bound \(\binom dj e^\mu\) forces \(d\to\infty\) along every sequence with positive \(\mu\to0\).
Any subsequence violating (1) by a fixed amount has bounded \(r_d\) since \(h\ge7/10\).
There \(t=O(\log\log d/\log d)\) gives \(L\ge3\log\log d-3\log\log\log d-O(1)\), while \(Le^{L/3}=O(\log d)\) gives \(L/3+\log L\le\log\log d+O(1)\).
Thus \(L/\log\log d\to3\), so (11) gives \(r_d\ge3A_0 h^{-1/3}-o(1)\).
Cubing yields (1) because \((3A_0)^3=9/4\), excluding such a violation.
The stated lower limit follows by monotonicity and continuity of \(1/h\) as a function of \(D\).

If \(r_d^3\to9/4\), then (1) forces \(D\to0\) and \(\log d/M=r_d\log\log d/L\to A_0\).
At \(\rho=1\) the prime term less the cost is \((9T^2/8+o(1))M=N\log d+o(\log d)\).
Hence (4) bounds the sum of \(\mathcal E/d,\mathcal J,\mathcal R\) and \(N\log|\operatorname{disc}P_1|/d\) by \(o(\log d)\).
All are nonnegative and \(N\ge1\), which verifies (6) without discarding any radial term.

For each decreasing sign list exactly \(2j-1\) ordered pairs have larger index \(j\), also in the presence of ties.
At \(m=\lceil d\sqrt D\rceil\) the two tails together have mass at most \(2d\mu D/(2m+1)\le\mu\sqrt D\), and the union of the heads has size at most \(2m=o(d)\) when \(D\to0\).
Conversely, bounding \(J\) by the absolute value of the second argument on rows in \(I\) and of the first elsewhere gives \(D\le |I|/d+\sum_{i\notin I}|\lambda_i|/(2\mu)\).
This proves precisely the equivalence with (2), without inferring the scaled limit from concentration.

### Source coverage and limits

I used the recorded source inspections and the earlier review evidence listed below without reauditing the original literature proofs.
Ked07 supplies the only external asymptotic theorem needed here, at statement depth without an effective threshold.
The positivity argument proves the irreducible unit case of Kronecker's theorem directly.
Its identification is verified in Smy08, printed page 322, through the normalization unit below, although v272 does not attribute that step explicitly.
This is a citation issue only.
The hypothesis on all power degrees excludes the multiplicity problem identified in the same source record.
The earlier coefficient and reflected comparison are documented in v268, and v263 supplies a pointwise precedent.
Neither the trace estimate of v268 nor an assumed lower bound on \(\mu\) enters this derivation.

For a Salem number the two nonzero logarithms have opposite signs and magnitude \(\mu\), so only their diagonal pairs contribute and \(D=1/d\).
The unique outside conjugate also forces power degree preservation because every embedding fiber has the same size and the fiber above the outside power has size one.
The coefficient gain can therefore vanish with degree.
Even a fixed coefficient multiplies a lower bound tending to zero with degree, and no sequence of positive measures tending to zero is constructed.
This is a key-step review only and makes no adoption or completion decision for either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive gap or arbitrarily small positive total measures and the distinction between key-step and complete-chain review. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed individual question only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total natural logarithm, unrestricted integer polynomials and both alternatives for comparison with the candidate. |
| [Finding](#finding) | [v272 origin](../../claims/Yin_C_G0147_v272.md#origin) | Opening claims and relationship to the earlier comparisons and their evidence. |
| [Finding](#finding) | [v272 Theorem 1](../../claims/Yin_C_G0147_v272.md#statement) | All hypotheses, signs, positivity, range of \(D\), (1), lower limit, positive proportion and both directions of the equivalence with (2). |
| [Finding](#finding) | [v272 Theorem 2](../../claims/Yin_C_G0147_v272.md#energy) | Ordered sums (3), all weights and depths in (4), reflected comparison, parameters (5) and conditional conclusions (6). |
| [Finding](#finding) | [v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | Power lists, order indices, prime norms, (7), convergence, diagonal, ordered distances and all factors in (4). |
| [Finding](#finding) | [v272 optimization](../../claims/Yin_C_G0147_v272.md#optimization) | Radial bound (8), both prime measures and their products, uniform constants (9)–(10) and the varying optimizer in (11). |
| [Finding](#finding) | [v272 equality](../../claims/Yin_C_G0147_v272.md#equality) | Degree growth, bounded subsequences, cubing, the remainders in (6) and sign-list concentration. |
| [Finding](#finding) | [v272 scope](../../claims/Yin_C_G0147_v272.md#scope) | Salem signature and limits of a degree-dependent improvement. |
| [Finding](#finding) | [C231 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part A on powered conjugates and the index under degree preservation. |
| [Finding](#finding) | [C231 power basis](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equations (1)–(3) only, including multiplicity, determinant and monogenic order hypotheses. |
| [Finding](#finding) | [C231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection and review of the unchanged power-basis argument only. |
| [Finding](#finding) | [v268 decision](../../claims/Yin_C_G0147_v268.md#decision-weighted-primes-with-traces) | Identification of the earlier prime comparison and its selected evidence. |
| [Finding](#finding) | [v268 origin](../../claims/Yin_C_G0147_v268.md#origin) | Recorded historical attribution of the benchmark only. |
| [Finding](#finding) | [v268 statement](../../claims/Yin_C_G0147_v268.md#statement) | Common unit hypotheses, discriminant, index, normalized resultants, prime lower bound and earlier coefficient. |
| [Finding](#finding) | [v268 reflected energy](../../claims/Yin_C_G0147_v268.md#proof) | Reflected moments, mass, positive frequencies and arithmetic terms of (7) for the same finite weights and depths. |
| [Finding](#finding) | [v268 prime sums](../../claims/Yin_C_G0147_v268.md#primes) | Two prime limits and constants at unit dilation, with the new uniformity checked in v272. |
| [Finding](#finding) | [v263 definitions](../../claims/Yin_C_G0147_v263.md#statement) | Reflection and the radial parameter for the pointwise precedent. |
| [Finding](#finding) | [v263 comparison](../../claims/Yin_C_G0147_v263.md#proof) | Same-side distance ratio (9) only as provenance. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial product over root differences for monic polynomials only. |
| [Finding](#finding) | [Salem numbers](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique outside root, its inverse and all remaining roots on the circle. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 convention as made explicit in the unit, specialized to absolute monic products. |
| [Finding](#finding) | [Prime estimates](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 lecture, Theorem 4 on page 3 for the prime count and von Mangoldt sum at modulus one only, with ineffective constants. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Edition and locator of the two statements, using the prior page inspection in R2092. |
| [Finding](#finding) | [Kronecker and total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, page 322, irreducible measure-one characterization and elementary coefficient bound for identification only. |
| [Finding](#finding) | [Powered multiplicities](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Section 4.2, page 326, scope of the corrected prime divisibility argument checked against full degree. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 covering the full lists and index formula, independently rechecked here. |
| [Finding](#finding) | [R2087](Yin_R_G2087_v1.md#finding) | Independent coverage of the v263 pointwise comparison only. |
| [Finding](#finding) | [R2092](Yin_R_G2092_v1.md#finding) | Prior independent coverage of v268, including C231 (1)–(3), the energy in (7), the modulus-one source inspection and historical attribution, with no transfer of the verdict to v272. |
