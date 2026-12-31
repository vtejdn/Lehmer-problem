---
author: Yin
---

# Independent review of the derivative resultant bound for complete primitive norms

## Finding

I find the proof of C1016 v2 complete under its stated hypotheses, including the sufficient condition for \(L_*=0\) and the application to shrinking strict records.
The finite place citation in line 204 needs a locator correction, detailed below.
The estimate is unchanged.

I performed this review for Sheng Yin at 2026-12-31T10:05 UTC as an isolated agent with no role in developing the proof.
I checked the full statement and argument in the working version of C1016 v2 with SHA-256 `3D7B8A7461151641EEADE91011613D030A9F8D0617BBC2B97B1F2E8FE9A84479`.
The delegation supplied project context and earlier adoption identifiers.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld, then checked the selected input decisions, pertinent review passages and local source evidence.
I used no proposer dialogue or defense.
This finding concerns the intermediate claim alone.

### Integral polynomials and formal degrees

Each nonzero coefficient polynomial in \(T\) of either \(F\) or \(f_0\) survives evaluation at every \(\alpha_i\) since its degree is less than \(d\).
The splitting field is finite Galois over \(\mathbb Q\), and permutations of the roots fix both products coefficientwise.
Their coefficients are rational algebraic integers.
In particular the constant coefficient in \(X\) of \(D\) is a nonzero integer Laurent polynomial in \(Y\).

In the two blocks of \(r\) shifts, subtracting corresponding rows preserves the determinant and scaling the second block by \(u\) contributes \(u^r\).
For a first polynomial of degree \(r\) with leading coefficient \(a\), elimination of its leading terms contributes \(a^r\) up to the fixed sign.
Multiplication by the second polynomial in the quotient has the root values on the diagonal in the successive product basis, even with repeated roots or a degree drop in the second polynomial.
This gives the required formal resultant throughout.

Each row from \(\partial F\) is divisible by \(X\), so \(M\ge r\).
Under (2), \(B_0(0)=1\) and \(\partial B_0/B_0\) has zero constant term.
After subtraction the second block starts at \(kX^kf_k\), giving the coefficient \(k^r\operatorname{Res}_T(f_0,f_k)\) at \(rk\) by multilinearity even if \(\deg_T f_0<r\).
Its nonvanishing gives \(J=k\), and integrality gives \(m(W_0)\ge r\log k\).
This calculation needs no upper bound on later exponents.

