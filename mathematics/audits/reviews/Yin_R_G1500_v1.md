---
author: Yin
---

# Independent whole-proof review of prime powers at every active exponent

<a id="finding"></a>
## Validity and scope of the simultaneous bounds

At 2026-12-12T18:59 UTC I found the full [G0147 v207 candidate](../../claims/Yin_C_G0147_v207.md#active) mathematically valid at its stated scope.
I recommend acceptance of (1)–(8), the uniform consequences and the sufficient criterion.
The upper estimate in that criterion remains unproved.
This finding makes no adoption or Task completion decision.

I reviewed the working file with SHA-256 `F793B96AF403ADB2D585F13297AAC4EC776E3C5AA7A1263EF0B374452EEF3D8F` as a separate reviewing agent for Sheng Yin.
I took no part in development or repair and received the fixed input and scope without proposer discussion, development notes, defenses or prior verdicts on v207.
I formed my findings from the candidate, the mathematical inputs and the relevant source statements before comparing earlier project reviews at their applicable scopes.
The [first-index argument](../../claims/Yin_C_G0147_v206.md#backwards) explains the provenance.
Its [review](Yin_R_G1486_v1.md#finding) gives no automatic coverage of the change to every index or of the degree allowance.

### Orbits, correction and compression

Each root of \(P\) is a unit.
For \(n=[\mathbb Q(\alpha^e):\mathbb Q]\), each embedding of the power field extends in exactly \(d/n\) ways.
Thus the full list has degree \(d\) with repetitions, measure \(e\mu\) and a single absolute height \(e\mu/d>0\).
Its symmetric coefficients are rational algebraic integers.
The heights differ across indices, so the powered lists are pairwise disjoint and avoid the height-zero corrections.
After cancelling the common cyclotomic part, the pair is coprime and monic, including when one side is one.
With \(R_\pm\) the two sums of absolute multiplicities by sign, its degrees are \(dR_\pm+\deg C_\pm\).
Hence \(1\le D\le(1+F)dR\) even if just one sign occurs.

Both values at zero have modulus one.
Jensen's formula at radius one gives the total logarithmic measures, with locally integrable logarithms at circle zeros.
Twice the maximum is the sum plus the absolute difference almost everywhere.
This proves (4), in particular \(2H\ge\mu W>0\).
A common cyclotomic product adds its zero mean logarithm to the height and cancels in the ratio.
Only the reduced degrees enter \(D\) and \(F\), so \(F=0\) also allows an arbitrary common cyclotomic multiplier.

In \(BU-AV=0\), disconnected components of the closed support intervals cannot exchange coefficients.
A nonempty component contains both sides by injectivity of multiplication by a nonzero polynomial.
The successive left endpoints are at most \(D\) apart, so a common translation gives degrees at most \((2K-1)D\) without increasing either length.
This uses integrality to bound the number of terms and works for real \(K\ge2\).
Coprimality gives divisibility over the rationals and monic division gives it over the integers.
One compressed pair therefore works for every sign and index, regardless of common factors in the presentation.

At a nonzero root of multiplicity at least the term count \(s\), the Euler derivatives of orders \(0,\ldots,s-1\) would all vanish.
The nonzero term values would therefore lie in the kernel of the matrix \((i_k^j)_{0\le j<s,\,1\le k\le s}\) of the distinct exponents \(i_k\).
Its determinant is a nonzero product of differences.
Every active index contributes at least \(|c_e|\) copies of each of its roots to the corresponding compressed member, so \(|c_e|<s\le K\) there.
There are at most \(Kn\) entries in the repeated index list up to \(n\), so its \(i\)-th entry is at least \(i/K\).
Thus \(W\ge R(R+1)/(2K)\), which gives both inequalities in (5).

### The width constant when powering can lower degree

For a compressed member vanishing at a nontorsion unit \(x\), let \(T\) be its width and \(\rho\) its squared length divided by its squared Euclidean coefficient norm.
After a monomial shift it is a rational annihilator with \(T\le2KD\) and \(\rho\le s\le K\).
Hence \(2KD h_{\rm W}(x)\ge c_{\rm w}/K^2\), which proves (6) with exactly the proposed \(c_0\).
This reasoning includes roots contributed only by a cofactor.

I checked the [scalar width argument](../../claims/Yin_C_G0345_v186.md#primitive-phase) underlying this use, including the loss of degree.
To check an explicit constant put \(N=\deg x,\ h=h_{\rm W}(x),\ L=Th\) and first suppose \(L\le1\).
Here \(T\ge N\) by rationality.
For \(1\le r\le T\), write \(b=\deg(x^r)\ge2\), since a rational unit would be torsion.
The relative norm \(y\) to the power field satisfies \(y^r=(x^r)^{N/b}\), so it is a nontorsion unit of degree \(a\le b\) and measure \(aNh/b\le L\).
The [raw square bound, Part A](../../claims/Yin_C_G0855_v2.md#statement) gives
\[
  1/10\le a\sum_\sigma\log^2|\sigma y|
       \le 4a\,m(y)^2\le4bL^2 .
\]
This is the unconditional unit bound with all embeddings.
I checked the [unconditional argument](../../claims/Yin_C_G0855_v2.md#argument) against [R1086](Yin_R_G1086_v1.md#raw-p2-whole).
Norm descent divides the squared raw quantity by the square of the remaining field index.
Smyth covers the nonreciprocal endpoint.
At a reciprocal endpoint preserving degree, the modulo-four congruence gives an integral square root of the product of the reversed second and fourth power polynomials.
Their zeros are simple and disjoint by degree preservation and height, so the germ is nonrational.
The shifted leading Hankel determinants are therefore nonzero integers infinitely often.
The squared Vandermonde on a fixed enclosing contour gives exponent \(k(k-1)\) at size \(k\) before taking the contour limit.
The common-disk Green comparison sums the single-slit logarithmic costs, and reciprocal pairing in (SC14) at \(t=1/n\) gives \(10E_2\ge1/(2n)\) for endpoint degree \(n\).
No conditional gain or total-measure gap is used.

For the distinct conjugates of \(x^r\) the [discriminant estimate (3)](../../claims/Yin_C_G0345_v108.md#phases) at its first harmonic bounds the squared reflected mean by
\[
 e^{2/b}\left(2rh+\frac{1+\log(1+b/2)}b\right).
\]
Indeed the smoothing costs \(1/b\) per ordered unequal pair and \((1-e^{-2/b})^{-1}\le1+b/2\) controls the diagonal.
Use \(\log(1+b/2)\le\sqrt b\), \(b^{-1/2}\le\sqrt{40}L\) and the phase replacement cost \(2rh\).
Restoring uniform repetitions gives a phase mean of modulus at most
\((\sqrt{\mathrm e(2+2\sqrt{40})}+2)\sqrt L<9\sqrt L\).
In the [radial estimate](../../claims/Yin_C_G0345_v186.md#radial), reversal handles exterior roots and the segment length is at most the absolute radial logarithm in either orientation.
For circle supremum \(S\), Cauchy's derivative estimate on disks of radius \(1/T\) bounds the derivative in the unit disk by \(\mathrm e TS\).
Hence at the phase of a conjugate \(x_i\) the modulus is at most \(S\min(1,\mathrm e T|\log|x_i||)\).
Squaring and averaging gives at most \(2\mathrm e L\rho\) after division by the constant Fourier coefficient, since \(S^2\) is at most the squared length.
The [autocorrelation comparison](../../claims/Yin_C_G0345_v186.md#comparison) bounds the same average below by \(1-9(\rho-1)\sqrt L\).
Thus \(1\le15\rho\sqrt L\), also immediate for \(L>1\).
For instance \(c_{\rm w}=1/256,\ c_0=1/512,\ C_0=2048\mathrm e\) suffice.
The general argument works for any valid fixed width constant.

### Backward evaluation and the simultaneous bounds

At each active \(e\), \(P_{[e]}\) divides \(Z=U\) for the positive sign and \(Z=V\) for the negative sign.
Applying (6) at \(\alpha^e\) gives \(T_e=4K^3De\mu/(c_0d)\ge4\).
For \(p^t\parallel e\) with \(p^t>T_e\), the first crossing satisfies \(p^{j-1}\le T_e<p^j\) and \(1\le j\le t\).
At \(x=\alpha^{e/p^j}\) we get \(D h_{\rm W}(x)<c_0/(4K^3)\).
This rules out a zero of either compressed member by (6), without assuming that a smaller power is absent from an arbitrary presentation.

Writing \(e=p^t b\) with \(p\nmid b\), the successive steps from \(bp^{t-j}\) to \(bp^t\) give precision exponents \(t-j+1,\ldots,t\).
Indeed the [coefficient map](../../claims/Yin_C_G0904_v244.md#digits) has coordinates \(u_i^p+pG_i(u)\) over the integers by symmetry and reduction in characteristic \(p\).
It fixes integral inputs modulo \(p\) and raises each positive precision by one by the binomial expansion, also at two.
Equivalently the companion matrix of \(P_{[b]}\) is integral and triangularization retains every eigenvalue multiplicity under powers.
In the matrix proof, every closed walk of length \(p^k\) that is not a \(p\)-fold repetition has full rotation orbit of size \(p^k\).
The trace congruence applied to integral exterior powers therefore gives all signed coefficients.
Telescoping retains at least the minimum precision \(t-j+1\), including \(j=1\) and \(j=t\).

Since \(P_{[e/p^j]}(x)=0\), integral divisibility gives \(0\ne Z(x)\in p^{t-j+1}\mathcal O_{\mathbb Q(x)}\).
For \(n_x=\deg x\) this gives
\[
 p^{(t-j+1)n_x}\le |\operatorname{Norm} Z(x)|
 \le K^{n_x}\exp(2KD n_x h_{\rm W}(x)).
\]
The right inequality multiplies the length bound at all embeddings, counting both members of a complex pair.
After taking the \(n_x\)-th root the extra logarithmic cost is below \(c_0/(2K^2)\le1\).
Multiplying \(p^{t-j+1}\le\mathrm e K\) by \(p^{j-1}\le T_e\) gives \(p^t\le C_0K^4De\mu/d\).
The same bound covers \(p^t\le T_e\), equality at the threshold and \(Q(1)=1\).

Substitute \(D\le(1+F)dR\) and then \(\mu R\le2H/\bar e\) to obtain the first line of (2).
Using instead \(\mu R\le2\sqrt{K\mu H}\) from (5) after the degree substitution gives exactly the second line, including the factor two and exponent \(9/2\).
Averaging \(e/\bar e\) with weights \(|c_e|/R\) gives one, proving (3) without any dependence on support size.

As a precision test, \(P=z^4-4z^2+1\) has no rational root and a monic quadratic factorization over the integers would require an integer square equal to \(2\) or \(6\).
Its squared roots are \(2\pm\sqrt3\), each twice.
Putting \(S_m=(2+\sqrt3)^m+(2-\sqrt3)^m\) gives \(P_{[2m]}=(z^2-S_m z+1)^2\).
For \(e=48,\ p=2,\ t=4,\ j=3\), \(S_3=52\) and \(S_{2m}=S_m^2-2\) give \(S_{24}\equiv2\bmod 8\).
The cubic coefficient difference between \(P_{[48]}\) and \(P_{[6]}\) is \(4\bmod 8\), attaining precision \(t-j+1=2\).
This tests the congruence independently of the threshold.
With \(c_6=1,\ c_{48}=-1,\ C_+=(z-1)^5,\ C_-=z+1\), we have \(D=9,\ R=2,\ F=5/8\) admissible.
Multiplying both members by \(P_{[6]}\) would make naive evaluation at \(\alpha^6\) vanish on both sides.
The strict height test prevents exactly this problem.

### Presentation length and the two logarithms

I checked the length part of [v203 (1)](../../claims/Yin_C_G0147_v203.md#estimate) for the specified normalized arclength.
The [common denominator](../../claims/Yin_C_G0147_v199.md#separation) uses the even boundary maximum of the logarithms.
Reflection inside the disk and the square-summable logarithm series at circle zeros give the Poisson majorant.
The two divided series have real coefficients of combined squared mass at most two by Parseval.
The first surviving coefficient of a nonzero integral combination before division has modulus at least one, giving separation \(e^{-H}\) after division.

For an explicit margin put \(h_*=1+H,\ q=e^{-H}/4,\ m_0=\lceil e^{50h_*}\rceil,\ J=m_0/q,\ \epsilon=2^{-18}J^{-8}\).
The [shift construction](../../claims/Yin_C_G0147_v203.md#shifts) uses at most \(D_0=\lceil2/\epsilon\rceil\) disjoint mass increments greater than \(\epsilon\).
Covering the doubled box coordinatewise costs at most \(2^{D_0}<(3/2)^{2D_0+2}\), even after projecting to the integers.
An offending translate misses the inner box and fits after adjoining its center and enlarging the coordinate bound by \(4D_0+5\).
This gives a nonempty shift set \(S\) with \(\log|S|\le2D_0^2\log(11D_0)\) and at most \(3|S|/2\) exceptional indices.

For squared weight sum \(0<v\le2\), the [digit moments](../../claims/Yin_C_G0147_v199.md#entropy) bound the rounded second moment by both \(4J^2v\) and \(48J^4v^2\).
Gaussian comparison at \(J^{-2}\) and \(\log(1+v^{-2})\) gives entropy at most both \(\log J+10\) and \(256J^4v^{3/2}\), using \(\sqrt v\log(1+v^{-2})\le3\).
Zero mass gives zero entropy.
The coordinate masses sum to at most \(2|S|\) and the union of rounded supports is finite by decay for each of finitely many inputs.
Thus [rounding](../../claims/Yin_C_G0147_v203.md#rounding) costs at most
\(\tfrac32(\log J+10)+512J^4\sqrt\epsilon<2\log(2m_0+1)\) per shift.
A collision leaves a coefficient error at most \(q<e^{-H}\), forcing \(AX'+BY'=0\) with both differences nonzero.
The presentation \((-Y',X')\) has each length at most \(2m_0|S|\).
Since \(\log J\le53h_*\) and \(\log(1/\epsilon)\le437h_*\),
\[
 \log(2m_0|S|)\le52h_*+18e^{874h_*}(\log33+437h_*)\le e^{900h_*}.
\]
Thus \(C_1=900\) suffices for (1) here.
This check needs neither the second moment of the log quotient nor a degree bound.

Bounds (2)–(6) hold for every admissible \(K\).
For the rates choose \(K\) from (1).
Let \(L_\mu=\log(1/\mu)\).
The one-index hypothesis in (7) and the second line of (2) give \(\mu^{-\eta}\le A_* H^bK^a\) with
\[
  (\eta,A_*,b,a)=(\delta-\gamma,2C_0 M,1/2,9/2).
\]
This includes \(\delta=1/2\), when \(e/Q(e)=1\) is allowed.
For (8), \(R=2,\ W=2p+1,\ \bar e=p+1/2\) and the reduced allowance is exactly \(2dF\).
Use the first line of (2) at the denominator index \(e=p\), where \(Q(p)=p\) and \(p/\bar e<1\).
Since \(p\ge u/\mu\), the same inequality holds with
\[
  (\eta,A_*,b,a)=(1-\gamma,2C_0 M/u,1,4).
\]
This works throughout \(0\le\gamma<1\) without any condition on the factorization of \(p+1\).

In both cases \(\eta>0\).
With \(C=\max(1,C_1)\), taking logarithms and using \(\log H\le H\) gives
\[
 \eta L_\mu\le(\log^+ A_*+b+a)e^{C(1+H)},\qquad
 H\ge\frac{\log L_\mu+\log\eta-\log(\log^+ A_*+b+a)}{C}-1.
\]
This is uniform in all remaining data for fixed parameters.
Neither argument gives the rate at \(\eta=0\).
If \(H=o(\log L_\mu)\) then \(\log K=L_\mu^{o(1)}=o(L_\mu)\) for the chosen presentation.
With \(1+F=\mu^{-o(1)}\), the factor \(2C_0(1+F)K^{9/2}\sqrt{\max(1,H)}\) is \(\exp(o(L_\mu))\), independent of the active index.
This proves the claimed uniform lower bound even for varying support.

### Centering, limitations and the sufficient criterion

The signed mean is \(\mu\sum e c_e\), of modulus at most \(\mu W\).
Thus \(|w|\le Y+\mu W\) and \(2H\le\mu W+Y+|w|\le2Y+2\mu W\).
For (7) the threshold for transferring the rate to \(Y\) may depend on the bound for \(\mu W\).
For (8) the bound \(2v+\mu\) is uniform, including the endpoints of the prime interval and arbitrary real centers.
At modulus one, [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) with \(A=2\) and \(\epsilon=1\) gives
\(\pi(vX)-\pi(uX)\sim(v-u)X/\log X\) for \(X=1/\mu\to\infty\).
This supplies primes for every sufficiently small \(\mu\).

The degree cost concerns this compression argument.
The [removal result](../../claims/Yin_C_G0147_v200.md#removal) controls the two absolute logarithms at bounded corrected height, with no stated rate of the required form.
For the reducible warning take \(G=z^2-3z+1\), input \(G G_{[2]}\) and \(c_1=1,\ c_2=-1\).
Cancelling \(G_{[2]}\) leaves \(G/G_{[4]}\), so the reduced sum of measures is \(5m(G)\) while the original \(\mu W\) is \(9m(G)\).
The loss concerns the reduced pair.
The unreduced mean identity itself still holds.

Failure of the [unrestricted gap](../../tasks/Yin_T_G0001_v1.md#contract) gives integer polynomials of positive total logarithmic measure tending to zero, as in the [contract cited in v207](../../tasks/Yin_T_G0002_v1.md#contract).
Below \(\log 2\), after removing powers of \(z\), content and the two endpoint coefficients of each primitive factor have modulus one by the root formula.
Some irreducible unit factor has positive measure at most the original one.
If a power lowers degree, take the relative norm to the power field.
Writing \(E=\mathbb Q(\alpha^n)\), \(l=[\mathbb Q(\alpha):E]>1\), \(\beta=\operatorname{Norm}_{\mathbb Q(\alpha)/E}\alpha\) and \(f=[E:\mathbb Q(\beta)]\), all \(l\) extensions of each embedding of \(E\) give the same modulus for \(\alpha\).
Thus the degree becomes \(d/(lf)\) and the total logarithmic measure becomes \(\mu/f>0\) at that step.
This terminates and preserves units.
Below \(\log\theta\), with \(\theta>1\) the real root of \(z^3-z-1\), Smyth's theorem forces reciprocity at the endpoint.
Consequently the required sequence of minimal polynomials exists under gap failure, with degree preserved under every positive power.
For one fixed admissible \(u,v,M,\gamma\), the proposed upper estimate on a subsequence of every such sequence contradicts (8) on the extracted sequence.
The uncorrected choice \(w=0\) is included.
The proof produces no such upper estimate and settles neither alternative of the unrestricted problem.

### Source completeness and review limits

I found no missing substantive source for these uses.
I checked the retained originals at statement and applicability depth for [Smy08, (2)–(5)](../../literature/pdf/Smy08.pdf#page=2), [Hay59, Part I, (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8), [Mazur–Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2), Ked07 above and [Smy71, theorem on p. 169](../../literature/pdf/Smy71.pdf#page=1).
For the square bound I checked the shifted series \((f-f(0))/z\) against [BNZ22, §2.2, Corollary 2.3, pp. 5–6](../../literature/pdf/BNZ22.pdf#page=5) and the capacity conventions against [Dim19, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12).
I accept the established inputs at these scopes without a new full audit of their original proofs.

The relevant earlier findings agree on [pair normalization and separation](Yin_R_G1473_v1.md#finding), [length for Haar probability](Yin_R_G1480_v1.md#finding), [compression](Yin_R_G1412_v1.md#finding), [discriminant energy](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion), [width](Yin_R_G0562_v186.md#quadratic-divisor), [coefficient contraction](Yin_R_G0562_v1967.md#finding), [matrix congruence](Yin_R_G0562_v206.md#uniform-radical-bound), [powering and unit reduction](Yin_R_G1126_v1.md#finding) and [qualitative removal](Yin_R_G1474_v1.md#finding).
I checked the norm descent directly.
The [C0231 assessment's review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) is a self-review.
The present independent finding concerns the fixed v207 proof and the interfaces used here, with earlier coverage retained only at its recorded scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Simultaneous statement](../../claims/Yin_C_G0147_v207.md#active) | Full hypotheses, correction after cancellation, admissible presentations, constants, (1)–(3) and common multipliers. |
| [Finding](#finding) | [Orbits and compression](../../claims/Yin_C_G0147_v207.md#orbits) | Full multiplicities, integrality, coprimality, pair means, compression, divisibility, repeated index count and (4)–(6). |
| [Finding](#finding) | [Backward evaluation](../../claims/Yin_C_G0147_v207.md#backward) | Entire proof of (2)–(3) for every sign, index and exact prime power, threshold, common zeros, precision and actual field norm. |
| [Finding](#finding) | [Rate and centering](../../claims/Yin_C_G0147_v207.md#rate) | Statement and proof of (7), subpower regime, uniformity, real shifts, degree cost and reducible limitation. |
| [Finding](#finding) | [Prime and successor](../../claims/Yin_C_G0147_v207.md#adjacent) | Statement and proof of (8), prime existence, all allowed corrections and centers, reduction from gap failure and sufficient subsequence criterion only. |
| [Finding](#finding) | [Quantitative pair](../../claims/Yin_C_G0147_v203.md#estimate) | Existence of both integer lengths in (1) for normalized arclength, unrestricted degrees and common factors. |
| [Finding](#finding) | [Shift sets](../../claims/Yin_C_G0147_v203.md#shifts) | Box sizes, termination, exceptional set and uniform mass control used for length. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Digit entropy, absolute choices, collision and exact quotient. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) for total logarithmic measures and circle probability. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Disk majorant, coefficient energy and separation at height H. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Second and fourth moments and Gaussian comparison. |
| [Finding](#finding) | [Support compression](../../claims/Yin_C_G0147_v158.md#linear) | Interval argument alone, including constant members and coincident exponents on opposite sides. |
| [Finding](#finding) | [Quadratic width](../../claims/Yin_C_G0345_v186.md#statement) | Scalar (1) for arbitrary rational annihilators of nontorsion units at their actual degrees. |
| [Finding](#finding) | [Discriminant energy](../../claims/Yin_C_G0345_v108.md#phases) | First harmonic of (3) on the distinct powered conjugates. |
| [Finding](#finding) | [Quadratic floor](../../claims/Yin_C_G0855_v2.md#statement) | Part A for units, unconditional argument through the reciprocal and nonreciprocal endpoints. |
| [Finding](#finding) | [Power congruence and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Full-list (3) and reduction from small total measure to reciprocal units preserving every power degree. |
| [Finding](#finding) | [Coefficient lift](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient contraction with repeated roots for every prime. |
| [Finding](#finding) | [Matrix proof](../../claims/Yin_C_G0345_v206.md#congruence) | Integral characteristic polynomials and the congruence at consecutive prime powers. |
| [Finding](#finding) | [Mazur–Petrenko](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) for the companion matrix of the full prime-to-p power polynomial. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding fibers, unit preservation, exact degree and total measure, termination in existence scope. |
| [Finding](#finding) | [Weil height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height of a unit and the actual degree factor. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula with nonzero constant terms and boundary zeros. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for fixed positive endpoints. |
| [Finding](#finding) | [Nonreciprocal reduction](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Multiplicative threshold and reciprocity convention. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Primary strict threshold for the descended nontorsion unit. |
| [Finding](#finding) | [First active index](../../claims/Yin_C_G0147_v206.md#backwards) | Provenance of the backward argument only. |
| [Finding](#finding) | [Torsion removal](../../claims/Yin_C_G0147_v200.md#removal) | Comparison only with the qualitative dependence at bounded height. |
