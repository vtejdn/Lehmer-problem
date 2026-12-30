---
author: Yin
---
# Independent review of Szegő composition at occupied indices two and four

## Finding

At 2026-12-30T10:10 UTC I found the full argument of [C999 v3](../../claims/Yin_C_G0999_v3.md#statement) valid under the stated hypotheses, including the uniform conclusion of the [joint height lemma](../../claims/Yin_C_G0999_v3.md#height).
I checked the entire working candidate of 30,954 bytes and 605 lines at SHA-256 `DFCA199B44F455219128B6217235BD672049D2560C8914FEB97B6EE6819A9B19`.
Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer in a fresh context with no role in proof development or repair.
I received the fixed input, the mathematical objective and the requested checks.
I formed my first findings from the candidate and the relevant mathematical arguments of its fixed inputs before consulting their decisions, source evidence and earlier reviews.
I used no development dialogue, author defense, parallel argument or pending review.

### What the lemma controls

The bound concerns each oriented kernel paired with \(K_0\), for arbitrary real \(\lambda\) separated from zero and one as stated.
The pointwise bound \(2^N\) for the modulus of any kernel covers the bounded degrees.
In even degree the sign substitution preserves monicity and reciprocity.
The product of the unit parameters is one, so both real signs occur with even multiplicity after the nonreal pairs are removed.
Each pair contributes \((1+X)^2-tX\) with \(0\le t\le4\), and the sum of the \(t\)'s is exactly the oriented linear deficit.

Dividing the coefficient of \(X^k(1+X)^{N-2k}\) at index \(j\) by \(\binom Nj\) gives \((j)_k(N-j)_k/(N)_{2k}\).
The factors \((j-\ell)(N-j-\ell)=N^2(y_j-y_\ell)\) account also for the vanishing terms at both ends.
This verifies the Newton expansion (6) including the factor \(\sigma_i^j\) on returning to \(K_i\).
For \(1\le k\le n\), the largest \(2k\) integers through \(N\) have geometric mean at least \(N/e\), giving \(1\le c_k\le e^{2k}\).
Expanding \(T_i^k\) bounds \(k!e_k(t_i)\) even when some entries vanish.

The majority parity leaves at least \(\rho N/4\) distinct nodes since only complementary indices coincide.
Dividing by their linear factors costs a ratio \(1/3\) per zero for radii \(1,4\) in (8).
On the outer circle the exponential majorant for \(W_i-1\) is at most \(C_A T_i\).
The divided difference at \(0,y_1\) removes all orders above one and costs at most \(2N\), so (9) holds with exponential decay relative to \(|q_0|+U\).
Absorption gives \(|q_0|+\bigl|T_1-|\lambda|T_2\bigr|\ll e^{-cN}U\).
If \(U=0\), both oriented kernels equal \(K_0\).
Otherwise a relative error below \(1/3\) gives the ratio bounds in (10) for \(|\lambda|T_2/T_1\) and \(U\le3A\).
Every parity sign pair other than \((1,1)\) costs at least \(2\eta\) in \(|q_0|\), and a negative \(\lambda\) would give discrepancy \(U\) in (9).
This fixes the parity signs without imposing positive original orientations on even indices.

### Uniform interpolation and logarithmic integrals

The defining maximum for \(L\) increases from zero to infinity and \(LT_1\ge\eta\kappa N/2\).
On the circle of radius \(r=L/(2e^2)\), the bound \(e^2(r+1/4)\le L\) gives \(|W_i-1|\le H_i(-L)-1\).
The product expansion yields \(\lambda(H_2(-L)-1)\le2LT_1 H_2(-L)\le2(H_1(-L)-1)H_2(-L)\).
Hence the outer bound is \(3e^{2\kappa N}\) even for unbounded \(\lambda\).
The ratio at \(r/4\) is at most \(1/2\), leaving exponent at most \(-3\rho N\log(2)/16\).
In the contour formula for \(c_k[s^k]E\), higher orders integrate to zero by analyticity and lower ones by decay at infinity.
The Newton basis polynomial of order \(k\) leaves the simple fraction \(1/(y-y_k)\).
The radius divided by the product of the \(k+1\) distance bounds gives \(2(8/r)^k\) as an upper bound.
At \(S=r/32\) the resulting geometric ratio is \(1/4\), so the differentiated series also converges uniformly after multiplication by \(r\).
Since \(rT_1\gg N\), the estimate for \(E'/T_1\) is uniform as either deficit tends to zero.

On the upper semicircle \(ds/d\theta=s\sqrt{4s-1}\), and both halves give the probability density (13).
Each paired fraction in \(g_i\) is the stated average of two functions of positive real part, with convex weights \(t_{i\ell}/T_i\).
Both \(g_i\) and its reciprocal therefore have analytic principal square roots with value one at zero.
Their real parts bound the respective half powers up to \(\sqrt2\).
Taking circular means and then Fatou's inequality gives the boundary estimates.
Cauchy–Schwarz with the half powers of the two reciprocal factors at \(1,-1\) proves both quarter moments in (14).
The rotated logarithms in (15) have a common finite square norm, so summing their norms costs \(O(N)\).
The finite sets of poles and zeros have zero measure.

For \(a=|1-\lambda|\) the choice of \(\delta\) gives \((1+a)\delta\le a/4\), and the disk error is at most \(a/4\).
Thus either small value forces the other modulus to be at least \(2\delta\).
In (17) the larger value contributes at least \(\delta|G_j|\) since \(1/2\le\beta\le2\).
Off the set \(|G_j|\le2\varepsilon_N/\delta\), at least half that contribution must be matched, giving \(|H_i|^{-1}\le(4/\delta)|G_i/G_j|\).
The two quarter moments control the positive logarithms separately.
The exceptional measure is \(O(\varepsilon_N^{1/4})\), hence its integral costs \(O(N\varepsilon_N^{1/8})\) by (15).
The complement of the small values costs at most \(\log(1/\delta)\).
Below \(1/4\) the convex chord bound in \(t\) costs at most \(A/4\) times the integral of \(-\log(1-4s)\) against \(s^{-3/2}ds\), finite at both endpoints.
Above \(1/4\) the density dominates \(s^{-3/2}/(2\pi)\), proving (18).

For the bracket \(B(v)\) in (19), differentiation gives \((B(v)/v)'=-\log|1-v^2|/v^2\).
The primitive tends to zero at zero and has matching limits at one.
The substitution contributes \(2\sqrt t\), giving exactly \(2B(\sqrt{tS})/\sqrt S\), also valid at \(t=0\).
The bound \(B'(v)\ge2\min(v,1/v)\) on the two open intervals dominates the derivative of \(\log(1+v^2)\).
Summation bounds \(2\log H_i(-S)/\sqrt S\) by the integral of the negative part of the full product logarithm.
For a maximizing index, concavity gives \(\log H_i(-S)\ge\kappa N/(64e^2)\), forcing \(S\gg N^2\).
A single tail vanishes for \(t=0\) or \(tS\ge2\), and otherwise costs \(O(S^{-1/2})\) by the integrable rescaled logarithm on \((0,2)\).
Thus the total tail costs \(O(N/\sqrt S)=O(1)\).
Both monic kernels have zero logarithmic measure, so the positive and negative logarithmic integrals of their ratio agree and give (4).

### How the integer coefficients force the hypotheses

The coefficient bounds at multiplicative measure at most two give attainment and a positive minimum in each bounded degree.
Removing a zero root would preserve the measure in lower degree.
In a proper factorization, additivity and nonnegativity on integer factors give a lower degree factor of positive measure at most \(\mu\), also contradicting the strict decrease.
For small \(\mu\), the extreme coefficients have modulus one and Smy71, printed p. 169, gives reciprocity below the strict multiplicative threshold.
There are no fixed roots of inversion, so \(d\) is even.
In any power subfield \(L\) all extensions of a given embedding have the same modulus on \(\alpha\).
For \(\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper subfield would give a lower degree unit of positive measure at most \(\mu\), even allowing equality.
Thus powers preserve degree and a shrinking sequence has \(N\ge d\to\infty\).

In sampling, the variance bound gives \(|b|\le1-x\) and \(a=x+b/(N-1)\).
A single equality of labels contributes \(bu^{j-2}/N\) with the inclusion-exclusion sign.
Two or more distinct equalities reduce the number of free labels by at least two.
The conditional product of the class means differs from \(u^j\) by \(O_j(1-x)\) because \(1-q_k\le k^2(1-u)\) and all means have modulus at most one.
Division by the distinct-label probability and replacement of \(1/N\) by \(1/(N-1)\) preserve the error in (21).
For \(N>2\), \(a=1\) forces identical parameters and hence one of the two signed identity kernels.
The occupied second coefficient would force the same alternative for both kernels, contradicting three distinct outputs.
The positive deficits \(1-a_i\) of the second multipliers have ratio \(\lambda\ne1\), so exchange permits \(0<\lambda<1\) and preserves the divisibility condition.

The bounds \((N-2)(1-x)\le(N-1)(1-a)\le N(1-x)\) justify division even near \(a=1\).
Substitution in the fourth and sixth moments changes the first correction factors from \(6,15\) to \(4,12\), respectively.
The quadratic errors remain \(O((1-a)/N^2)\), giving both identities (22).
Equality of \(S_4\) gives \(|a_1-a_2|\ll1/N\), while \(r_2(a_1-a_2)\) is a nonzero integer.
Reciprocity and \(r_1=0\) give \(p_2=-2r_2\), and the exterior product bounds every fixed \(|p_j|\) by \(N+e^{j\mu}-1\).
Thus \(|r_2|\asymp N\) and \(|a_1-a_2|\asymp1/N\).
The partitions of six with parts at least two give \(-p_6/6+p_2p_4/8+p_3^2/18-p_2^3/48\).
The last term is \(r_2^3/6\) and dominates the \(O(N^2)\) remainder.
Equality of \(S_6\) now makes the bracket in the spacing argument \(O(1/N)\), and substitution of \(S_4\) gives \(1-a_1+O(1/N)\) for that bracket.
The nonzero integers \(r_2(1-a_i)\) give the matching lower bounds.
Taking ratios yields absolute lower bounds on \(\lambda\) and \(1-\lambda\), and \(T_i=N(1-x)/(1+u)\asymp1\).

In C345 v149 (2), \(j=2\le d\), \(B=1\) and \(0<b_P\le\mu\) give an exterior term \(O(\mu/d)\) and a vanishing error.
I checked the reflected discriminant estimate used there at power degree \(d\), where the squared normalized first moment is \(O((2\mu+\log(2d))/d)\).
Hence \(p_2(P)=o(d)\) and \(|p_2(C)|\gg N\).
Divisor inversion gives \(c_h(2)=\mu_{\rm Mob}(h)+2\mu_{\rm Mob}(h/2)\), of modulus at most three.
For a new fixed cutoff \(B\) large enough, the orders with \(\varphi(h)>B\) contribute at most \(3N/B\le |p_2(C)|/2\).
The prime power bound leaves only finitely many orders at or below this cutoff.
One multiplicity is therefore \(\gg N\).
At its nonzero root the Euler derivatives through order \(s-1\) would yield an invertible Vandermonde system on the \(s\) occupied indices if the multiplicity reached \(s\).
Thus the support supplies an absolute positive proportion and all three parameters of the lemma are uniform.

### Transfer, divisibility and examples

The common leading coefficient converts any full support real relation into the stated affine form.
Reduction modulo \(P\) gives equivalent divisibility of \(B_1,B_2\) since \(P\mid R\) and \(\lambda\ne0\).
The simple factor \(P\) is removed by common division exactly when both outputs contain it.
The sign changes preserve integrality and multiply the normalized coefficients by \(\sigma_i^j\).
The unsigned composition inequality first gives \(0\le m(B_i)\le\mu\).
For \(K_0+\tau\widetilde K_i\) and its output the constant term \(1+\tau\) ensures nonvanishing except possibly at the single discarded phase.
The phase mean is the logarithm of the larger modulus, including equal nonzero moduli by the boundary form of Jensen's formula.
A zero first entry gives the constant modulus of the second, and common zeros occur only on a null set.
The bounded positive part and the integrable lower bound from the first polynomial give a finite integral of the negative part by Tonelli, justifying (25).

A positive orientation retains nondivisibility for that output.
If both orientations are negative and both reflected outputs vanish modulo \(P\), then \(1-\lambda\ne0\) forces \(P\mid R(-X)\).
Every root of \(C(-X)\) is torsion, so \(P\mid P(-X)\).
The resulting pairs of opposite nonzero conjugates contradict degree preservation under squaring.
For a reflected or unchanged numerator avoiding \(P\), irreducibility and separability give the entire simple nontorsion pole class \(D_1=P\).
All other poles are torsion.
The nonconstant quotient has an integral presentation with denominator \(R\) of measure \(\mu\le1\) and identity change of coordinates.
In C147 v304 the positive order difference survives a common multiplier, and its selection includes the whole realized class.
There \(Z\ll(1+H)e^{8H}\) and \(\log(2+Z)\ge1+H\), so cubing gives the factor \(e^{-24H}\).
Here \(H=h(R,\widetilde B_i)\) is uniformly bounded, contradicting \(\mu\to0^+\).

For the examples, \(N-q\ge N/2\) gives \(0<t_b<4\) and \(N-t_b>0\), including \(q=m=2\).
At \(j=qk\) the multiplier loss times \(\binom mk\) equals \(b\binom{m-2}{k-1}\), with zero loss at both endpoints.
The differences give the midpoint and the exact common factor \((1+X^q)^{m-2}\) since \(X^q\) is coprime to \(1+X^q\).
The three reduced polynomials have only torsion roots.
The case \(q=2\) meets (1), and the proportion is at most \(3/(2q)\) for growing \(q\).

### Evidence and limits

I checked the selected decisions and applicable finding bindings for C933 v35, C917 v193, C345 v149 and C147 v304.
The mathematical texts before the appended assessments of C933 v35, C917 v193 and C147 v304 match the respective candidate digests in R1890, R1897 and R2547.
I used the established project estimates at the interfaces below and checked their substitutions and normalizations.
I reused the recorded inspection of Hay59's centered formula (1.2).
For the phase sum I accepted the recorded reading of Pri08's indexed original text on printed pp. 255–256, including (1.1) and Theorem 1.1 (1.2) for complex inputs of degree at most \(N\).
I found no missing source support for the steps used here.
I did not independently audit the original external proofs or repeat the full earlier project audits.

The exclusion holds for every allowed padding with \(r_1=0\) and \(r_2r_4\ne0\) below an absolute positive threshold.
The argument supplies no analogous exclusion for \(r_4=0\) or for a growing first occupied index.
C345 v1036 serves only as context.
This finding addresses the intermediate proposition and lemma and leaves the unrestricted Task undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0999_v3.md#origin) | I checked the proposed use of two compositions on the same padded record. |
| [Finding](#finding) | [Proposition](../../claims/Yin_C_G0999_v3.md#statement) | I checked the full hypotheses, real affine relation, survival condition and absolute threshold. |
| [Finding](#finding) | [Joint height lemma](../../claims/Yin_C_G0999_v3.md#height) | I checked the uniform quantifiers, orientation, degenerate deficits and bounded degrees. |
| [Finding](#finding) | [Multiplier polynomials](../../claims/Yin_C_G0999_v3.md#nodes) | I checked the pairing, factorial normalization, endpoint zeros and bounds (5)–(7). |
| [Finding](#finding) | [Parity and signs](../../claims/Yin_C_G0999_v3.md#signs) | I checked the zero count, disk inequality, absorption and sign conclusions (8)–(10). |
| [Finding](#finding) | [Disk recovery](../../claims/Yin_C_G0999_v3.md#disk) | I checked the scale, the large multiplier bound and coefficient recovery through (12). |
| [Finding](#finding) | [Circle integrals](../../claims/Yin_C_G0999_v3.md#circle) | I checked the image density, the two reciprocal moment bounds and the square norm estimate. |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G0999_v3.md#small) | I checked the separation, derivative comparison, exceptional measure and extension to zero in (16)–(18). |
| [Finding](#finding) | [Finite integral and tail](../../claims/Yin_C_G0999_v3.md#tail) | I checked (19) across the singularity, the quadratic lower bound on the interval length, (20) and the height identity. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0999_v3.md#sampling) | I checked the uniform collision errors, the identity kernels, exchange of outputs and (21)–(22). |
| [Finding](#finding) | [Integer spacing](../../claims/Yin_C_G0999_v3.md#spacing) | I checked (23), the sixth coefficient, the common slopes and both separations in (24). |
| [Finding](#finding) | [Padding multiplicity](../../claims/Yin_C_G0999_v3.md#support) | I checked the trace bound, inversion, bounded orders, Vandermonde argument and use of the lemma. |
| [Finding](#finding) | [Integral quotient](../../claims/Yin_C_G0999_v3.md#transfer) | I checked the complex phase average, the orientation alternatives, the exact pole class and the contradiction. |
| [Finding](#finding) | [Examples and limits](../../claims/Yin_C_G0999_v3.md#scope) | I checked the multipliers, coefficient changes, gcd, torsion roots and support proportions. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum over all integer competitors, reciprocity, irreducibility and preservation of power degrees. |
| [Finding](#finding) | [C917 v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | I checked the real reciprocal kernel definition and unsigned binomial convention. |
| [Finding](#finding) | [C917 v193 transfer](../../claims/Yin_C_G0917_v193.md#transfer) | I checked the single composition estimate for measure zero padding. |
| [Finding](#finding) | [C345 v149 estimate](../../claims/Yin_C_G0345_v149.md#statement) | I checked (2) for the second power of a nontorsion unit with the original degree as cutoff. |
| [Finding](#finding) | [C345 v149 proof](../../claims/Yin_C_G0345_v149.md#powers) | I checked embedding multiplicities, the reflected mean and the exterior term at that power. |
| [Finding](#finding) | [C147 v293 height](../../claims/Yin_C_G0147_v293.md#cost) | I checked the probability integral and the maximum norm for the integer pair. |
| [Finding](#finding) | [C147 v293 presentation](../../claims/Yin_C_G0147_v293.md#upper) | I checked the determinant one normalization and common box estimates used in v304. |
| [Finding](#finding) | [C147 v293 pole rows](../../claims/Yin_C_G0147_v293.md#sharp) | I checked the difference of orders and the length bound used in v304. |
| [Finding](#finding) | [C147 v304 bound](../../claims/Yin_C_G0147_v304.md#models) | I checked the unreduced integral presentation, the full class of simple nontorsion poles and the exponent in (2). |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total logarithm, leading coefficient, multiplicities and circle formula. |
| [Finding](#finding) | [Smy08 degree bounds](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the reported degree estimate used for the uniform error in C345 v149 at its stated inspection depth. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and boundary zeros for the logarithmic means. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md#composition) | I checked the recorded complex domain and multiplicative inequality for the phase sum. |
| [Finding](#finding) | [L461 normalization](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | I checked the unsigned multiplier before the signed change of variables and the statement acceptance on lines 14–21 of L461. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict reciprocity threshold used in the record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded primary inspection and the scope of its endpoint qualification. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm and embedding multiplicities behind the record reduction. |
| [Finding](#finding) | [C345 v108 energy](../../claims/Yin_C_G0345_v108.md#phases) | I checked the first term of (3) at the degree of the square. |
| [Finding](#finding) | [C147 v303 selection](../../claims/Yin_C_G0147_v303.md#statement) | I checked the whole class selection and its absolute lower bound as used in v304. |
| [Finding](#finding) | [C147 v303 lower bound](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the use of an individual nontorsion factor after substitution. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the total logarithmic normalization and degree ranges of the recorded theorem and Corollary 2. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked prior coverage of the record argument and degree descent. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | I checked prior coverage of the composition formula and its measure estimate. |
| [Finding](#finding) | [R562 v149](Yin_R_G0562_v149.md#moving-powers-central-width) | I checked the reviewed trace estimate and the exact power orbit inputs. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I checked prior coverage of the pole class bound and its selected inputs. |
| [Finding](#finding) | [Three rational lines](../../claims/Yin_C_G0345_v1036.md#statement) | I checked the comparison statement only as motivation. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the restricted conclusion with the full polynomial domain and both alternatives. |