In the two-copy determinant the difference at \(X'=(1+w)X\) starts with \(w\partial F\).
Consequently the determinant coefficient at \(w^r\) is \(W\), and total degree becomes \(X\)-degree under the substitution, giving \(N\le M\).
A common rotation preserves the joint Haar law.
Removing its power \(N\) and applying Jensen retains the lowest homogeneous part with multiplier \(e^{-sN}\).
Taking the lowest \(X\)-power fixes the \(X'\)-power as well.
Successive extreme coefficients in \(Y\) give the lower bound in (3), including the empty tuple case.

### Variation and the initial row

For almost all \(Y\), almost every pair of independent slices has full degree and nonzero resultant.
These facts follow from nonvanishing of the leading polynomial and \(S\) before specialization.
The calculation from C345 v331 only requires these facts and logarithmic integrability here.
For each of the \(r^2\) pairs, reflection into the disk and contraction by \(t\) cost at most \(-\tfrac12\log t\) beyond the normalized negative log distance.
Each root scale occurs \(r\) times, and both leading coefficients enter with exponent \(r\).
The regularized logarithm series converges absolutely for \(0<t<1\).
Conditional independence given \(Y\) gives squared moduli of the conditional moments, so one may retain the \(k\)-th term before taking \(t\uparrow1\).
Integration against \(T^k\) gives \(-w(\beta)^k/(2k)\) for one root with \(w(\beta)=\beta/b(\beta)^2\).
For \(1/2\le t<1\) the stated boundary inequality dominates the absolute logarithm by a constant plus the integrable boundary singularity.
This verifies the factor \(4k\) in (4) and the upper bound in (3).

For the first gap \(1\le k\le b\le r\), comparison in the logarithm of the reversed initial polynomial divided by its leading coefficient gives \(\sum\beta^k=-k a_{b-k}/a_b\).
Zero roots contribute zero.
A positive log modulus \(v\) costs at most \(2kv e^{kv}\) on reflection.
The total cost is at most \(2kUe^{kU}\), with \(\mathbb E U\le H(s)\) since \(m(a_b)\ge0\).
The log modulus of the coefficient ratio has mean at least \(-H(s)\).
The ratio inequality bounds the logarithm of \(2(|\widehat L|+U)\) below by this log modulus minus \(kU\), so taking means and applying concavity is legitimate without an exponential moment of \(U\).
Jensen in \(X\) bounds the mean absolute Fourier error from replacing \(L\) by \(V_s\) by \(H(s)-m(f_0)\).
It follows that \(\mathbb E_Y|\widehat V_s(k,Y)|\ge \tfrac12\exp(-(k+1)H(s))-2H(s)\).
If \(H(s_0)<1/(1000r)\), this first absolute moment exceeds \(1/4\).
Its square forces the left side of (4) above \(k/4\).
This contradicts (3) and (4) since \(s_0N\le1/(1000r)\) and \(|\Delta|\ge1\) bound the right side by \(3/1000\).
This proves (5).

### Content at a rational prime

The link to C933 v4 at `#inputs` in line 204 leads to the origin of its proof.
The precise locators for the order convention are its statement and the opening of `#weights`, with the conversion explicit in BGH21, §2, p. 4.
Use a single prime \(\mathfrak P\) above \(p\) in the splitting field and \(v=\operatorname{ord}_{\mathfrak P}/e(\mathfrak P/p)\).
It restricts to \(v_p\) on rationals, so summing over rational primes uses exactly \(\log p\) with no further local degree factor.
I recommend pointing the citation directly to the BGH21 normalization.

Dividing each evaluated polynomial by a coefficient of minimum valuation gives nonzero reduction in a Laurent polynomial domain.
Thus \(v_p(c_D)=\sum_i t_i\).
The adjugate row isolating the constant column expresses \(S\) up to sign as an integral combination of the two copies.
At \(\alpha_i\) both copies have all coefficients of valuation at least \(t_i\), which therefore bounds \(v_p(\Delta)\) from below.

For each \(p\), primitivity supplies one coefficient polynomial \(g\) with a unit entry in its coefficient vector padded to length \(r+1\).
On any \(r+1\) indices of depth at least \(y\), applying the integral Vandermonde adjugate to the value vector forces the determinant times this unit to have valuation at least \(y\).
If \(b_y\ge r+1\), a uniform subset of size \(r+1\) includes a given pair from \(B_y\) with probability \(\binom{r+1}{2}/\binom{b_y}{2}\).
The full unordered sum of pair valuations is \(v_p(\Delta_P)/2\) by monicity and separability.
Including \(b_y\le r\) and integrating the resulting bound up to \(a=v_p(\Delta)\) gives \(O(r(a+\sqrt{a v_p(\Delta_P)}))\), also for \(a=0\).
Weighted Cauchy–Schwarz gives (6).
In (3) at \(s/4\) the extra cost is at most \(sM/4\le r/4\).
Squaring the product of the Vandermonde row bounds \(\sqrt d\max(1,|\alpha_i|)^{d-1}\) gives \(\log\Delta_P\le d\log d+2(d-1)\mu\), proving (7).

### Annular means with a continuous parameter

For each fixed \(s\) and almost every \((Y,t)\) both constant terms are nonzero for every index \(i\).
For a given pair only finitely many intermediate radii are forbidden.
The pointwise common majorant follows by estimating each linear factor at \(|t|=1\) or \(|\alpha_i|\le e\), with \(\log 2+1<2\).
Jensen and monotonicity bound the integrated deficits from that majorant and the sums over interior zeros by the respective \(B_j\).
Cancellation in the quotient only decreases the sum over zeros and poles.
The integrated absolute log ratio is at most the sum of the two deficits.

For physical radius \(x\) write \(u=x/\rho\).
Then \(s/6\le-\log u\le3s/4\), \(1-u\ge s/12\) and \(2\pi|I_s|\ge s\) for \(I_s=[e^{-s},e^{-s/2}]\) and \(0<s\le1\).
The analytic logarithm after removing the disk factors has the same boundary real part.
Its differentiated Poisson kernel has angular \(L^1\) norm \(2u/(1-u^2)\le 12/s\).
For a scaled zero or pole of modulus \(q\ge1/4\), rotation gives the common squared distance term \(4uq\sin^2(\theta/2)\ge\theta^2/36\) for \(|\theta|\le\pi\).
The reciprocal product of distances on \(|\theta|\ge s\) costs at most \(36/(\pi s)\).
For \(|\theta|<s\) it is at most \(72/(s\sqrt{(u-q)^2+\theta^2})\).
The interval in \(u\) has length at most \(s\), so integration of the inverse square root on the disk of radius \(s\) and the remaining rectangle costs at most \((2\pi+2)s\).
Using \(dx=\rho\,du\) and the probability normalization bounds the near contribution by \(648/s\).
For \(q<1/4\) the two distances exceed \(1/12\) and \(3/4\).
Multiplication by \(u(1-q^2)\le2\log(1/q)\) proves the claimed \(1400\log(1/q)/s\) bound with multiplicity.

The resulting bound on the pair integral is independent of \(\rho\), so no common radius or measurable selection over the continuum is needed.
The absolute derivative difference, set to zero on its null exceptional set, is measurable.
Tonelli integrates that difference over \(t,Y\) and the annulus even when an individual angular slice meets a pole.
The first constant term has mean log modulus \(m(f_0)\), and averaging the second over \(i,Y\) gives \(d^{-1}m(\prod_i f_0(\alpha_i,Y))\).
Both are nonnegative.
The common term \(h_{e^{-s/4}}(Y)+2r\) in the two bounds averages to \(H_*+2r\), proving (8) and almost everywhere finiteness of \(K_1\).

### Contact, comparison and iteration

On the full measure set where the leading coefficient, \(D\) and \(W\) are nonzero and \(K_1\) is finite, Fourier extraction from \(Q_i(t)=A(t)(D_t-D_{\alpha_i})\) proves (9).
At each \(\beta\) the subtraction leaves the value \(\partial F(\beta,z,Y)\) unchanged.
For \(|\beta|>1\) and nearest \(\alpha_i\) to \(1/\beta\), choose \(j\) with \(\alpha_j=1/\alpha_i\).
Then \(T^r Q_j(1/T)\) vanishes at \(\alpha_i\) and at \(1/\beta\) has value \(\beta^{-r}\partial F(\beta,z,Y)\), even when \(Q_j\) has degree less than \(r\).
Reciprocity permits this inversion.
The earlier Fourier calculation uses reflection with conjugation.
The coefficient bound controls the value and the derivative on the disk of radius \(e\) by \(e^{Cr+h}K_1\).
The segment estimate gains \(e^{-M_\beta}\) for distance below one, and the value bound suffices at greater distances.
The resultant identity is a product of the original root values, so the index may change from root to root.
The factor \(|a_r|^r\prod_\beta b(\beta)^r=e^{rh}\) gives the second copy of \(rh\) in the logarithmic bound.

Uniform upper bounds on compact annuli and lower circular means from the first nonzero coefficients give absolute logarithmic integrability there.
The symmetric root sums are measurable by continuity of the multiset on the full-degree locus.
Jensen gives \(\mathbb E_s\log|W|\ge m(W_0)-Ms\).
After extracting \(r\log J\) from \(r\log(J+K_1)\), the difference \(r\log J-m(W_0)\) is at most \(rL_*\), and \(Ms\le r\).
Concavity applied to the remaining logarithm using (8) yields (10).

Multiplying the factorizations of \(A(\alpha_i)\) and using \(P(\beta)=\beta^d P(1/\beta)\) for exterior roots gives \(dh-\log|D|=\sum_\beta e_\beta\).
C904 v290, (4) applies pointwise for \(|w_\beta|\le1\) off \(P=0\).
At zero the error vanishes since \(P(0)=1\).
For its energy calculation the root and test circles have radii summing to at most \(|w_\beta-\alpha_i|/(2d)\).
Their interaction is the exact negative log distance by Jensen.
The diagonal contributes \(d\log(4d)+e_\beta\), the ordered distinct pairs at most \(-\log\Delta_P\), and the cross correction from the unit circle at most \(\mu+3/4\).
The zero-mass combinations of circle potentials have finite Dirichlet energy, since each is locally Lipschitz and the combined gradient decays quadratically at infinity.
This justifies energy Cauchy–Schwarz even with intersecting root circles.
Absorbing \(\sqrt{|e_\beta|Z}\le (|e_\beta|+Z)/2\) for \(Z=\log(4d)+1/(2d)+M_\beta\) gives the stated pointwise simplification.
Concavity over all \(r\) roots with multiplicity and the annulus gives (11).

The radial means bound \(\mathbb E_s h\) below by \(H(s)\) and \(\mathbb E_s\log|D|\) above by \(m(D_0)+\log c_D\).
This gives (12) with the content correction divided by \(d\).
For \(d\ge C_1r^2\) the linear coefficient of \(H_*\) is at most \(1/4\) for sufficiently large absolute \(C_1\).
The square root terms cost at most \(H_*/4+O(r^3\ell/d)\), and \(B_s\ge r\) absorbs the remainder into \(O(E_s^2)\).
The remaining constant terms are \(O(E_s+E_s^2)\) since \(B_s\ge r\) and \(\ell>1\).
The errors in (13) are summable with weights \(2^{-j}\) because \(B_s\) grows by \(\log4\) per step.
The tail is at most \(2^{-j}H(0)\) after \(j\) steps and tends to zero for each fixed input.
The geometric sum gives \(H(s_0)\le 2m(D_0)/d+O(E_{s_0}+E_{s_0}^2)\).
Thus the final constants require no uniform bound on \(H(0)\), output widths or the number of variables.
Equation (5) gives (1) when \(E_{s_0}\le1\) in this range of \(d\).
In the other cases \(B_{s_0}\ll r+\ell+L_*\) and \(\ell>1\) make the stated error dominate the main term after an absolute enlargement, and \(m(D_0)\ge0\).

### Consequences and source scope

The error in (1) is \(o(1/r)\) under the stated fourth-power condition.
Shrinking strict records have \(d\to\infty\), are eventually reciprocal by Smyth's strict threshold and have positive measure, so their roots are nonzero and nontorsion.
Voutier's Corollary 2 gives \(\mu=d h(\alpha_i)>2/\log^3(3d)\).
Hence \(r=O(1/\mu)\) gives \(r=O(\ell^3)\), sufficient when \(L_*=0\).
The general bound allows \(\mu=0\) without invoking Voutier.
For \(1+T^r+X^k+X^nY\) the formal resultant with the constant row \(1\) is one.
For \(1+TX^k\) the formal resultant of the two rows is \(-1\) and the product is \(P(-X^k)\) by reciprocity, primitive with measure \(\mu\) by Haar invariance.
This checks the restriction on the initial row.

I found the cited source evidence sufficient at the indicated statement and method scopes, subject to the locator correction above.
I used the recorded source inspections without independently auditing the original publications.
The proof gives a lower bound with the displayed dependence on \(L_*\).
It leaves the general single-power initial row and uncontrolled \(L_*\) cases open and supplies no verdict on the Lehmer problem.

### Confirmed inputs

At 2026-12-31T10:07 UTC I rechecked the two clarifications in C1016 v2 at SHA-256 `706560E6D61F8CFC99C4AEA2ECB989DD5A4753326A8F7A76FCAB84C05F2F2027`.
Reversing exactly one occurrence of each replacement in memory reproduced the reviewed SHA-256 `3D7B8A7461151641EEADE91011613D030A9F8D0617BBC2B97B1F2E8FE9A84479`.
The record application now explicitly requires proportionality over \(\mathbb Q(Y)\) for every \(j<k\), together with (2) and the condition on \(f_0\).
These are the hypotheses used above to obtain \(M=rk\) and \(L_*=0\).
The revised finite place references identify the integer order and ramification multiplier in C933 v4, the conversion \(v=\operatorname{ord}_{\mathfrak P}/e(\mathfrak P/p)\) in BGH21 and Gauss multiplicativity in C904 v290.
I verified that all five links in the two revised sentences resolve uniquely and have matching bindings below.
This resolves the locator issue at line 204.
The affirmative finding and its mathematical scope remain unchanged, and I found no remaining issue with either clarification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1016 v2 origin](../../claims/Yin_C_G1016_v2.md#origin) | I checked the proposed use of a smaller parameter circle and two distinct resultants. |
| [Finding](#finding) | [C1016 v2 statement](../../claims/Yin_C_G1016_v2.md#statement) | I checked all hypotheses, (1), the asymptotic range, (2) and the record consequence. |
| [Finding](#finding) | [C1016 v2 resultants](../../claims/Yin_C_G1016_v2.md#two) | I checked formal degrees, the two subtractions, the first homogeneous part and (3). |
| [Finding](#finding) | [C1016 v2 variation](../../claims/Yin_C_G1016_v2.md#variation) | I checked conditional independent pairs, Fourier normalization, the initial gap and (4)–(5). |
| [Finding](#finding) | [C1016 v2 content](../../claims/Yin_C_G1016_v2.md#content) | I checked both adjugates, the depth integral and (6)–(7) with rational prime weights. |
| [Finding](#finding) | [C1016 v2 annulus](../../claims/Yin_C_G1016_v2.md#annulus) | I checked (8) with continuous angular parameters, quotient singularities and uniform radial probability. |
| [Finding](#finding) | [C1016 v2 contact](../../claims/Yin_C_G1016_v2.md#contact) | I checked (9)–(10), reciprocal reversal, root-dependent subtraction and the contribution of the initial coefficient of the derivative resultant. |
| [Finding](#finding) | [C1016 v2 comparison](../../claims/Yin_C_G1016_v2.md#comparison) | I checked the exact norm identity, (11)–(13), the iteration and the remaining ranges of the parameters. |
| [Finding](#finding) | [C1016 v2 examples](../../claims/Yin_C_G1016_v2.md#limits) | I checked both families, the width assertion and the scope left open. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability and the fixed field over the rationals for the integer products. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum, unbounded degree and eventual monic irreducible reciprocal unit hypotheses. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the record specialization. |
| [Finding](#finding) | [Vou96 height bound](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for a nonzero nontorsion root of the full minimal degree. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor between absolute height and total logarithmic measure with the leading coefficient. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked normalized Haar integration and integrability of the logarithm for nonzero Laurent polynomials. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum after removal of powers at the origin. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) on pages 3–4, including boundary zeros, multiplicity and radial scaling. |
| [Finding](#finding) | [Tao11 product integration](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 for the nonnegative functions and the parts of integrable logarithms on finite products. |
| [Finding](#finding) | [C954 v1 determinant](../../claims/Yin_C_G0954_v1.md#comparison) | I checked the quotient determinant and triangular multiplication with multiplicities for the formal shifts. |
| [Finding](#finding) | [C345 v331 pairs](../../claims/Yin_C_G0345_v331.md#energy) | I checked the contraction inequality, the two leading factors and independence conditional on the shared variables. |
| [Finding](#finding) | [C345 v331 Fourier formula](../../claims/Yin_C_G0345_v331.md#logarithms) | I checked the centered kernel and passage to the unit circle at nonzero frequency. |
| [Finding](#finding) | [C933 v4 cited location](../../claims/Yin_C_G0933_v4.md#inputs) | I checked the locator and found only the origin and scope of that proof here. |
| [Finding](#finding) | [C933 v4 integer orders](../../claims/Yin_C_G0933_v4.md#statement) | I located the prime ideal order convention used before normalization. |
| [Finding](#finding) | [C933 v4 extension](../../claims/Yin_C_G0933_v4.md#weights) | I checked the ramification multiplier on orders in the opening paragraph. |
| [Finding](#finding) | [BGH21 orders](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from integer order to the valuation assigning one to the rational prime. |
| [Finding](#finding) | [The26b degree formula](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the applicability of Tag 09E8 to primes of a finite separable number field over a rational prime. |
| [Finding](#finding) | [C904 v290 hypotheses](../../claims/Yin_C_G0904_v290.md#statement) | I checked the hypotheses on the source polynomial with measure at most one. |
| [Finding](#finding) | [C904 v290 finite norms](../../claims/Yin_C_G0904_v290.md#finite) | I checked Gauss multiplicativity at a single extending valuation. |
| [Finding](#finding) | [C904 v290 pointwise bound](../../claims/Yin_C_G0904_v290.md#energy) | I checked the discriminant estimate and (4) on the closed disk away from the roots. |
| [Finding](#finding) | [C345 v172 signed energy](../../claims/Yin_C_G0345_v172.md#disk) | I checked the zero-mass Cauchy–Schwarz argument for combinations of circle measures. |
| [Finding](#finding) | [C345 v919 discriminant](../../claims/Yin_C_G0345_v919.md#scale) | I checked the squared row bound and its attribution to Mah64, Theorem 1. |
| [Finding](#finding) | [C904 v290 annulus](../../claims/Yin_C_G0904_v290.md#annulus) | I checked the two boundary inputs and the absolute constants for one ratio after rescaling. |
| [Finding](#finding) | [C345 v901 annulus](../../claims/Yin_C_G0345_v901.md#annulus) | I checked the differentiated Poisson formula and the joint radial and angular singularity integral. |
| [Finding](#finding) | [C904 v290 iteration](../../claims/Yin_C_G0904_v290.md#iteration) | I checked the geometric iteration for fixed data and the change to the errors of (13). |
| [Finding](#finding) | [R2229](Yin_R_G2229_v1.md#finding) | I compared the checks of C904 v290 on circle energies, Gauss norms, annular constants and the fixed-input tail. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | I compared the two-dimensional integral and the source check of CGHR23, §4, pages 154–155. |
| [Finding](#finding) | [R562 v331](Yin_R_G0562_v331.md#averaged-band-resultant-review) | I compared the leading coefficient counts and Fourier boundary passage for the independent pair. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I compared the ramification factor in the extension of integer orders. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | I compared the determinant argument for repeated roots. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the reciprocal record threshold and the degree hypotheses. |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | I compared the sign and positivity of the zero-mass energy form. |
| [Finding](#finding) | [R1610](Yin_R_G1610_v1.md#finding) | I checked the recorded source evidence for Mah64 and the existence of an extending valuation in Mil20b, Proposition 8.1. |
