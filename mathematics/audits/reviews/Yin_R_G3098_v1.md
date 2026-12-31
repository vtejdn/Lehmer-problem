---
author: Yin
---

# Independent review of the derivative resultant bound for complete primitive norms

## Finding

At 2026-12-31T10:05 UTC I found the full argument of [C1016 v2](../../claims/Yin_C_G1016_v2.md#statement) sound for its stated hypotheses, including the case \(\mu=0\) in (1).
The sufficient condition for \(L_*=0\) and its record application use the entire sentence surrounding (2), including proportionality for every earlier coefficient.
I found one inaccurate finite-place locator, identified below with the applicable evidence.
It leaves no mathematical premise unresolved.

I reviewed the working file with SHA-256 `3D7B8A7461151641EEADE91011613D030A9F8D0617BBC2B97B1F2E8FE9A84479` for Sheng Yin as a separate Codex agent with no role in proof development.
The assignment supplied project context and the status of earlier work.
I formed my initial findings from the candidate and the relevant mathematical sections of the cited inputs with assessment histories excluded.
Only then did I consult the fixed input selections, their review evidence, the source audits and the cited Task and strategy passages.
I received no development dialogue, defense or earlier verdict on this candidate.
This finding covers the intermediate argument and its examples only.
It makes no Task decision.

### Determinants and the two initial coefficients

Every nonzero output coefficient of \(F\) is a polynomial in \(T\) of degree below the minimal degree \(d\), so its value at each \(\alpha_i\) is nonzero.
This also applies to a nonzero coefficient of \(f_0\).
The splitting field is finite Galois over \(\mathbb Q\), and invariance of each product coefficient makes that algebraic integer rational.
Thus both \(D\) and the product of the constant terms in \(X\) are nonzero integral Laurent polynomials.

The two blocks of \(r\) shifts define a square map to degrees below \(2r\).
For a first input of degree \(r\), eliminating its multiples contributes \(a^r\) up to the chosen sign, and multiplication by the second input modulo the first has diagonal entries \(B(\beta)\) in the successive linear-factor basis.
This works for repeated roots and a second input of smaller degree.
Block subtraction and homogeneity hold as determinant identities even when the specialization of the first input loses degree.
Each row of the derivative block contributes a factor \(X\), so \(M\ge r\).
Over \(\mathbb Q(Y)[[X]]\), \(B_0(0)=1\) and \(\partial B_0/B_0\) has zero constant coefficient.
Subtracting its multiple of \(F\) removes all terms below \(k\) and leaves \(k f_k\) at \(k\).
Possible poles in the coefficients of \(B_0\) require no evaluation on the torus.
The coefficient at \(rk\) is consequently \(k^r\operatorname{Res}_T(f_0,f_k)\), of measure at least \(r\log k\) under (2).

In the independent copy, subtracting the first block after \(X'=(1+w)X\) leaves \(w\partial F+O(w^2)\).
The coefficient at \(w^r\) is \(W\), and a term of total degree \(n\) becomes a multiple of \(X^n\), proving \(S\ne0\) and \(N\le M\).
A common rotation preserves product Haar measure.
Taking its lowest coefficient, the lowest remaining \(X\)-power and successive extreme Laurent coefficients in \(Y\) gives the lower bound in (3) with exactly \(e^{-sN}|\Delta|\).
This works with an empty tuple \(Y\) as well.

### Variation and possible poles

Conditional on \(Y\), both leading coefficients and the pair resultant are nonzero almost everywhere.
The reflected pair estimate follows by expanding the two squared distances inside the disk and using inversion for the exterior points.
Each leading coefficient and each root scale enters the logarithmic bound \(r\) times.
The smoothing inequality costs \(-r^2\log(t)/2\).
At fixed \(t<1\) the series is absolutely summable and the two independent angles turn every moment product into a squared modulus.
The coefficient against \(T^k\) is the reflected power sum divided by \(-2k\), including boundary roots by the stated integrable logarithmic bound for \(t\) near one.
Keeping one nonnegative term and passing to the limit gives precisely \(4k\) in (4) and the upper bound in (3).

For the first gap \(k\) below \(b\), comparing the coefficient at order \(k\) in the logarithm of the normalized reversed polynomial gives \(\sum\beta^k=-k a_{b-k}/a_b\).
Only exterior roots contribute to the reflection error, bounded in total by \(2kUe^{kU}\).
The ratio itself can fail to be integrable, for example when \(f_0=(Y-1)T+1\).
Its log modulus is the difference of two integrable logarithms, with mean at least \(-H(s)\).
For \(Z=2|\widehat L(k,Y)|+2U\), the reflected moment bound \(|\widehat L|\le b/(2k)\) and \(\mathbb E U\le H(s)\) give \(Z\in L^1\).
The lower bound \(\log Z\ge\log|a_{b-k}/a_b|-kU\) controls its negative logarithmic part.
Consequently concavity applies to \(Z\) without any moment assumption on the ratio or on \(e^{kU}\).
Jensen in \(X\) bounds the mean absolute Fourier error from replacing \(L\) by \(V_s\) by \(H(s)-m(f_0)\).
If (5) failed, \(k\le r\) would give a mean modulus above \(1/4\), forcing the left side of (4) above \(1/4\).
The right side would be at most \(2/1000+s_0M\le3/1000\).

### Content and the finite-place citation

The link to [C933 v4, inputs](../../claims/Yin_C_G0933_v4.md#inputs) describes the origin of that proof.
The valuation conventions occur in its [statement](../../claims/Yin_C_G0933_v4.md#statement) and [extension calculation](../../claims/Yin_C_G0933_v4.md#weights).
For a prime above \(p\) in the splitting field, the integer ideal order divided by its ramification index restricts to \(v_p\).
The degree sum guarantees such a prime.
Only one extension is used for each \(p\).

Dividing each factor by a coefficient of minimal valuation gives nonzero reductions in a Laurent polynomial domain, so \(v_p(c_D)=\sum_i t_i\).
The adjugate row selecting the constant column expresses the signed determinant as a combination of the two inputs with integral polynomial multipliers.
Evaluation at \(\alpha_i\) bounds every coefficient valuation below by \(t_i\), even after collecting terms in the shared \(Y\).
Hence \(t_i\le v_p(\Delta)\).
Primitivity supplies one coefficient polynomial with a unit entry for each \(p\).
On any \(r+1\) indices of depth at least \(y\), applying the Vandermonde adjugate to its values forces determinant valuation at least \(y\).
Each pair occurs with probability \(\binom{r+1}{2}/\binom{b_y}{2}\) in such a subset when \(b_y>r\).
The sum of all pair valuations is \(v_p(\Delta_P)/2\).
Including \(b_y\le r\) and integrating the resulting bound up to \(u=v_p(\Delta)\) costs \(O(r(u+\sqrt{u v_p(\Delta_P)}))\).
Weighted Cauchy–Schwarz gives (6), including \(|\Delta|=1\).
The Vandermonde row lengths are at most \(\sqrt d\max(1,|\alpha_i|)^{d-1}\), giving \(\log\Delta_P\le d\log d+2(d-1)\mu\).
Using (3) at \(s/4\) with \(sN\le r\) now gives (7).

### Annular averaging and contact

Off null sets both \(Q_j(0)\) are nonzero.
The common upper bound \(m_T(F)+2r\) follows from \(|\alpha_i|\le e^\mu\le e\) and the one-variable factorization.
Subtracting the two log moduli separately from this bound controls the boundary absolute log ratio by \(B_1+B_2\) in the mean.
Jensen gives the same bound on the two zero sums, counting even factors that cancel.
There is no order at the origin to charge.
The estimate is independent of the auxiliary \(\rho\), so no jointly measurable choice of \(\rho\) is needed.

For \(u=|z|/\rho\) the analytic kernel has mean magnitude \(2u/(1-u^2)\le6/s\).
For a rescaled zero or pole \(a\), the Blaschke numerator is at most \(2\log(1/|a|)\).
For \(|a|\le1/4\) both denominator distances are bounded below.
Otherwise, after rotation, the part with angle magnitude at least \(s\) contributes at most \(36/(\pi s)\) to the mean reciprocal product.
On the remaining part one distance is at least \(s/12\) and the other at least \(\sqrt{(u-|a|)^2+\theta^2}/6\).
The inverse square root integrates to at most \(2\pi s+2s\) before normalization, by splitting at distance \(s\) from its singularity.
The radial Jacobian is \(\rho\le1\) and \(2\pi|I_s|\ge s\), giving the cited \(700/s\) bound and hence the factor \(1400/s\).
This permits zeros on intermediate circles.
The two averaged constant logarithms are nonnegative by integrality, with the second averaged over all \(i\) before taking that sign.
This proves (8) and gives finite \(K_1\) almost everywhere.

Fourier integration bounds every coefficient of \(Q_i\) by (9).
For an exterior \(\beta\) and a closest \(\alpha_i\) to \(1/\beta\), choose \(j\) with \(\alpha_j=1/\alpha_i\).
Then \(T^rQ_j(1/T)\) vanishes at \(\alpha_i\) and at \(1/\beta\) equals \(\beta^{-r}\partial F(\beta,z,Y)\).
This inversion uses no conjugation.
In the disk case \(Q_i\) gives the same conclusion without reversal.
Both coefficient bounds control the derivative along the segment in \(|T|\le e\) and the value itself at distance at least one.
All subtractions agree with \(\partial F\) at the moving root where they are used, so multiplication is legitimate with multiplicity.
The factor \(|a_r|^r\prod b(\beta)^r=e^{rh}\) supplies the second copy of \(rh\) in the logarithmic inequality.
The exceptional zero sets of \(D,W,a_r\) are null.
Upper bounds on compact annuli and Jensen at the first nonzero coefficient give finite logarithmic means.
Using \(M s\le r\) and \(r\log J-m(W_0)\le r L_*\) after averaging \(\log(J+K_1)\) yields (10).

### Energy and removal of the smaller radii

Expansion of the norm in the roots of \(A\) gives \(|D|=|a_r|^d\prod_\beta |P(\beta)|\).
Reciprocity removes \(b(\beta)^d\) at every exterior root, giving \(d h-\log|D|=\sum_\beta e_\beta\).
The pointwise calculation of C904 v290 applies to every such \(w_\beta\) in the closed disk away from the \(\alpha_i\).
For \(\delta_i=|w_\beta-\alpha_i|\), the circles of radii \(\delta_i/(4d)\) and \(e^{-M_\beta}/(4d)\) centered at \(\alpha_i\) and \(w_\beta\) are separated.
Their mutual energies therefore sum to \(e_\beta\).
After subtraction of the appropriate masses on the unit circle, the mixed energy differs from \(e_\beta\) by at most \(\mu+1/2+1/4\).
The first self-energy has diagonal \(d\log(4d)+e_\beta\) before subtraction and distinct pairs contribute at most \(-\log\Delta_P\) by two circle averages.
The unit circle terms add at most \(2d(\mu+1/2)\).
The other self-energy is at most \(\log(4d)+M_\beta+1/(2d)\).
These finite sums of circle measures have finite energy and the differences have mass zero, as required for energy Cauchy–Schwarz.
Absorbing \(\sqrt{|e_\beta|q}\le(|e_\beta|+q)/2\) with \(q=\log(4d)+1/(2d)+M_\beta\) gives the claimed absolute bound.
Concavity over the \(r\) roots with multiplicities and the annulus, followed by (10), gives (11).

The radial means of \(h\) lie above \(H(s)\) and those of \(\log|D|\) lie below \(m(D)=m(D_0)+\log c_D\).
Thus the sign of the content cost in (12) is positive.
For \(d\ge C_1r^2\) the linear coefficient of \(H_*\) is \(O(r^2/d)\) and the squared coefficient of \(\sqrt{H_*}\) is \(O(r^3\ell/d)\).
These cost at most \(H_*/2+O(E_s^2)\) since \(B_s\ge r\), giving (13).
Iteration fixes the polynomial first, so \(2^{-j}H(0)\to0\) requires no uniform coefficient bound.
The increment \(j\log4\) in \(B_s\) is summable with weights \(2^{-j}\), as is its square root.
At \(s_0\) the extra logarithm is \(\log(1000r^2)=O(r+\ell)\).
For \(E_{s_0}\le1\) the squared error is absorbed by the linear one.
For \(E_{s_0}>1\) or \(d<C_1r^2\) the error in (1) dominates \(c/r\) after enlarging its absolute constant.
Nonnegativity of the primitive integral measure covers those cases.
The relative error tends to zero under the stated \(r^4\ell(r+\ell+L_*)=o(d)\) hypothesis.

### Record scope, examples and source limits

Shrinking strict records have growing degree and eventually meet the unit and reciprocity assumptions by strict minimality and Smyth's threshold.
Positive measure excludes torsion.
Voutier's Corollary 2 gives \(\mu=d h(\alpha_i)>2/\log^3(3d)\).
Hence \(r=O(1/\mu)\) gives \(r=O(\ell^3)\), and with \(L_*=0\) the size condition follows from \(O(\ell^{16})=o(d)\).

The proportionality preceding (2) matters.
For example \(F=T^2-1+X(T-1)+X^n\) with \(n\ge6\) has \(\operatorname{Res}_T(f_0,f_n)=1\) and a nonproportional \(f_1\).
Here \(W=X^2 F(1-nX^{n-1},X)\) has initial term \(-2nX^{n+1}\).
Thus \(L_*=\log((n+1)/2)-\tfrac12\log(2n)\) is positive and unbounded.
This tests the implication to \(L_*=0\) if one reads only the displayed nonvanishing in (2).
It gives no counterexample to (1).

In the candidate's first example the formal resultant with the constant \(1\) is one, and neither later exponent changes the initial calculation.
For \(1+TX^k\) the formal resultant of \(1,T\) is a unit.
Reciprocity gives \(\prod_i(1+\alpha_i X^k)=P(-X^k)\), whose measure is \(\mu\) by invariance of Haar probability under the power map and rotation.
Here \(H(s)=0\) for \(s\ge0\), so the two-exponent assumption is essential to (5).

I accepted the external statements at the scopes documented in the local source inspections and checked their application here.
The normalized torus integral comes from Den09 and the explicit root sum follows from Hay59 (1.2) after removing powers at zero.
Boundary zeros are allowed.
The display issue in Hay59's electronic Theorem 1 and the repeated integration order in Tao11's Theorem 1.7.21 do not affect the cited centered formula or the use of Theorem 1.7.15 on nonnegative parts.
I did not re-audit the original source proofs.
The cited prior project findings were checked for their input coverage only.
The estimates give no unconditional construction or general gap for the remaining families.

### Confirmed inputs

At 2026-12-31T10:07 UTC I checked the revised working copy of C1016 v2 with SHA-256 `706560E6D61F8CFC99C4AEA2ECB989DD5A4753326A8F7A76FCAB84C05F2F2027`.
Each of the two supplied replacements occurred exactly once.
Reversing just those replacements in memory reproduced the reviewed SHA-256 `3D7B8A7461151641EEADE91011613D030A9F8D0617BBC2B97B1F2E8FE9A84479`.
The record application now requires proportionality for every \(j<k\) together with the nonvanishing in (2) and the hypothesis on \(f_0\).
The revised finite-place references identify integer prime ideal orders, their change under extension, the normalization \(v=\nu_{\mathfrak p}/e\) with \(v(p)=1\), and multiplicativity of the Gauss norm.
I checked that all five links in the two revised sentences resolve uniquely to the relevant passages already bound below.
The earlier locator issue is resolved and the example concerning (2) still explains the need for proportionality.
The independent finding applies unchanged to the revised input, with no remaining issue in either clarification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1016 v2 statement](../../claims/Yin_C_G1016_v2.md#statement) | I checked all hypotheses, (1), the full sufficient condition and the record consequence. |
| [Finding](#finding) | [Parameter circle](../../claims/Yin_C_G1016_v2.md#origin) | I checked the roles of the two resultants and the dependence on output widths. |
| [Finding](#finding) | [Two resultants](../../claims/Yin_C_G1016_v2.md#two) | I checked the formal degrees, derivative coefficient, independent copy and Jensen lower bound in (3). |
| [Finding](#finding) | [Fourier detection](../../claims/Yin_C_G1016_v2.md#variation) | I checked the cross pairs, radial limit, logarithmic treatment of poles and (4)–(5). |
| [Finding](#finding) | [Content](../../claims/Yin_C_G1016_v2.md#content) | I checked both adjugates, the depth count, the discriminant and (6)–(7). |
| [Finding](#finding) | [Annular estimate](../../claims/Yin_C_G1016_v2.md#annulus) | I checked the two boundary costs, zeros and poles, radial probability and (8). |
| [Finding](#finding) | [Moving roots](../../claims/Yin_C_G1016_v2.md#contact) | I checked (9), root-specific choices, exterior inversion, integrability and (10). |
| [Finding](#finding) | [Comparison and iteration](../../claims/Yin_C_G1016_v2.md#comparison) | I checked the signed energy constants, (11)–(13), the remainder and all degree ranges. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1016_v2.md#limits) | I checked the two formal resultants, the exact product, its measure and the scope left open. |
| [Finding](#finding) | [C904 v290 normalization](../../claims/Yin_C_G0904_v290.md#statement) | I checked the polynomial hypotheses and the definitions of the two energy constants. |
| [Finding](#finding) | [C904 v290 point estimate](../../claims/Yin_C_G0904_v290.md#energy) | I checked the Vandermonde bound and (4) at each inverted or interior root. |
| [Finding](#finding) | [C345 v172 signed energy](../../claims/Yin_C_G0345_v172.md#disk) | I checked the zero-mass and finite-energy requirements for the circle differences. |
| [Finding](#finding) | [C904 v290 finite norms](../../claims/Yin_C_G0904_v290.md#finite) | I checked multiplicativity after rescaling to nonzero reductions. |
| [Finding](#finding) | [C904 v290 annulus](../../claims/Yin_C_G0904_v290.md#annulus) | I checked the scaled kernel and both distance integrals for a ratio with nonzero constant terms. |
| [Finding](#finding) | [C345 v901 annulus](../../claims/Yin_C_G0345_v901.md#annulus) | I checked the differentiated Poisson formula and the local singularity estimate. |
| [Finding](#finding) | [C904 v290 iteration](../../claims/Yin_C_G0904_v290.md#iteration) | I checked the fixed-input order of limits and the change to the errors of (13). |
| [Finding](#finding) | [C954 v1 determinant](../../claims/Yin_C_G0954_v1.md#comparison) | I checked the triangular multiplication argument with multiplicities and a padded second degree. |
| [Finding](#finding) | [C345 v331 cross pairs](../../claims/Yin_C_G0345_v331.md#energy) | I checked conditional independence, the reflected distances and squared moments. |
| [Finding](#finding) | [C345 v331 circle kernel](../../claims/Yin_C_G0345_v331.md#logarithms) | I checked the normalization and convergence of the boundary Fourier coefficient. |
| [Finding](#finding) | [C933 v4 cited passage](../../claims/Yin_C_G0933_v4.md#inputs) | I checked that this passage gives proof background and omits the valuation convention. |
| [Finding](#finding) | [C933 v4 ideal orders](../../claims/Yin_C_G0933_v4.md#statement) | I identified the integer ideal valuation used before normalization. |
| [Finding](#finding) | [C933 v4 field extension](../../claims/Yin_C_G0933_v4.md#weights) | I checked restriction to the rational field and the ramification factor. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked eventual nonzero unit endpoints, irreducibility, reciprocity and increasing degree. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, finiteness and the rational fixed field for the invariant coefficients. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the degree, nontorsion condition and explicit bound for total measure. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor and inclusion of the leading coefficient. |
| [Finding](#finding) | [Den09 torus measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked normalized Haar integration and integrability of Laurent logarithms. |
| [Finding](#finding) | [Den09 root formula attribution](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from the centered formula with monomials removed. |
| [Finding](#finding) | [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the sign, multiplicity and treatment of boundary zeros on rescaled circles. |
| [Finding](#finding) | [Tao11 Theorem 1.7.15](../literature/Tao11/Yin_U001.md#fubini) | I checked both orders for nonnegative Borel functions on finite product spaces. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked division of the integer valuation by the ramification index. |
| [Finding](#finding) | [Stacks Project local inputs](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the recorded scope of the number-field valuation facts. |
| [Finding](#finding) | [Stacks Project Tag 09E8](../literature/The26b/Yin_U001.md#source-and-inspection) | I checked existence of a prime above each rational prime by the separable degree sum. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked strictness and conversion from multiplicative to logarithmic measure. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope for the record application. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the constant endpoint is irrelevant to the record application. |
| [Finding](#finding) | [R2229](Yin_R_G2229_v1.md#finding) | I verified coverage of the point estimate, finite norms, annulus and iteration in C904 v290. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | I verified coverage of the annular calculation in C345 v901. |
| [Finding](#finding) | [R562 v331](Yin_R_G0562_v331.md#averaged-band-resultant-review) | I verified coverage of cross pairs and boundary Fourier moments. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I verified the distinction between the origin and valuation passages in C933 v4. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified coverage of the eventual strict record hypotheses. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | I verified coverage of the determinant argument in C954 v1. |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | I verified the binding to the disk energy calculation in C345 v172. |
| [Finding](#finding) | [S80 test](../../strategies/Yin_S_G0080.md#test) | I checked the question of dependence on both output widths as context. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context for the assignment. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the distinction from Task completion. |
