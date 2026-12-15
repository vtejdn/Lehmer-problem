---
author: Yin
---

# Exact scaled times for a prescribed factor under circular heat flow

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:34 UTC I found the full argument of [C917 v199](../../claims/Yin_C_G0917_v199.md#statement) supported as stated.
For each fixed pair and each fixed \(T_-<t<T_+\), every sufficiently large even \(N\) admits a padding solving all the equations at exactly \(s=t/N\).
Both sequences of suprema in (4) tend to \(T_+\), including when arbitrary admissible kernels are allowed.
The degree comparison is conditional on the specified integer inputs.
It gives no general supply of targets and settles neither alternative of the unrestricted Task.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the assignment, fixed locator, digest and requested checks and verified SHA-256 `2F10B154ACD4EF91B06D3E35B7477EB2BBD0B0E606796A3236DFBCB3D8AE5B95` before reading the working file.
I inspected all 592 lines (34,659 bytes) before any decision append.
I read the governing rules and Task context, examined the claim, the necessary mathematical passages and source evidence, and formed my own first findings before consulting prior project verdicts on these arguments.
I then compared the relevant decisions, review findings, relationships and bindings with the uses below.
There was no local `mathematics/erratum.md` or relevant pending source objection.
This finding makes no Claim or Task decision.

### Convergence and the interior correction

In v193 the reciprocal monic class has constant term one.
The simple-root equation follows by applying \(z^2\partial_{zz}-(N-1)z\partial_z\) and differentiating at a root.
The exterior interactions cancel in pairs, the reflected partner contributes \(\coth v_i\), and the ordered remaining interior terms have total logarithmic differences \(2(k-1)m_s\) for \(k\) exterior roots.
Together with the \(N-2k\) neutral roots this gives the coefficient \(N-2\) by concavity of \(\tanh(v/2)\) on \([0,m_s]\).
Thus for \(Y=\cosh m_s-1>0\) the bound is \(-Y'\ge 1+(N-1)Y\) away from collisions.
The discriminant in \(e^{-s}\) is nonzero at zero, so continuity of the monic root multiset joins the finitely many intervals and prevents a positive component from starting at \(Y=0\).
This verifies the uses of v193 (4), including the multiple initial root of \((1-Z)^N\).
Zero measure and constant term one force all roots onto the circle.

For fixed \(t>0\) and \(0<|z|\le1\), the parameters \(\omega_\nu\) in (6) are independent of \(\lambda\).
On \(|\lambda z|\le q<1\) the differentiated geometric series of order \(j\) is bounded by \(j!|z|^{j+1}/(1-q)^{j+1}\).
The corresponding tails tend uniformly to zero, so coefficientwise subsequence convergence gives local uniform convergence with each fixed derivative.
For large \(N\) the segment to \(y=\lambda e^{2t/N}\) stays in a slightly larger compact subdisk.
The ratio of consecutive heat multipliers is \(e^{-t+t/N+2tj/N}\), giving the factor \(N-y\partial_y\) and the plus sign in \(1+yU_N(y,z)\).
The error on replacing the exponent in (7) by \(-N(y-\lambda)U_N(\lambda,z)\) is \(O(N|y-\lambda|^2)=O(N^{-1})\).
Equation (8) therefore holds for each subsequential limit.
The constant coefficient is \(ze^{-t}\), and the occurrence of \(\lambda u\) on the right determines all subsequent coefficients recursively.
This proves convergence of the whole sequence on compact subsets with the stated derivatives.

The positive real part bound in (6) passes to the limit and implies \(1+\lambda u\ne0\) and \(0<|w|<|z|\).
Equation (9) recovers \(z\) from \(w\), and real \(\lambda\) respects conjugation.
At \(x=e^{-b}\) the real solution has \(0<w<x\).
For negative \(\lambda\), writing \(q=|\lambda|w\), the derivative of the expression for \(t\) has the sign of \(2q\log(x/w)-(1-q^2)<0\) since \(x|\lambda|<1\) and \(\sinh v>v\) for \(v>0\).
For nonnegative \(\lambda\) both positive factors are nonincreasing and the logarithm decreases strictly.
Substitution of (1) thus gives \(w=p=e^{-a}\).
The lower bound \(1-(a-b)/\sinh a\) in (10) is strictly positive.

Differentiation at fixed \(t,x\) gives \(\Delta V=uh\) and \(u^2-u'=2tuhV\).
In (7) the expansion of \(y-\lambda\) and the linear variation of \(U_N\) together give \(-2t^2\lambda(U_N+\lambda U_N')/N\) after the leading term of the exponent.
The uniform second derivative bound makes the integrated error \(O(N^{-2})\) after multiplication by \(N\).
The end factor contributes \(2t\lambda V_N/N\) and the scalar contributes \(t/N\) relatively.
Using \(\Delta-2t\lambda uh=1\), I obtain \(Nf(U_N)\to tu(1+2\lambda u)/\Delta\).
Division by the continued difference quotient tending to \(\Delta/h\) gives precisely \(c\) in (12), also \(tu\) at \(\lambda=0\).
Only the fixed interior sample requires this first-order expansion.

### Polynomial rows and exact simultaneous interpolation

Differentiating a monomial quotient in (13) gives the numerator \(NU_NR_k-\partial_\lambda R_k\) over \(N-k\).
For fixed \(k\), the new first-order term in passing to \(k+1\) is \(kU_N^{k-1}(U_N^2-U_N')/N\) in addition to the old correction times \(U_N\).
The estimate with \(j\) derivatives follows from the preceding estimate through order \(j+1\), available for every fixed order by induction from (6).
Thus the remainder is \(O(N^{-2})\) in each such norm on compact subdisks.
Linearity gives (14) uniformly on bounded coefficient sets in fixed degree, with the polynomial coefficients held fixed during differentiation.
At \(x\) the contributions are \(cA'\) and \((u^2-u')A''/2\), with \(\beta>0\).

Each undifferentiated reflected factor divided by its forward factor has modulus at most \(\rho<1\) by the squared-modulus difference preceding (15).
The number of ordered choices cancels \((N)_k\), and each differentiated factor after division costs at most \((1-|\lambda|x)^{-1}\).
The reflected row therefore tends to zero even after multiplication by \(N\), without division at \(\lambda/x\).
At a unit node both summands are retained, and (17) makes the centered forward value \(i|G_N(\lambda\xi_j)|\), whose real part is zero.

The inverse fractional map takes \(\mathcal K\) onto the closed disk, with no pole there.
All nodes are distinct and the nonreal nodes occur in conjugate pairs.
Their images \(w\) lie inside the unit disk and differ from \(p\), so shared neutral roots cause no zero of \(L(u_j)\).
At \(u_0\) the derivative is \(h^{d-1}P'(p)\ne0\).
The exponent \(N-(d+1)\) after substitution of \(L(v(Z))\) equals \((N-d-M)+(M-1)\) in \(H_N\), and reciprocity of \(P\) gives exactly the second summand of (16).
After scaling by \(N\), the leading term at \(x\) vanishes identically.
The product rule gives (18) with derivative coefficient \(2\beta L'(u_0)\ne0\).
Consequently a real polynomial in the limiting kernel has at least \(1+2+2r\) zeros with multiplicity.
This exceeds \(m_0\) by one and the real dimensions match, also when \(r=0\).

The logarithms for the complex rows have fixed real parts and bounded arguments.
Conjugate choices work even for a negative real prescribed value at a nonreal node.
The fixed interpolation inverse bounds the coefficients of \(J_N\) uniformly, and \(J_N(u_0)=0\) makes the derivative of the exponential there exactly \(J_N'(u_0)\).
Compactness bounds \(J_N,J_N'\) and gives the common positive lower bound for \(|\exp J_N|\).
The differentiated exponential series has a uniform factorial tail.
The first correction costs at most a fixed constant times the value and derivative errors, independently of the truncation.
One can therefore fix the truncation and then \(M\), keeping the lower bound \(\delta/2\).
On this fixed space the residual is \((\mathcal A-\mathcal A_N)\widetilde F_N=o(1)\) since the coefficients are bounded.
The restricted determinants tend to a nonzero determinant and their cofactors stay bounded.
The second correction is thus \(o(1)\) uniformly on \(\mathcal K\), preserving \(\delta/4\) and imposing all exact rows for the same \(F_N\).
This uses no convergence of the phases or adjustment of time.

### Padding, real zeros per period and the quotient

Clearing the denominator in \(D_N\) gives degree at most \(M-1\), constant term one and no zero in the closed disk.
With \(n=N-d\), \(\deg H_N<n\) ensures monicity and reciprocity of \(C_N\).
Conjugation of the parameter multiset gives (19), including the power \(z^{M-l}\) and the case \(\lambda=0\).
Each of its \(n\) disk factors has positive argument derivative of integral \(2\pi\), by the geometric series with ratio of modulus less than one.
The \(n\) crossings of \(-1\) are simple.
On any fixed arc the count divided by \(n\) differs from the mass for the displayed Poisson density by \(O((M+1)/n)\).
Only the total variation of the remaining \(M\) arguments is needed, even if some parameters approach the circle.

For even \(N\) the centered trigonometric polynomial is real and periodic, and the change of variable preserves multiplicities.
In \(T+c_0T'\) each old multiplicity loses at most one, and Rolle's theorem for \(e^{\theta/c_0}T\) supplies one zero in each open cyclic gap, including the gap to a single zero's translate.
The count is vacuous for no zeros, and the multipliers \(1+ic_0j\) preserve nonvanishing of the polynomial.
For fixed \(N,s\) the paired real factors give the limiting multipliers
\[
 e^{-sN^2/4}\left(1+s(j-N/2)^2/k\right)^k\longrightarrow e^{-sj(N-j)}.
\]
The leading coefficient tends to one, so no root escapes to infinity and at least \(N-2\) stay on the closed circle with multiplicities in the limit.
This also covers repeated neutral roots and both real endpoints.
At \(s=0\) the count holds initially.
For (3) the prescribed simple zeros, their conjugates and the reciprocal of \(x\) give the full monic divisor \(Q\).
Its off-circle pair exhausts the two possible exceptions, so the real monic quotient has logarithmic measure zero.

### The upper endpoint for all padding and kernels

The product of the roots of \(PC\) equals one, so the multiplicity at \(-1\) is even and even degree then gives even multiplicity at \(1\).
Thus the neutral quadratic product in (20) includes every padding.
For a Gaussian of mean \(b\) and variance \(2\tau/N\), the centering and the scalar in the claim give the exponent
\[
 (j-N/2)b+\tau(j-N/2)^2/N+Nb/2-N\tau/4
 =jb-\tau j(N-j)/N.
\]
The finite sum is integrable for every fixed \(\tau>0\).
This verifies the translated identity directly even beyond the range \(0<t<2\) of the example in v195.

Every factor of \(W\) is nonnegative and increases weakly with \(\cosh y\).
The sign of \(W(y)-W(a)\) thus gives the pointwise comparison (21), and \(W(a)>0\) suffices even if exponentially small.
The all-minus-one comparison need not retain the neutral factors of \(P\).
Extracting \((\cosh y+1)^{N/2}\) gives the stated phase and leaves the indicated sign-changing prefactor.
The phase tends to \(-\infty\) at both ends, favors \(y>0\) over \(-y\), and has positive derivative at zero.
On the positive axis \(y-\tau\tanh(y/2)\) has increasing derivative, starts below \(b\) and tends to infinity.
It crosses \(b\) just once and is still below \(b\) at \(a\) exactly when \(\tau>T_+\).
A closed interval about the maximizer then has positive prefactor bounded away from zero and minimum phase strictly above the maximum on \([-a,a]\).
Its contribution dominates the entire negative integral, with threshold depending only on \(a,b,\tau\).

For heat before convolution the count allows at most one exterior root.
While the measure is positive that root is simple and real by reciprocity and conjugation.
Continuity, monotonicity and persistence of zero from v193 keep it positive until extinction.
At \(e^b\) the neutral quadratics are strictly positive, and the exterior quadratic has sign given by \(\cosh b-\cosh m_s\).
Positive evaluation at \(\tau/N\) therefore gives \(m_{\tau/N}<b\), also in the extinct case.
The semigroup property extends this strict bound to all later times.
Commuting the two diagonal operators allows application of the de Bruijn–Springer inequality with multipliers \(k_j/\binom Nj\) to the heated degree-\(N\) polynomial.
The kernel has measure one multiplicatively and the output stays monic.
Additivity and the nonnegative logarithmic measure of a monic quotient exclude any monic divisor of logarithmic measure at least \(b\).
No root count after arbitrary convolution is assumed.

As \(\lambda\) increases from \(-1\) to \(1\), (1) runs strictly down from \(T_+\) to \(T_-\).
Each fixed interior time gives eventual nonemptiness and a lower bound for both suprema.
Each fixed \(\tau>T_+\) bounds both suprema above eventually.
Taking these limits separately proves (4), with no assertion of attainment, optimality at the lower end or uniformity as the pair varies.

### Arithmetic scope

For the given eligible record the integral \(Q\) witnesses nonterminality.
When (5) holds there is a fixed \(t\) strictly between \(\max(\kappa,T_-)\) and \(T_+\).
The identity kernel and (2)–(3) then meet every variable-padding requirement of (C), with \(d_Q\) the divisor degree.
For a maximizer, comparison with this whole integer polynomial gives (A) by subtraction.
The tangent bound for \((1+u)^{-3}\) gives \(a-b\le3\varepsilon a^{4/3}\log(d_Q/d)\).
Hence \(T_+/\kappa\le60\varepsilon a\coth(a/2)\le135\varepsilon\) since \(a\le1/4\).
The strict obstruction for \(\varepsilon<1/135\) concerns this fixed pair in the limit.
Separately, v193 (B) gives \(m(Q)\le a e^{-Ns/6}\) for any witness, by composition and the monic quotient.
The inverse cube root gain is at least \(a^{-1/3}Ns/18\ge\log(d_Q/d)/360\).
This contradicts (A) in every ambient degree for an eligible maximizer with \(\varepsilon<1/360\).
The conditional comparisons require no assertion of existence of such a maximizer with the prescribed signature.

For fixed nonzero padding, polynomial cancellation and the nonzero heat multipliers with the identity kernel retain the full input, including the entire \(d/2\)-dimensional space of real reciprocal perturbations.
This verifies the observation requirement before extraction.
Neither the divisor alone nor a general convolution with zero coefficients is asserted to be injective.
The construction allows variable real padding and supplies no result for the prescribed padding \((1+z)^{N-d}\).
Negation of the variable-padding assertion requires one nonterminal record with \(0<m(P)\le1/4\) for which every even \(N\), every degree \(d<e\le N\), every allowed padding and kernel and every time meeting the cost for \(e\) exclude every monic integral divisor of degree \(e\) and positive measure.
A fixed pair's limiting exclusion leaves these quantifiers open.
Even the exact negation would supply no sequence of positive total logarithmic measures tending to zero.

### Source completeness and prior evidence

I found the source coverage adequate for these uses.
I used the Smy08 product normalization and accepted Pri08 (1.1) and Theorem 1.1 at statement scope from the retained passage inspection, L461 and R1897.
The unsigned Szegő convention applies directly to the real monic inputs without an integrality hypothesis on the kernel.
I did not re-audit the external proofs.
GMR18 (7.2)–(7.3) matches the boundary derivative with multiplicities.
Nat26 concerns ordinary distinct nodes.
The normalized derivative matrix of C230 and Mat96 at multiplicities one and two has exactly the required value and derivative rows after transposition of the column convention in C230.
The matrix in DJS18 Lemma 16 gives the same comparison at this order.
The multiplicity count in v199 proves invertibility locally without arithmetic restrictions on the nodes.

I inspected the cited pages of Kab25, arXiv:2203.05533v3.
Even \(N\) gives \((-1)^{N-j}=(-1)^j\), with parameter \(2t/N\) in (1.5) and \(\sigma^2=2t\) in (2.6).
Theorem 2.4 and Remark 2.5 cover compact subsets of the open disk in \(X\), including zero.
In (3.8) the substitution \(X=\lambda z\), \(v_*=-t(1+2\lambda u)\) has \(\Re v_*<0\) and \(Xe^{v_*}=\lambda w\).
It gives the saddle of Lemma 3.7 and the expression in (3.12) times \(-z\) equals \(w/(1-\lambda w)=u\), including \(v_*=-t\) at zero.
The contour argument, (3.13) and (3.16) have the stated small-disk restriction.
None supplies the first correction used here.

The mathematical texts of C917 v193, v195 and v196 through lines 595, 404 and 395 matched the digests in R1897, R1901 and R1903 respectively.
I checked the Gaussian formulas and the cyclic zero count directly.
The count in v196 uses only reality after centering, the initial count and fixed degree.
No separation hypothesis, moving time, algebraicity result or catalogue premise from its factor construction enters v199.
At \(\lambda=0\) the two coefficient intervals and exponential interpolation agree in form with v197.
Its squarefreeness requirements and rational estimates supply no premise here.
The v197 text inspected initially matched R1904.
The subsequent change in its first 358 lines was confined to the locator in the separate record example at line 321 and leaves these comparisons unchanged.
C933 v35 through line 438 and C910 v16 through line 239 matched R1890 and R1668 respectively.
I used these two comparisons only for the record and observation conventions.
R515 is self-review evidence for C230.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v199.md#statement) | All hypotheses, degrees, multiplicities, operators, quantifiers and conclusions (1)–(5), including both cost bounds. |
| [Finding](#finding) | [Heated binomial](../../claims/Yin_C_G0917_v199.md#proof) | Equations (6)–(10), differentiated convergence on compact subsets, recurrence, uniqueness, disk maps and strict lower bound. |
| [Finding](#finding) | [First correction](../../claims/Yin_C_G0917_v199.md#correction) | Fixed-time differentiation, Taylor remainders, coefficients in (11)–(12), nonzero slope and zero parameter. |
| [Finding](#finding) | [Polynomial factors](../../claims/Yin_C_G0917_v199.md#polynomial) | Monomial identities (13), derivative induction and both expansions in (14) for bounded coefficients in fixed degree. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v199.md#reflection) | Reversal, product estimate (15), ordered choices and decay after scaling at the interior sample. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v199.md#interpolation) | Nodes, fractional map, polynomial degrees, both terms in (16), phases, last row and rank in (17)–(18). |
| [Finding](#finding) | [Zero exclusion](../../claims/Yin_C_G0917_v199.md#zero-free) | Conjugate logarithms, derivative data, uniform truncation, both exact corrections, fixed degree and empty neutral list. |
| [Finding](#finding) | [Padding and quotient](../../claims/Yin_C_G0917_v199.md#padding) | Formula (19), Poisson density, simplicity, cyclic real zero count, fixed-degree limit, complement and time range. |
| [Finding](#finding) | [Positive real evaluation](../../claims/Yin_C_G0917_v199.md#upper) | Endpoint pairing, translation, (20)–(21), sign comparison, unique maximizer and uniform threshold in the neutral data. |
| [Finding](#finding) | [Kernels and times](../../claims/Yin_C_G0917_v199.md#kernels) | Exterior branch, extinction, heat composition, convolution inequality (22), strict exclusion and both limits of suprema. |
| [Finding](#finding) | [Degree penalty](../../claims/Yin_C_G0917_v199.md#penalty) | Witness at a given record, conditional constants, order of limits, all-degree comparison and full observation before extraction. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_G0917_v199.md#sources) | Parameter match, domains of asymptotic statements, zero-parameter comparison, exact negation and limits for G0001. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and active scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, primitive normalization and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives on all nonzero integer polynomials, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 factor question and full coefficient observation, for context only. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, multiplicities, leading coefficient and additivity of the total logarithm. |
| [Finding](#finding) | [v193 statement](../../claims/Yin_C_G0917_v193.md#statement) | Record and nonterminal conventions, objective (1) and comparison (A). |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0917_v193.md#operators) | Even ambient degree, unsigned composition, kernel class, heat (2), (4) and (B). |
| [Finding](#finding) | [Factor condition](../../claims/Yin_C_G0917_v193.md#condition) | Eligibility, both padding rules, divisor degree, cost and divisibility in (C). |
| [Finding](#finding) | [Comparison proof](../../claims/Yin_C_G0917_v193.md#proof) | Subtraction for a given maximizer and lower bound on the measure of the integral competitor. |
| [Finding](#finding) | [Heat proof](../../claims/Yin_C_G0917_v193.md#heat) | Simple-root identity, dissipation, discriminant, continuity, persistence, circle preservation and rate. |
| [Finding](#finding) | [Factor transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Pri08 normalization, real monic quotient and all-degree comparison (9). |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0917_v193.md#remaining) | Quantifiers for each padding regime and distinction from the full Task. |
| [Finding](#finding) | [Gaussian precedent](../../claims/Yin_C_G0917_v195.md#sharpness) | Formula (14), mean zero and variance only, excluding the example's time restriction from the translated identity. |
| [Finding](#finding) | [Earlier criterion](../../claims/Yin_C_G0917_v196.md#criterion) | Separation assumptions and limiting lower endpoint for comparison only. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0917_v196.md#proof) | Centering, variance and evaluation in (6) at the real point only. |
| [Finding](#finding) | [Circle count](../../claims/Yin_C_G0917_v196.md#quotient) | Rolle argument with cyclic gaps and multiplicities, Fourier multipliers and closed-circle limit. |
| [Finding](#finding) | [Earlier padding](../../claims/Yin_C_G0917_v197.md#statement) | Form of (1) at zero parameter and scope of the earlier squarefree hypotheses only. |
| [Finding](#finding) | [Earlier interpolation](../../claims/Yin_C_G0917_v197.md#exact) | Exponential approximation and linear corrections for comparison. |
| [Finding](#finding) | [Rational cost](../../claims/Yin_C_G0917_v197.md#cost) | Distinction between the rational denominator setting and the present real construction. |
| [Finding](#finding) | [Record convention](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree minimum over all integer polynomials and strict decrease (9). |
| [Finding](#finding) | [Original degree](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and reciprocity for the observation comparison. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rational affine rank of the reciprocal perturbation space. |
| [Finding](#finding) | [Confluent evaluation](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized value and first derivative columns at distinct nodes, for comparison only. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained reading of pp. 255–256, (1.1) and Theorem 1.1, at statement scope. |
| [Finding](#finding) | [L461 source account](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, edition, printed pages, attribution and proof inspection boundary. |
| [Finding](#finding) | [L461 composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned Szegő coefficient rule and multiplicative inequality before the signed conversion. |
| [Finding](#finding) | [Blaschke derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) | ArXiv v2, p. 14, (7.2)–(7.3), boundary derivative and conjugates for attribution. |
| [Finding](#finding) | [Value interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF §3.3(i), (3.3.1)–(3.3.2), distinct nodes only. |
| [Finding](#finding) | [Divided derivatives](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Printed pp. 416–417, normalized rows and Lemma 4 for multiplicities one and two. |
| [Finding](#finding) | [Derivative matrix](../literature/DJS18/Yin_U001.md#djs18-u001) | Lemma 16 matrix comparison only, with the passage identification in R1904. |
| [Finding](#finding) | [Kab25 edition](../../literature/pdf/Kab25--arxiv-v3.pdf#page=1) | Author, title and arXiv:2203.05533v3. |
| [Finding](#finding) | [Kab25 polynomial](../../literature/pdf/Kab25--arxiv-v3.pdf#page=2) | Equation (1.5), sign, degree and heat parameter. |
| [Finding](#finding) | [Kab25 roots](../../literature/pdf/Kab25--arxiv-v3.pdf#page=5) | Lemma 2.1, circle property for attribution. |
| [Finding](#finding) | [Kab25 derivative](../../literature/pdf/Kab25--arxiv-v3.pdf#page=6) | Theorem 2.4, (2.6) and Remark 2.5, disk and zero conventions. |
| [Finding](#finding) | [Kab25 normalization](../../literature/pdf/Kab25--arxiv-v3.pdf#page=18) | Full-disk scope of (3.4) and pure-power Gaussian normalization in (3.6), for comparison. |
| [Finding](#finding) | [Kab25 saddle](../../literature/pdf/Kab25--arxiv-v3.pdf#page=19) | Proposition 3.6 and Lemma 3.7, (3.8)–(3.9), left half-plane and value at zero. |
| [Finding](#finding) | [Kab25 contour](../../literature/pdf/Kab25--arxiv-v3.pdf#page=20) | Restriction of the contour construction to sufficiently small modulus. |
| [Finding](#finding) | [Kab25 saddle derivative](../../literature/pdf/Kab25--arxiv-v3.pdf#page=21) | Formula (3.12) and the scope of the positive half-axis estimate (3.13). |
| [Finding](#finding) | [Kab25 prefactor](../../literature/pdf/Kab25--arxiv-v3.pdf#page=22) | Pointwise small-disk scope of (3.16). |
| [Finding](#finding) | [v193 selection](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selected comparison, contraction and transfer evidence only. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent coverage of (A), (4), (B), Pri08, (9) and the two negations. |
| [Finding](#finding) | [v195 selection](../../claims/Yin_C_G0917_v195.md#decision-last-exterior-time) | Selection of the Gaussian calculation. |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Independent coverage of the variance and multiplier in (14) only. |
| [Finding](#finding) | [v196 selection](../../claims/Yin_C_G0917_v196.md#decision-two-record-interpolation) | Selection of the Gaussian and circle-count arguments. |
| [Finding](#finding) | [R1903](Yin_R_G1903_v1.md#finding) | Independent coverage of v196 (6) and the cyclic multiplicity argument, with the criterion used for comparison. |
| [Finding](#finding) | [v197 selection](../../claims/Yin_C_G0917_v197.md#decision-bounded-interval-transfer) | Earlier comparison and corrected locator outside its scope. |
| [Finding](#finding) | [R1904](Yin_R_G1904_v1.md#finding) | Earlier interpolation and DJS18 Lemma 16, (4.5) on pp. 21–22, at comparison scope only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of bounded-degree attainment and record definition only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the perturbation space and rank convention only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | Self-review of C230 consulted for the normalized confluent matrix only. |
