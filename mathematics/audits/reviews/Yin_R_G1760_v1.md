---
author: Yin
---

# Independent review of the minimum digit height at a prescribed delay in G0917 v164

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T13:01 UTC I found **no mathematical gap** in [Yin_C_G0917_v164](../../claims/Yin_C_G0917_v164.md#statement), SHA-256 `574C1049F3B110AF3ADFE83F3A429DE4D12667A032D3D36416B8C67F35A2D50D`.
I support adoption of the complete argument for the fixed-base statement, with the uncanceled-zero hypothesis, the delay ranges in (3) and (9), and the conditional Salem application exactly as delimited below.
This finding makes no assessment decision.

I reviewed the fixed text as a separate Codex agent for Yin, outside proof development and without proposer discussion.
I worked through the statement, proof, cited mathematical inputs and original passages before comparing my findings with [R1758](Yin_R_G1758_v1.md#finding), [R1759](Yin_R_G1759_v1.md#finding) and the [VG24 source inspection](../literature/VG24/Yin_U001.md#vg24-u001).
The SHA-256 of lines 1–229 of v162 including the final newline matches R1758, and the SHA-256 of lines 1–104 of v163 including the final newline matches R1759.
Their coverage agrees with the dependency checks below.
Neither review covers the passage to the height estimates in v164.

### Greedy digits, sections and the delay

The floor recursion keeps \(0\le T_i<1\) for \(i>0\), with binary digits and \(t_1=1\).
Iteration from any \(T_i\) gives (4) because the remainder after \(h\) steps is at most \(x^h\).
Reciprocity gives \(P(x)=0\), and irreducibility makes \(P\) the minimal polynomial of \(x\) too.
Termination would force \(P\mid D\) in \(\mathbb Q[z]\), impossible since \(D(\beta)\le1-\beta<0\) in that case.
The same argument with \(1-z-z^n\) excludes \(x=\theta_n\).
Each defining function \(t+t^j\) increases strictly from zero to two on \([0,1]\), so \(\theta_{n-1}<x<\theta_n\) gives \(x^{n}<1-x<x^{n-1}\).
Until the next one the digit test is \(x^j\le1-x\), first true at \(n\).
For a later pair at \(i,i+l\), \(i\ge2\), the strict bound \(x+x^{l+1}\le T_{i-1}<1\) forces \(l\ge n-1\).
Thus \(-D\) and every \(-D_s\) have exactly the required initial exponents and gaps.
The next one always exists, \(k_s\ge s+1\), and the last retained exponent \(d_s\ge n\) tends to infinity despite possible repetitions.

The signs at zero and one and \(-D_s'\ge1\) give the unique positive root.
The missing tail at \(x\) lies between \(x^{k_s}\) and \(x^{k_s}/(1-x)\), giving (5), \(x<x_s\to x\) and \(1<\gamma_s<\beta\).
Eventually \(x_s\le(1+x)/2\), whence \(-D_s'\le4/(1-x)^2\) on \([x,x_s]\).
It follows that
\[
 \frac{(1-x)^2}{4}x^{k_s}\le x_s-x\le\frac{x^{k_s}}{1-x}.
\]
Since \(P'(x)\ne0\) in characteristic zero, \(|P(x_s)|/(x_s-x)\to|P'(x)|\), proving (6) and eventual \(0<y_s<1\).

A proper shift starts the same recursion at a strictly smaller value.
Equal digits multiply the positive remainder difference by \(\beta\), so bounded remainders force a first mismatch, with the shift smaller.
Truncation preserves this comparison up to the end of the shorter word, after which the unshifted last one settles any tie.
For the padded word evaluated at \(x_s\), a last positive index attaining the maximum \(V_i\ge1\) would satisfy \(V_{i+l}<V_i\) at the mismatch \(l\).
As \(V_l\ge0\), the displayed identity in the [section argument](../../claims/Yin_C_G0917_v164.md#digits) gives \(V_i-1<x_s^l(V_i-1)\le V_i-1\).
Thus \(V_0=1\) and \(0\le V_i<1\) thereafter, so \(\gamma_s V_i=b_{i+1}+V_{i+1}\) gives the claimed finite greedy word.

For \(y_s\), the exact crossing is \(\gamma_s^{v_s-1}y_s<1\le\gamma_s^{v_s}y_s<\gamma_s<2\).
Equality at one gives a digit one and is included by the ceiling in (7).
With \(\log\gamma_s\) eventually bounded below by \((\log\beta)/2\),
\[
 \frac{-\log y_s}{\log\gamma_s}-k_s
 =\frac{O_\beta(1)+k_s\log(x_s/x)}{\log\gamma_s}
 =O_\beta(1),
\]
since \(0<\log(x_s/x)\le(x_s-x)/x\) and \(k_s x^{k_s}\to0\).
Rounding adds less than one.
No monotonicity of the first index, bound on \(k_s-s\), or nonperiodicity of the expansion of unity is required.

### Analytic and finite-factor inputs

I checked [v162](../../claims/Yin_C_G0917_v162.md#statement) for the sign choice \(f=-D\).
The radial ratio increases from zero past one for \(0<\theta<\pi/3\), since \(\Re(z/(1-z))>-1/2\) inside the unit disk.
For \(|z|\ge1\) in this sector, \(|1-z|<|z|\) excludes a root.
The phase \(n\theta+A\) crosses \(2\pi\) between \(3\pi/(2n)\) and \(2\pi/n\).
The logarithmic map there has difference quotients with positive real part by segment integration on the left half-plane.
This proves uniqueness for that phase, the only possible positive multiple through \(2\pi/n\).

I checked the constants with rational inequalities, including the degree-eight exponential bounds of v162.
For \(n\ge34\) the lower bound for \((n-1)\log(1+1.9/n)\) increases from a value above \(1.7925\).
Assuming \(b\ge0.170\) yields \(U<1+1.9/n\), \(\tan A>1.879>\tan 1\) and \(b^2<0.02863<0.170^2\).
For \(32,33\) direct multiplication of the rational complex centers gives the two scaled squared-modulus floor pairs \((3,350),(5,352)\).
The radius \(10^{-5}\) disks satisfy the slope and modulus bounds, and \(3\cdot10^{-6}+528\cdot10^{-10}<5\cdot10^{-5}\) gives strict linear dominance there.
The resulting bounds \(b<0.175,0.170\) respectively and the cosine estimate give \(\Re a>0\), strengthened to \(\Re a>1\) at 32.

With \(0.5347<c<0.535\), the first closed disk stays above the real axis by \(\sin\theta>3/n\).
Its upper bounds on \(|z|^{n-1}\) are below \(0.29260\) at 32 and at most \(0.290224\) thereafter.
In v162 (7) the rotated binomial terms have frequencies \(j-1\), giving \(D_n\le0.28249132\) and \(E>1.69941\).
In (8) the exponent of decay is at least \((2-1/n)c/(1+c/n)^2>1.0183\), with \(B_{32}<0.70311\) and \(B_n<0.69807\) thereafter.
At \(\Delta=0\) the affine lower bound exceeds \(0.699+0.5347/32\) at 32 and \(0.699\) thereafter.
At \(\Delta=2\) it exceeds \(0.133>0.704e^{-2}\).
Convexity puts the exponential below its chord.
The trinomial's normalized linear term also dominates since \(e^c-1-c<c\).
The two strict disk comparisons give one zero counted with multiplicity for the trinomial and for each allowed perturbation.
Uniform convergence on the closed disk and boundary exclusion force convergence of the section zeros.

Crucially, the [simplicity estimate](../../claims/Yin_C_G0917_v162.md#simple) extends beyond that disk.
For \(\ell=n-1\) and \(q=|z|^\ell\le0.2928\) at a zero, \(t|z|^t\) decreases for \(t\ge\ell\).
Thus the gap bounds give \(|1+H|\ge(1-2q)/(1-q)\) and
\[
 \left|\frac{zH'}{1+H}\right|\le\frac{\ell q}{(1-q)(1-2q)}<\ell.
\]
Indeed \(1-4q+2q^2\) decreases to \(0.00026368>0\) on this interval.
Consequently \(\Re(zf'/(1-z))>n-1/2-\ell=1/2\).
This covers even the common zeros with \(P\) needed for (10).

For [v163](../../claims/Yin_C_G0917_v163.md#statement) use \(S=-D_s=CH\) with \(C\) the minimal polynomial of \(x_s\).
The monic integer factors have unit constant terms.
Reciprocity of \(C\) up to sign would give a second positive root, and a unit-circle root would force that reciprocity by conjugation and irreducibility.
For \(W=CH^*\), the constant and middle coefficients of \(WW^*=SS^*\) give opposite unit endpoints and interior square sum \(\#I-1\).
This equals the interior sum because \(W(1)=S(1)=\#I-1\).
Integrality forces binary interior coefficients, and \(W(x_s)=0\) forces the negative endpoint at zero.
Lag one forces \(1\in J\) and excludes adjacent positive exponents.
Each subsequent lag \(l\le n-2\) excludes membership of \(l\) by the already forbidden distance \(l-1\) from one, then excludes distance \(l\) by the zero autocorrelation.
Thus for \(q=|z|^{n-1}\le183/625\),
\[
 |W^*(z)-1|\le q/(1-q)+|z|^{d_s}
 \le183/442+183/625=195261/276250<1.
\]
The term of degree \(d_s\) is separate, and \(d_s\ge n\) suffices even for a trinomial.
Hence \(H(z)\ne0\) there, and every section zero there lies in the separable factor \(C\).
Evaluation of \(\mathbb Q[X]/(C)\) at that zero composed with inverse evaluation at \(x_s\) gives the required embedding.
No irreducibility of the entire nonreciprocal part or compatibility between fields is needed.

### The minimum and the two delay ranges

Since \(D(0)=1\), only finitely many zeros lie in \(|z|\le|\omega|\), so (1) attains its minimum.
For \(|z|\le x\), equality in the triangle bound forces \(|z|=x\) and every nonzero summand to point along the positive real axis, in particular \(t_1z=z\).
As \(P(x)=0\), this gives \(x<R\le|\omega|<1\).

At a minimizing \(\xi\), take the small disk of v164 inside \(|z|<\rho<1\) and let \(m>0\) bound \(|D(z)/(z-\xi)|\) from below there.
The tail bound is eventually less than \(m\) times the disk radius, so Rouché gives exactly one section zero and
\[
 |\xi_s-\xi|\le \rho^{k_s}/((1-\rho)m).
\]
Since \(R^{n-1}<0.2928\) strictly, the finite-factor test applies eventually.
This proof does not require the first disk to contain a minimizing zero.

For every eventually periodic word, including a finite word, the preperiod and period give a rational expression over \(\mathbb Q\) with denominator \(1-z^p\), nonzero at both arguments.
Applying the embedding to its value and only then reexpanding gives \(-P(\xi_s)\) with the same integer digits.
Summing absolute values proves (9) independently of both lengths.
Put \(K=(1-R)|P(\xi)|>0\).
Eventually the prefactor in (9) is at least \(K/2\), giving the lower bound \((K/2)\rho^{-u}\) for **every** \(u\ge1\).
This suffices for arbitrary diverging delays.
For \(u\le k_s+B\),
\[
 u\left|\log\frac{|\xi_s|}{R}\right|
 \le \frac{2(k_s+B)\rho^{k_s}}{R(1-\rho)m}\longrightarrow0,
\]
using \(|\xi_s|\ge R/2\) eventually.
Thus \(c_1=K/4\) works after increasing \(s_0\).
No replacement of \(|\xi_s|^{-u}\) by a uniformly comparable \(R^{-u}\) for unrestricted \(u\) follows from this argument.

For (10), simplicity makes every common zero through radius \(R\) removable.
All remaining poles there lie on the circle, are simple and are finite in number.
Isolation on a slightly larger compact disk permits a radius \(r>R\) with no further poles through \(r\).
After subtraction, Cauchy's estimate bounds the coefficients by a constant times \(r^{-j}\), and each subtracted principal part contributes \(-a\zeta^{-j-1}\).
This proves (10) even with several poles of modulus \(R\).
At least one genuine pole remains in \(P/D\), so its Taylor radius is exactly \(R\), giving the asserted limsup, without a lower estimate for each coefficient.

The formal inverse of \(D_s\) has integer coefficients.
Truncating \(P/D_s\) through \(u-1\) gives \(D_sA_{s,u}\equiv P\bmod z^u\).
Thus (11) represents the correct signed value for every delay, and the nonempty set of integer heights has a minimum.
In the formal difference of quotients the sign is negative since \(D_s-D\) is the missing positive tail.
At degree \(j<k_s+B\) the correction vanishes if \(j<k_s\), in particular throughout the range when \(B=0\).
Otherwise the indices in \(P/D\) and \(1/D_s\) sum to at most \(B-1\), with at most \(B(B+1)/2\) choices.
The coefficient of \(1/D_s\) at zero is one and at index \(i>0\) counts allowed compositions, at most \(2^{i-1}\).
This gives a uniform bound \(C_{\beta,B}R^{-j}\) for each retained coefficient.
Their absolute sum is at most \(C_{\beta,B}R(R^{-u}-1)/(1-R)\).
Convolution costs no factor \(d_s\) since the coefficients of \(D_s\) are bounded by one.
One may take \(c_2=C_{\beta,B}R/(1-R)+\operatorname{ht}(P)+1\), including the optional addition of \(z^uD_s\) to make the digit nonzero.
This matches the order, without asserting a finite minimizer.
At \(u=1\), \(A_{s,1}=1\) already suffices.
Choosing a fixed \(B\) large enough for \(v_s-k_s\) gives (3) at \(v_s\).
Negating every digit preserves height and periodicity, so a finite or eventually periodic binary greedy expansion of \(y_s\) would contradict (9) as \(v_s\to\infty\).

### Conditional scope and the source inequalities

Under the [Smy08 convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) (arXiv:math/0701397v2, printed p. 335), the reciprocal pair and the unit-circle pairs give a monic reciprocal \(P\) with \(P(0)=1\).
Its only interior root is the simple \(x\), hence \(P<0\) on \((x,1)\).
The first disk supplies a nonreal uncanceled zero.
There is no other positive zero of \(D\) in the unit disk by strict decrease, and at \(-r\) in the stated radial range the tail has modulus at most \(r^n/(1-r^{n-1})\le183/442<1+r\).
Thus \(R\) is the nearest nonreal zero modulus in this case.
The argument for (9) also applies separately to the first-disk zero in VG24 when uncanceled, even if its modulus exceeds \(R\).

Write \(d=\deg P\).
For \(-P(x_s)\) to \(-P(\gamma_s)\) the shift is \(j\mapsto j-d\), and the reverse shift is \(j\mapsto j+d\).
This is exact for Laurent expansions.
Within the positive-index convention of (2) the forward shift keeps a positive start when the first nonzero index exceeds \(d\), as it eventually does at a diverging delay.
At short delays it can introduce nonpositive indices.
For target delay \(u\ge1\) at \(-P(\gamma_s)\) the corresponding delay at \(-P(x_s)\) is \(u+d\), with identical height.

On [VG24, arXiv:2401.05843v1, pp. 21–25](../../literature/pdf/VG24--arxiv-v1.pdf#page=21), (4.27) follows for the greedy index from (7), \(\beta>\gamma_s\) and the binary tail bound.
Those weaker inequalities alone also hold at \(v_s+1\), since \(1<\gamma_s^{v_s+1}y_s<\gamma_s^2<1/(1-x_s)\) by \(\gamma_s<(1+\sqrt5)/2\).
For (4.26) and (4.29) the signed image of the left side under \(x_s\mapsto r_s\) is \(-P(r_s)\), despite the positive sign in the case calculations on pp. 22–23.
The sign disappears in the absolute value bounds.
For a replacement of height at most \(M>0\), the two sides required in (4.31) for the same word would give
\[
 1+\frac{\log(\kappa/y_s)}{\log\gamma_s}
 \le u_s\le
 \frac{\log(M/((1-x_s)y_s))}{\log\gamma_s}.
\]
The right inequality follows from absolute summation.
The left requires a common \(\kappa>0\), and both endpoints are \(k_s+O_{\beta,M,\kappa}(1)\) for fixed constants.
If the index is chosen minimally for the lower threshold, then \(\kappa\le\gamma_s^{u_s-1}y_s<\gamma_s\kappa\).
Such minimality is unnecessary for the obstruction.
Using \(|P(\gamma_s)|\) instead shifts these endpoints by \(-d\).
The greedy lower threshold does not pass to arbitrary signed digits.
With a common alphabet and diverging delay, the conjugated geometric bounds of (4.32)–(4.33) would force \(P(\omega)=0\) for the selected limit zero.
If \(P(\omega)\ne0\), (9) precludes those joint requirements.
Neither the particular constant of Lemma 4.12 nor a field embedding acting continuously on arbitrary infinite sums enters the proof.

### Source completeness and limits

I checked VG24 pp. 5–7, (2.1)–(2.4), Definitions 2.2, 2.3, 2.9 and Proposition 2.8.
The direct digit proof uses the forward gap convention and the nontermination argument.
It needs no converse from gaps to admissibility.
The disk comparison on pp. 12, 15–18 supplies provenance.
The maximizer of \((Y-1)/(Y(2Y-1))\) is \(1+1/\sqrt2\), since the derivative has numerator \(1-2(Y-1)^2\).
The value is \(3-2\sqrt2\), so the printed decimal in Lemma 4.7 is dispensable.
For the embedding after Theorem 4.10 on pp. 19–20, v163 proves the necessary factor membership directly.
I checked the reversal and coefficient comparisons in [DVG18, arXiv:1902.09814v1, Lemma 4 and Proposition 6, printed pp. 19–20](https://arxiv.org/pdf/1902.09814#page=20) as method attribution only.

I checked the [Sha23 disk statement](../literature/Sha23/Yin_U001.md#rouche-disk) against [Corollary 7.44, pp. 83–84](../../literature/pdf/Sha23.pdf#page=83) and Theorem 7.43, p. 81, in the May 14, 2023 notes.
Strict boundary domination keeps the interpolation nonzero on each circle, so the argument principle counts zeros with multiplicity throughout.
Every closed disk used lies inside the domain of holomorphy.
For the standard analytic steps I supply the precise locators here.
[Shapiro, Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) gives the coefficient estimate after division by \(j!\).
Theorems 7.12 and 7.16, pp. 65–66 and 69, apply to the Taylor expansions and isolated zeros.
[Ryz13, p. 39, (2.40) and Theorem 2.38](https://math.stanford.edu/~ryzhik/STANFORD/STANF215-13/stanf215-notes.pdf#page=39) give the Cauchy–Hadamard formula at the finite positive radius in the Salem paragraph.
I accept these standard inputs at statement and applicability level, checking also the Rouché interpolation argument, without reauditing the argument principle or the underlying textbook proofs.

The comparisons in [v164](../../claims/Yin_C_G0917_v164.md#scope) agree with the inspected editions.

- [KV19, arXiv:1709.04143v1, Theorem 1.1, p. 1](https://arxiv.org/pdf/1709.04143#page=1) gives a finite integer alphabet for each eligible algebraic base.
  The exclusion of unit-circle conjugates transfers from \(x_s\) to its inverse, but the theorem supplies no uniform delay or alphabet across \(s\).
- VG24 p. 24 cites [42], identified on p. 27 as FPS11.
  [FPS11, arXiv:1102.5683v2, §4, Theorem 4.3, p. 12](https://arxiv.org/pdf/1102.5683#page=12) treats parallel addition on finite expansions under the weak representation of zero hypothesis.
  [DVG21, arXiv:2012.15135v3](https://arxiv.org/pdf/2012.15135#page=10) uses [1], BMPV17, after (3.1.3) on p. 10, as confirmed on p. 18.
  Its Theorem 1.4 on pp. 3–4 allows the leading constant to depend on the base and alphabet.
  The passage on pp. 12–13 to a common constant and conjugation supplies no premise here.
- [BMPV17, printed pp. 3–5](https://pure-oai.bham.ac.uk/ws/files/77660048/Baker_et_al_On_periodic_representations_in_non_Pisot_bases_Monatshefte_fur_Mathematik_2017.pdf#page=4), Definition 2, Theorem 4 and Remarks 5–7, use leading index \(L=-u\) for a nonzero digit at \(u\).
  The covering construction controls \(|y|\ge c|\gamma|^L\) for its representations without ensuring eventual periodicity.
  [Theorem 18, printed p. 12, PDF p. 13](https://pure-oai.bham.ac.uk/ws/files/77660048/Baker_et_al_On_periodic_representations_in_non_Pisot_bases_Monatshefte_fur_Mathematik_2017.pdf#page=13) requires a fixed finite alphabet in the field and a common weak greedy constant for eventually periodic representations of **every** field element.
  Pisot or Salem type is necessary for a positive real base under that hypothesis.
  This does not decide the specified residuals.

Two qualifications concern the separate rolling VG24 unit as read at SHA-256 `97480FA954D5FC5ED28ECAA1AFAB8DD359AE1512E089032D0DD7FF328BB0D4D9`.
At [height](../literature/VG24/Yin_U001.md#height) the bound printed on p. 24 of VG24 is \(2((2^d-1)H+2^d)\), with powers of two in place of the unit's \(2d\).
Specialization in (4.30) gives no polynomial identity, and even two upper bounds on one height cannot imply the proposed upper bound on the alphabet size.
At [start](../literature/VG24/Yin_U001.md#start) the description of Pisot or Salem type as a sufficient hypothesis reverses the role it has in Theorem 18.
The fixed candidate gives the correct direction and uses neither assertion as an input.

I found no unresolved source premise for v164 at this scope.
The comparison checks concern the cited passages, without a full audit of those papers.
The result gives neither existence nor exclusion of a Salem number of the specified dynamical degree.
It supplies no uniformity in \(\beta\), no proof for subsequent versions and no completion finding for the [unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v164.md#statement) | All assumptions, definitions, (1)–(3), both delay ranges, the nonzero digit option, greedy conclusion and conditional specialization. |
| [Finding](#finding) | [Digits and sections](../../claims/Yin_C_G0917_v164.md#digits) | Endpoint exclusion, (4)–(6), gaps, repeated sections, two-sided error and the finite greedy word. |
| [Finding](#finding) | [Delay](../../claims/Yin_C_G0917_v164.md#delay) | Exact threshold and ceiling in (7), logarithmic error and bounded displacement from the next omitted one. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0917_v164.md#lower) | Minimization, simplicity, (8), factor test, rational conjugation, (9), unrestricted divergence and uniform lower bound in (3). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0917_v164.md#upper) | Removal and poles, (10)–(11), integer minimum, fixed extra delay including zero, finite height and greedy nonperiodicity. |
| [Finding](#finding) | [Salem case](../../claims/Yin_C_G0917_v164.md#salem) | Signature, signs, nonreal minimum, limsup and the exact domain of the fixed degree shift. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v164.md#scope) | Actual quantifiers, covering versus periodicity, source comparisons and excluded conclusions. |
| [Finding](#finding) | [Analytic statement](../../claims/Yin_C_G0917_v162.md#statement) | Applicability of the first disk and radial simplicity to the signed series and sections. |
| [Finding](#finding) | [First root](../../claims/Yin_C_G0917_v162.md#branch) | Radial and angular uniqueness of the center. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0917_v162.md#bounds) | Numerical isolation at 32 and 33 and the uniform center estimates. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_G0917_v162.md#circle) | Strict inequalities, radius, multiplicity counts and section convergence. |
| [Finding](#finding) | [Simplicity](../../claims/Yin_C_G0917_v162.md#simple) | Derivative estimate through the endpoint for all zeros used in (8) and (10). |
| [Finding](#finding) | [Finite criterion](../../claims/Yin_C_G0917_v163.md#statement) | Actual degree, gap hypotheses, strict criterion (1) and embedding of each relevant section field. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0917_v163.md#flip) | Integral factors, unit-circle exclusion, coefficient restrictions and orientation. |
| [Finding](#finding) | [Autocorrelations](../../claims/Yin_C_G0917_v163.md#lags) | Lag induction, complement exclusion and evaluation maps. |
| [Finding](#finding) | [Numerical specialization](../../claims/Yin_C_G0917_v163.md#limit) | The \(0.2928\) sufficient bound only. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison with multiplicities in both the first disk and the separate disk about a minimizing zero. |
| [Finding](#finding) | [Coefficient estimate](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 on the holomorphic remainder in (10). |
| [Finding](#finding) | [Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree-at-least-four convention and root signature only. |
| [Finding](#finding) | [VG24](../../literature/pdf/VG24--arxiv-v1.pdf#page=21) | Definitions and signs on pp. 5–7 and 19–20, (4.25)–(4.33) on pp. 21–25 and identification of [42] on p. 27. |
