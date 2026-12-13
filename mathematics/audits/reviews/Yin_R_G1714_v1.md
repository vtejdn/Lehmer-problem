---
author: Yin
---

# Independent whole-proof review of the determinant costs in C0917 v127

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (2) and (3), with the same constants for the full and reduced products in (3).**
I found no mathematical gap or unresolved necessary premise in (1)–(5), the common-row estimate or the specializations.
The comparison with v111 in line 12 needs the scope qualification below.
It plays no part in the proof.

I reached this finding at 2026-12-13T10:04 UTC as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion, defense or a prior verdict on it.
I worked from the conclusions back to the required estimates, then checked the arguments and dependency premises before consulting earlier project review findings.
The integrated base supplied for the review was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The working inputs are identified separately.

* [C0917 v127](../../claims/Yin_C_G0917_v127.md#statement), all 148 lines, 8,240 bytes, SHA-256 `DC884D2A7645025BDBE50AE20445E099EE4079C338F370731C3064FEE58B8438`.
* [C0917 v122](../../claims/Yin_C_G0917_v122.md#statement), lines 1–203, 12,528 bytes, SHA-256 `C2440379F7C05A0FCDC0887B7845BBE4A462562C6E5FFF558694F809CBCB5035`.
  I checked its proof of the interpolation bound directly at the required reflected input, without assuming an assessment of v122.

This finding makes no adoption or Task decision.

### Parameters, extreme coefficients and the two products

Mahler measures here use natural logarithms and probability arclength.
The roots are nonzero and \(g\le\mu=\sum_i\log^+|\beta_i|\).
If \(\mu\le B_*g\), then \(B_*\ge1\) and for \(g\le B_*^{-2}\) one can take \(\alpha=1/2\) and \(m_0=\lceil16B_*\rceil\), counting every occurrence of depth at least \(g/16\).
This permits a choice of parameters and does not imply \(\mu\le g\) for general \(B_*\).
For a [Salem minimum](../literature/Smy08/Yin_U003.md#smy08-salem-number) there is one exterior occurrence, \(\mu=g\), and \((\alpha,m_0)=(1,1)\) works.

For \(d=\deg P\), an integral companion matrix \(C\) gives \(F_i=\det(I-zC^i)\) for \(i\ge1\) by triangularization, even with repeated roots or coincident powers.
The constant term is one and the leading coefficient is \((-1)^d(\prod_l\beta_l)^i=\pm1\).
The same extreme moduli hold for each normalized cyclotomic factor after substitution and powering, including \(1-z\) at order one.
These facts give constant-one integral products with unit leading coefficients.
An integral primitive gcd can be normalized to have constant one since each constant term is one.
Both quotients then have constant one and unit leading coefficients as well.

By the [root formula](../literature/Den09/Yin_U001.md#mahler-measure), \(m(F_i)=i\mu\) and each substituted correction has measure zero.
The signed and unsigned sums in (4) are respectively \(j\mu\) times the sums of \(\mu_{\rm M}(\ell)/\ell\) and \(1/\ell\) over all divisors of \(\operatorname{rad}j\).
Expansion gives the two products, with empty product one, and \(\sum_{\ell\mid\operatorname{rad}j}1/\ell\le\sum_{n\le j}1/n\le1+\log j\).
Division by a common factor subtracts twice its nonnegative measure from the unsigned total and leaves the difference unchanged.
For any rows in lines 60–64, cross multiplication gives
\[
 m(X)-m(Y)=t(m(U)-m(V))=b\mu\prod_{p\mid j}(1-1/p)>0 .
\]
No uniform positive lower bound on that prime product is needed.
Hence \(1\le f=\operatorname{ord}_0(X-Y)<\infty\), even if both extreme terms cancel.
For any nonzero integral polynomial its measure bounds the log modulus of each of its first and last nonzero coefficients by Jensen after removing a monomial and by the root formula.
There is no bound of this kind assumed for arbitrary interior coefficients.

### Exact linkage to v122

Put \(N=L/(jg)\), so \(Le^{\delta L}\le N\le Le^L\), \(M=\lfloor4N\rfloor\) and \(b=tj\).
Logarithms of moduli add almost everywhere, including after common-factor cancellation, and have integrable singularities at circle zeros.
Thus the factor \(t\) cancels exactly against the normalization \(b\) in line 90.
With \(\widehat u(n)=\int z^{-n}u(z)\,d\nu(z)\), the coefficient at index \(n\ge1\) of \(\log|1-\beta z|\) is \(-(\beta^\flat)^n/(2n)\), where \(\beta^\flat=\beta/\max(1,|\beta|)^2\).
Reflection adds only a constant to the boundary logarithm, and the series at modulus one follows by the square-summable radial limit.
Reflection commutes with positive powers and conjugate symmetry gives a real list.

Write \(s_r=\sum_i(\beta_i^\flat)^r\), take \(y_r\) from v120, and let \(T_j x(l)=\sum_{d\mid l,(d,j)=1}\mu_{\rm M}(d)x_{l/d}/d\).
The uncorrected list is
\[
 x_n^0=\sum_{\ell\mid\operatorname{rad} j}\mu_{\rm M}(\ell)\frac{s_{jn/\ell}}{jn}
      =\sum_{d\mid n,(d,j)=1}\frac{y_{jn/d}}d .
\]
Indeed expanding \(s_r/r=\sum_{d\mid r}y_{r/d}/d\) leaves the multiplier \(\sum_{\ell\mid(d,\operatorname{rad}j)}\mu_{\rm M}(\ell)\) at each combined divisor \(d\mid jn\).
Thus \(T_j x^0(l)=y_{jl}\), using only v120 (3), with no bound on the total number of exterior roots.

For a divisor \(a\mid j\), write \(A_a/B_a=\prod_r(1-z^r)^{c_{a,r}}\) by cyclotomic inversion, with integral finite rows and sign fixed by the constant terms.
Its contribution at \(n\) is \(\sum_{ard=n}c_{a,r}/(ad)\) since the exponent \(j/a\) is divided by \(j\).
Applying \(T_j\) leaves precisely the terms \(ard=l\) with all primes of \(d\) dividing \(j\), by summing the Möbius function over the divisors of \(d\) prime to \(j\).
Every surviving \(ad\) divides \(l_{\mathcal Q}=\prod_{p\mid j}p^{v_p(l)}\), including prime powers beyond those of \(j\).
Consequently v122 (1) holds without linkage between the rows or any bound on their coefficients.
Successive division of \(F_1\) by the determined binomials gives integral exponents \(e_i\), as in v22.
Comparing logarithmic derivatives gives \(\sum_i\beta_i^r=\sum_{d\mid r}d e_d\), so the ordinary trace analog \(f_r\) of \(y_r\) is \(e_r\) by inversion.
This integrality is needed at \(jl\) only for the ordinary trace.

### Uniformity of the interpolation lower bound

I checked v122 (2) by following its contradiction with \(W=W_M(x)=o(L)\).
Failure of a uniform positive lower bound for \(W/L\) at sufficiently small \(g\) would give such a sequence with \(g\to0^+\).
All estimates below allow \(j\), the polynomial and the corrections to vary.

**Phase construction**

Use \(m=m_0\), \(D_0=\lceil8/\alpha\rceil\), \(\sigma=\delta/(40(m+1))\), \(h=\sigma/10\), \(H=\lfloor e^{hL}\rfloor\) and \(k=\lceil10/\sigma\rceil\) in v121.
With \(u_i=\log|\beta_i|>0\), each reflected difference at divisor \(d\mid jn\), after division by \(jn\), costs at most \(2u_i e^{jnu_i/d}/d\).
For \(N\le n\le4N\), either \(u_i<\alpha g/8\) or \(d>D_0\) gives \(jnu_i/d\le\alpha L/2\).
Summing either omission costs \(O((1+L)e^{-\alpha L/2})\) by (1).
The retained set includes a maximal label and has at most \(m\) members.
The angular variant would cost at most another \(2\mu(1+\log(jn))\), since the logs of the root moduli sum to zero.

With \(K=\lfloor c_1 L\rfloor\), the dyadic binomial bound in v16 gives \(\log Q\le\sigma L/2\) for \(Q=D_0!\prod_{p\le K}p\) by taking \(c_1\) small in terms of \(\sigma\).
Applying the v119 box argument to the angles \(j\vartheta_i\) before multiplying by \(Q\) gives
\[
 \log q\le(4m+1/2)\sigma L+o(1)<\delta L/4,\qquad
 |qj\vartheta_i-2\pi Q l_i|\le2\pi Q e^{-4\sigma L}\le e^{-3\sigma L}.
\]
Thus all divisibility tests through \(D_0\) on \(jn\) persist, and division of the lifted angles by each such divisor is valid on integer shifts.
Real labels have zero residual, including the negative labels with initial sign \((-1)^{jn/d}\).
The conjugate pairs give real Taylor coefficients.
For v121's exponents, \(\alpha qjg/8\le|\lambda_i|=|\lambda_i^-|\le e^{-2\sigma L}\) and \(qH^2/N\le e^{-\delta L/2}\).
On the Taylor circle of radius \(e^{\sigma L}\) the denominator stays away from zero since \(qe^{\sigma L}/N=o(1)\).
The \(O_{\alpha,m}(e^{3L})\) bound there gives error \(O_{\alpha,m}(e^{-5L})\) through \(H^2\) because \((k+1)(\sigma-2h)>8\).

For \(a_i=u_i/g\) the slopes of the maximum in v121 (5) lie in \([\alpha/8,1]\).
The bounds \(F(1)\le-4\sigma\) and \(F(3)\ge0\) place the interval about \(F(t_0)=-2h\) inside \([1,3]\), with \(-9h/4\le F\le-7h/4\).
The full scale is \(\log(U(n)/(jn))=LF(n/N)-\log(n/N)-\log L\) in that formula.
Twice the quadratic term of \(e^{\lambda s/d}/(1+qs/n)\) is \((\lambda/d)^2-2(q/n)\lambda/d+2(q/n)^2\).
The denominator error at \(d=1\) is \(O_{\alpha,m}(1/L)\) after normalization since \(q/(n|\lambda_i|)\le8/(\alpha L)\).
For divisors above one and for the negative exponentials the ratio to the leading exponential in modulus is at most \(e^{-\alpha L/16}\).

**Restricted starts**

Take \(Z,B,R,\kappa\) as in v122, lines 53–63.
Every fixed \(Z\) eventually meets the displayed size test, so \(Z\to\infty\), \(B\le\sqrt{L/(W+1)}\) and \(B(W+1)=o(L)\).
Also \(R\mid q\), \(R\le N^{1/10}\), \(\kappa\ge1/R\) and \(LR\log(2N)=o(\kappa N)\).
There is no need for \(B\mid q\).
Counting reduced residues in whole blocks gives v122 (3), with endpoint cost \(O(R)\).
In v122 (4) take frequencies in turns with \(N\|\xi\|\to\infty\).
The complete-block progression when \(\|R\xi\|\ge\sqrt{R/N}\) costs \(O(\varphi(R)\sqrt{N/R})=o(\kappa N)\).
Otherwise rounding \(R\xi\) to \(b'\) changes the normalized residue sum by \(O(\sqrt{R/N})\).
For \(R\nmid b'\) a nontrivial prime component has absolute mean \(1/(p-1)\le1/(Z-1)\).
For \(R\mid b'\) the progression gives relative cost \(O(1/(N\|\xi\|))\), including \(R=1\).
All bounds hold for arbitrary subintervals.

In the normalized quadratic sum, \(A_iA_l\le1\) is log-concave and has variation at most two.
Summation by parts with (4) kills cross terms with divergent scaled angular difference, reducing \(j(\vartheta_i-\vartheta_l)\) modulo \(2\pi\) before scaling by \(N\).
For \(\Delta=jg(a_i-a_l)\) with \(N|\Delta|\to\infty\), the bound \(e^{-|n\Delta+2\log(|\lambda_i|/|\lambda_l|)|}\) has the same variation control.
Applying (3) and integrating the two tails costs \(O(\kappa(1+1/|\Delta|)+R)=o(\kappa N)\).

After subsequence selection the bounded differences define groups.
Within each group the residual angle difference equals \(q\) times the small representative eventually, since both tend to zero and agree modulo \(2\pi\).
Hence \(\lambda_i-\lambda_l=O(q/N)\) and \(|\lambda_l|\ge\alpha qL/(8N)\), giving ratio \(1+o(1)\).
One label maximizes at least \(h\kappa N/(4m)\) times.
At those starts the group contribution divided by the maximizing label's unit phase is \(\sum_i e^{z_i n/N}+o(1)\) uniformly, where \(z_i\) are the limiting scaled complex differences relative to that label.
At zero this entire function equals the group size, even with repeated or colliding phases.
By (3), neighborhoods of its finitely many zeros of total length below \(h/(8m)\) leave a positive fraction of those maximizers.
Thus vanishing normalized mean square is impossible, since the other group squares are nonnegative and all mixed sums between groups are negligible.
This sequence argument yields uniform positive constants, using the bound \(m\) to pass from the mean square to the count of good starts.

**Cancellation against the integer comparison**

On these starts the log modulus of the unscaled quadratic coefficient lies between \(-9hL/4-\log L+O(1)\) and \(-7hL/4-\log L+O(1)\).
Since \(\log H=hL+o(1)\), scaling with \(\log B=O(\log L)\) preserves the window \(H^{-3}\le|[s^2]BP_n|\le H^{-1}\), and the trace truncation and Taylor errors remain \(o(1)\) after multiplication by \(B\).
Order two alone supplies \(\rho k^2=2\) for \(\rho=2/k^2\) in v115, with fixed \(k\le\sqrt{\log H}\) eventually.
Any real linear twist is allowed.

I checked the saving at both endpoints of this window.
In v115 put \(K_0=k(k+1)/2\), \(\eta=\rho/24\) and use moment parameter \(r\) in place of its \(s\).
The defect starts at \(K_0\).
The central binomial lower bound for primes leaves \(2k^3\) choices in \([X^{1/(2k)},X^{1/k}]\) for \(X^{1/k}\ge(2k)^{20}\), while at most \(k^2(k-1)\) divide the nonzero difference product.
The tuple cover costs at most \((1+2k^3(r+k)^k)^2\) and the class with fewer than \(k\) distinct entries costs \(O_{k,r}(X^{2k-2})\).
For a distinguished tuple and \(p>k\), the \(p^{k(k-1)/2}\) extensions of the congruences give at most \(k!\) orders each by Newton's identities, with unique lifts by the unit Vandermonde determinant times \(k!\).
Including the common-residue cost \(p^{2r}\), the representatives and the remaining prescribed-difference count leaves power \(2r+k(k-1)/2-k^2-(2r-K_0+\Delta_r)=-\Delta_r\) of \(p\).
Thus the defect falls by the factor \(1-1/(2k)\) per step and reaches \(\eta k^2\) or less in \(\lceil2k\log(1/\eta)\rceil\) steps.
The smaller \(X\) range and all constants depend only on the fixed parameters.

The two convexity expansions give \(H^{-4r}\) at moment \(4r^2\).
The inner sum is an even absolute power, allowing the first multiplicity to be bounded by \(J_r(H)\) throughout the box.
The second admits the same bound after geometric summation and absolute values.
For \(V_2=rH^2\) and quadratic modulus \(a\), nearest-integer groups with spacing \(a\) on each side save a factor
\[
 O\left(a+\log(2V_2)/V_2+\log(2V_2)/(aV_2^2)\right)
 \le H^{-2/3}
\]
eventually, including exact hits charged at the trivial length.
All remaining coefficients can be arbitrary.
The box cancels \(H^{-2K_0}\), leaving exponent \(2\eta k^2-2/3=-1/2\) before fixed losses.
Taking the root gives the required \(e^{-c_3 L}\) for some uniform \(c_3>0\).

Among the coprime indices, a divisor \(d\) coprime to \(R\) occurs at most \(4\kappa N/d+O(R)\) times and other divisors do not occur.
Summation with weight \(1/d\) gives v122 (5).
It retains \(\gg\kappa N\) good starts with bounded reciprocal divisor sum.
The excluded prime powers and large prime divisors of \(j\) cost
\[
 O\left(\kappa N\left(Z2^{-Z-1}+\frac{L}{K\log K}\right)+LR\right)=o(\kappa N).
\]
Outside these exceptions \(l_{\mathcal Q}\mid B\), so v122 (6) is integral.

For each start and nonzero Möbius term \(d\le K\) dividing \(n\), \(d\mid q\) and the same divisibility holds throughout \(l=n+qs\), \(s=uv\), \(1\le u,v\le H\).
Conversely no new eligible small divisor appears.
Choose a measure of variation at most \(BW+1\) for \(Bx\) at \(m_d=\lfloor4N/d\rfloor\) and index \(l/d\le m_d\le M\).
Replacing \(m_d d/l\) by \(m_d d/n\) in the prefactor costs \(O((BW+1)qH^2/N)=o(1)\) after the weighted sum.
Modulation by \(\mathrm e(-nx/d)\) and pushforward by \(q/d\) yield one measure per start of variation at most \(4(BW+1)\sum_{d\mid n}1/d=o(L)\).
For this measure \(\tau\), the convolution series \(\sum_{r\ge0}(2\pi\mathrm i)^r\tau^{*r}/r!\) starts with \(\delta_0\) and has coefficient \(\mathrm e(\widehat\tau(s))\).
Its variation is at most \(\exp(2\pi\|\tau\|_{\rm TV})=\exp(o(L))\), absorbed by the uniform linear-twist saving after integration with twist \(-x\) at circle coordinate \(x\).
The approximate coefficients have imaginary parts \(o(1)\) since the target list is real, so replacing them in the exponential costs \(o(1)\).

For every fixed \(u,v\) the shift is injective into \([N,4N]\) and preserves coprimality to \(R\).
Exceptions therefore cost \(o(1)\) in the mean, even when charged two each.
The last prescribed coefficient at each cutoff gives \(|x_i|\le W\), so the remaining mean error is at most
\[
 o(1)+O\left(BW\left(\frac1K+\frac{R\log(2N)}{\kappa N}\right)\right)=o(1).
\]
The same exponential average must tend to one by integrality and to zero by cancellation.
This establishes the uniform lower bound \(W_M(x)\gg L\) used in v127.
The proof uses neither the linked correction hypothesis of v121 (2) nor its separate assertion about arbitrary errors.

### Radial lower bound (5)

In v26 (2)–(4) substitute \(M\) for the length, \(M'\) for the mass and \(tj\) for the normalization divisor.
At \(s=1/M\), \(w_s=-2\log|(X/Y)(e^{-s}z)|/b\) has norm
\[
 \|w_s\|_1=\frac2b(2h_s-m_s(X)-m_s(Y))\le4h_s/b
\]
by the pointwise maximum identity and the two constant terms.
After undamping \(\widehat w_s(n)\) by \(e^{sn}\), the correction to subtract for each signed exterior occurrence \(\gamma=e^u\mathrm e(\theta)\) is
\[
 \frac{\epsilon_\gamma}{b}\mathrm e(n\theta)
 \int_{-u}^{-u+2\min(s,u)}e^{vn}\,dv ,
 \qquad \mathrm e(x)=\exp(2\pi\mathrm i x).
\]
For \(u\le s\) the scaled occurrence is inside or on the circle, while for \(u>s\) its undamped reflection has the factor \(e^{2sn}\).
This gives both endpoints and the sign, counting common factors with both signs.
The integration lengths sum to at most \(2M'\), and \(v\le s\).
For \(v\le0\) the coefficients \(e^{v|n|}\) come from Poisson probabilities including the point mass at zero.
For \(0<v\le s\) and for undamping, the cutoff symbols \(e^{vM|x|}\chi_0(x)\) with smooth compactly supported \(\chi_0=1\) on \([-2,2]\) have uniformly bounded derivative variation.
Translation by \(-\theta\) gives the phase and conjugation symmetry gives a real even signed measure.

For these symbols at scale \(M\), and for \(u\chi(u)\) at each scale \(l\) in line 93, the sum of absolute second differences at scale \(T\ge1\) is at most the derivative variation divided by \(T\).
The kernel bound \(O(\min(T,1/(T\|x\|^2)))\) follows by summing coefficients and by multiplying by \((1-\mathrm e(x))^2\).
Integration costs \(O(1)\), including \(T=1\).
Thus the single representative through \(2M\) gives a complex measure at every \(1\le l\le M\) with coefficients \((n/l)x_n\) through \(l\).
All other frequencies are free.
This proves \(W_M(x)\ll(h_{1/M}+M')/b\) and hence (5).
Only the positive **indices** are specified.
No sign condition, bounded mass hypothesis, degree cutoff or integral root of the quotient enters.

### Radial upper bound for the actual two rows

Remove the common monomial from \(D,E\), preserving all four costs.
With the resulting multipliers the triples \((DL_i,ER_i,DL_i+ER_i)\) are nonzero at zero.
Their minors are \(\Delta,\Delta,-\Delta\), where \(\Delta=DE(X-Y)\), \(J=\operatorname{ord}_0\Delta=f+k_0\) and \(k_0=\operatorname{ord}_0(DE)\).
In particular both forms cannot vanish identically.
The six costs sum to \(S_0=M'+2m(D)+2m(E)+\sum_i\mathcal M(DL_i+ER_i)\le M'+2S\).
Independent pairs would give \(D_1E_2 X-E_1D_2Y\), with no guarantee that \(D_1E_2=E_1D_2\).

I checked the variable-radius argument in v25, lines 471–523, against v20 (6)–(18).
The following points control its constants.

* A nonconstant meromorphic quotient after cancellation extends past the closed disks, has finite fibers there and finite spherical boundary length.
  For either triple \(0,\infty,\pm1\), normalized area satisfies \(S(r)\le n+C\mathcal L(r)\), with \(n\) the distinct interior count on the enlarged disk and \(\mathcal L\) the boundary length with multiplicity.
  Since \(\mathcal L(r)^2\le8\pi^2rS'(r)\), integration where \(S>n\) costs at most \(8\pi^2 C^2/\log(1+\eta)\) beyond \(n\).
  Constant quotients cost zero area.
  The Riesz mass of the log Euclidean norm equals this normalized area plus the minimum common vanishing orders.
* In the case of six nonzero entries, row quotients at \(0,\infty,-1\) control both row masses on \(4E\) by \(O(1+n_0(64E))\) in v20's disk notation.
  Harmonic normalization on a circle of radius between \(3d\) and \(4d\) costs that order at one common point of the quarter disk, since \(\log(8d/|z-w|)\) integrates there to \(O(d^2)\) per source.
  Each row has two entries reaching half its maximum, so a cross-product in distinct columns reaches at least the product of the two normalized row norms divided by eight.
  Jensen with radius \(2d\) there has weight at least \(\log(8/5)\) on \(E\).
  One area is therefore controlled without the determinant, leaving just two simple counts in v20 (9).
* The center substitution by a power \(a\) multiplies \(J\) by \(a\) and divides the chosen depth by \(a\), preserving \(Js\) and the distinct nonzero Jensen weights after summing lifts.
  It can be chosen separately for each tuple to bound the contribution at depths at least \(1/2\) by two per pair using the mean at \(1/4\).
  The center and common zeros cost \(O(1+S_0)\).
  The lower and upper disk weight factors in v20 (15)–(16) are respectively \((1-\eta)^2/(1+\eta)^3\) and \(\rho^2(1+\rho\eta)^2/(1-\rho\eta)^3\), from inscribed and circumscribed disks of centers.
  Their ratio in the upper estimate tends to one at \(\rho=1+\eta\).
  The factor at \(\rho=64\) charges only row zeros.
* For \(0<s\le1/J\) the shallow centers up to depth \(16/J\) cost \(O_\eta(1+\log(1/(Js)))\).
  On deeper disks denominator zeros charge row zeros.
  For the remaining disks the harmonic majorant of the log maximum works even at common boundary zeros by linear factor reflection.
  The fraction where a denominator loss exceeds \(Jt'/16\) at depth \(t'\) is at most \(\min(1,16W(s)/(Jt'))\) by Jensen and the integer constants, with \(W(s)\) the sum of the pair means in v20.
  Integration against \(dt'/t'\) costs \(O_\eta(1+\log(2+W(s)))\).
  Elsewhere the doubled-disk loss is at most \(3Jt'/16\).
  The order \(J/2\) decay leaves exponent \((1-2\eta-1/16)/2-3/16>1/4\), giving area \(O(e^{-Jt'/2})\) by Cauchy's estimate.
  The coefficient on the determinant count is therefore \(2(1+O(\eta))\) in the three-pair case, with an absolute implied constant.

Dividing by a column nonzero at zero in both rows shows that the orders agree after truncation at \(J\).
If some order reaches \(J/2\), including equality or infinity, both corresponding entries qualify.
Pair each with the nonvanishing column.
The remaining entry provides the third value through a sum or difference, giving zero determinant counts.
Absorb the logarithm in v20 (12) into half the mean plus a constant.
For a zero entry use the other coordinate's radial mean directly.
The maximum in each row is at most twice the chosen pair maximum, so the two row bounds control both cross-products at cost at most an extra \(2\log 2\).

Otherwise at most one common order \(r_i\) is positive.
Removing \(z^{r_i+r_l}\) from each cross pair gives equal nonzero integer constants, nonnegative means and difference order \(J-r_i-r_l>J/2\).
By Jensen at \(s/2\) the excess of the common weighted distinct count over each corresponding pair mean is at most
\[
 \log2+(J-r_i-r_l)s/2-\log|[z^J]\Delta|\le\log2+1/2
\]
since the initial coefficient is a nonzero integer.
Averaging the three bounds supplies \(W(s/2)/3\) as the mean term.
The resulting coefficient \(2(1+O(\eta))/3\) can be fixed below \(3/4\) before absorbing the logarithm into \(W(s)/8+O_\eta(1)\).
Iteration then has ratio at most \(6/7\) and a summable extra \(i\log2\) at step \(i\).
The remainder tends to zero for each fixed tuple by finiteness of \(W(0)\), with no degree-dependent loss in the geometric sum.
Restoring the monomial only decreases a radial mean.
This proves v25 (19) throughout its stated depth range.

Take \(s=\min(1/M,1/J)\).
Subharmonicity and \(m_s(DE)\ge-k_0s\ge-1\) give
\[
 h_{1/M}(X,Y)\le h_s(DEX,DEY)-m_s(DE)
       \ll1+M'+S+\log^+(M/f)
\]
since \(\log(1/(Js))=\log^+(M/J)\le\log^+(M/f)\).
This includes \(M<f\).
Neither v25 (18) nor its assumption on an occupied index is needed.

### Constants, specializations and scope

Write \(A_0\) for the constant in \(bL\le A_0(h_{1/M}+M')\) and \(B_0\) for the absolute radial upper constant.
For \(L\ge1\),
\[
 1+\log^+(M/f)\le1+L+\log(4L)\le4L .
\]
Thus \(C_1=A_0(1+B_0)\), \(C_2=4A_0B_0\) work in line 117.
Take \(b_0=\max(1,\lceil2C_2\rceil)\).
Then \(M'+S\ge bL/(2C_1)\) for any such presentation with \(b\ge b_0\).
A bound for \(S\) alone follows along families with \(M'=o(bL)\).
For the rows \((U^t,V^t),(1,1)\), full or reduced,
\[
 M'/(bL)\le g^\alpha(1+\log j)/L\le 2e^{-\alpha L}.
\]
Choose \(L\) large enough for this to be at most \(1/(4C_1)\).
Then (3) follows with \(1/(4C_1)\), uniformly even for unbounded \(t\), and \(D=1,E=-1\) in particular gives the bound on \(m(U^t-V^t)\).
If \(D+E=0\) the other form is nonzero, and if \(DU^t+EV^t=0\) the sum \(D+E\) is nonzero.
No logarithm of the zero polynomial is integrated.

For \(j=p^r\) the two divisors of the radical give \(F_j,F_{j/p}\), including \(F_1\) when \(r=1\).
Taking \(A_1=A,B_1=B\), all other corrections trivial and \(t=1\) gives exactly (2) with \(D=1,E=\pm z^a\).
Both multipliers have measure zero.
The other form \(1\pm z^a\) costs zero for \(a>0\), and at \(a=0\) costs either \(\log2\) or zero by convention.
The target cannot vanish because the summands have unequal measure, even for coincident degrees and cancelling leading or constant terms.
For \(j=1\) with trivial corrections the same calculation uses \(U=F_1,V=1,b=t\) and measure difference \(t\mu\).
Requiring also \(L\ge8C_1\log2\) permits \(c=1/(8C_1)\) in all assertions.
The choices depend only on \(\alpha,\delta,m_0\), independently of the degrees, orders of cancellation, primes, shifts, correction multiplicities and multipliers.
The proof gives existence without a numerical value for the interpolation constant.

**Qualification to line 12**

The upper scale \(g^{-1+\delta}\) is \(o(1/\mu)\) for \(\mu=O(g)\), in particular for Salem minima.
In this setting the comparison with the positive window of [v111 (1)](../../claims/Yin_C_G0917_v111.md#statement) is accurate for growing prime powers.
In general (1) gives only \((j+j/p)\mu\le(3/2)g^{\alpha+\delta-1}\), which need not give v111's small fixed bound from these estimates when \(\alpha+\delta\le1\).
Also v111 assumes a minimum and \(j\to\infty\), and its displayed correction uses paired substitutions.
I would qualify the comparison by \(\mu=O(g)\) and growing \(j\) on common inputs.
No general inclusion of the hypotheses is used or established.

For each family in (1), even a single eligible choice per input with an \(o(jL)\) upper bound on a subsequence contradicts (2).
A fixed prime power at least \(b_0\) eventually satisfies the upper cutoff.
There is no assertion for all smaller prime powers at \(t=1\), nor for \(j\asymp1/\mu\) on a Salem sequence.
The argument supplies no such upper construction, unrestricted depth or mass control, existence of a shrinking family or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and prior evidence

I found adequate source evidence for the mathematical uses above.
I accept the external formulas at statement, normalization and application depth.
I checked [Ahlfors (1935), §21 (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) and [§26 (b₁), pp. 188–189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=33).
His sphere of diameter one gives exactly the normalized area and half the boundary length of v20.
[Zhang v1, Definitions 1.2–1.3 and Theorem A, pp. 2–4](https://arxiv.org/pdf/2307.04623#page=2) gives the unit sphere formulation with area \(4\pi\) and simple interior count.
I also checked [Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3, pp. 2–3](https://arxiv.org/pdf/2305.13526#page=2).
I use Ahlfors and Zhang for the normalization, avoiding the extra divisor \(\pi\) in the area display on p. 2 of the latter joint paper, also flagged in [R1545](Yin_R_G1545_v1.md#finding).
[Cherry and Eremenko v2, §3, Theorems 3.1–3.2, pp. 4–5](https://arxiv.org/pdf/math/0607743#page=4) use \(2dd^c=\Delta/(2\pi)\) in measure notation, as required for these disk potentials.
The compact disks have finite mass and Jensen is applied at finite center values.

For cyclotomic factorization and integrality I used [Bell, pp. 3 and 6, Theorem 7](../literature/Bel17/Yin_U001.md#bel17-u001), normalizing the sign at order one.
For scalar Jensen with boundary zeros, Poisson mass and primitive factorization over \(\mathbb Z\), I used the recorded inspections in [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001), [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) and [R1560 on Hun74, III.6.11 and III.6.14](Yin_R_G1560_v1.md#finding).
For the pairwise coprime prime moduli I used [R1662 on Hun74, III.2.25–26](Yin_R_G1662_v1.md#finding).
At the rounded frequency \(b'/R\) the unnormalized character sum over reduced residues is the Ramanujan sum, so the residue product in v122 is the squarefree Ramanujan sum divided by \(\varphi(R)\), agreeing with [Tóth v2, (1)–(2), p. 1](https://arxiv.org/pdf/1104.1906#page=1).
For v115 I checked [Montgomery and Vaughan, §24.1, Lemma 24.4, p. 45](https://personal.science.psu.edu/rcv4/Vol3/Vol3.pdf#page=53) for the distinct-residue bound and [Kerr, Mérai and Shparlinski v4, §2.5, p. 6](https://arxiv.org/pdf/2001.03380#page=6) for the Korobov attribution.
These identify methods proved locally.
I did not re-audit entire external proofs, determine priority or perform proof-assistant verification.

The proof prefixes of v20, v25, v26, v115 and v121, respectively 32,870, 35,016, 40,058, 9,969 and 14,940 bytes, match the digests in [R1514](Yin_R_G1514_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1704](Yin_R_G1704_v1.md#finding) and [R1710](Yin_R_G1710_v1.md#finding).
I compared the pertinent arguments and bindings after my checks.
I used [R1710's source inspections](Yin_R_G1710_v1.md#finding) for the simultaneous approximation, Taylor and isolated-zero steps at their unchanged hypotheses.
I checked the current v113 kernel argument and v111 comparison directly against the relevant passages in [R1702](Yin_R_G1702_v1.md#finding) and [R1693](Yin_R_G1693_v1.md#finding).
Their qualifications about a closing note and earlier mass do not enter these uses.
I also compared [R1713](Yin_R_G1713_v1.md#finding) after reaching my finding.
It binds the same v122 digest and agrees on the independent corrections, restricted density, full prime valuations and reflected input.
After the [v122 assessment](../../claims/Yin_C_G0917_v122.md#decision-independent-divisor-corrections) was appended I verified that the first 12,528 bytes still match that digest.
Its conclusion stops at the interpolation norm.
The passage to the two actual polynomial costs in v127 requires the radial estimates and absorptions checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v127 statement](../../claims/Yin_C_G0917_v127.md#statement) | All hypotheses, (1)–(3), uniform quantifiers, corrections, reductions, examples and the line 12 qualification. |
| [Finding](#finding) | [v127 rows](../../claims/Yin_C_G0917_v127.md#rows) | Every presentation, (4)–(5), extreme coefficients, cancellations, power normalization and all cutoffs. |
| [Finding](#finding) | [v127 determinant](../../claims/Yin_C_G0917_v127.md#determinant) | The common rows and every order case, constants, two absorptions, zero forms and both specialized bounds. |
| [Finding](#finding) | [v127 scope](../../claims/Yin_C_G0917_v127.md#scope) | Subsequence criterion, fixed powers, omitted positive window and limits for G0001. |
| [Finding](#finding) | [v122 statement](../../claims/Yin_C_G0917_v122.md#statement) | The reflected case of (1)–(2) at the exact scale and multiplicity hypotheses of v127. |
| [Finding](#finding) | [v122 sieve](../../claims/Yin_C_G0917_v122.md#sieve) | Choice of Z and B, density and uniform exponential sums on varying intervals. |
| [Finding](#finding) | [v122 quadratic](../../claims/Yin_C_G0917_v122.md#quadratic) | Restricted mean square, scaled quadratic window and uniform perturbations. |
| [Finding](#finding) | [v122 comparison](../../claims/Yin_C_G0917_v122.md#comparison) | Exceptional indices, clearing, small and large divisors, integrality and averaging over the same starts. |
| [Finding](#finding) | [v122 products](../../claims/Yin_C_G0917_v122.md#products) | The full quotient (7), signs, substitutions, every prime of j and arbitrary independent correction rows. |
| [Finding](#finding) | [v121 statement](../../claims/Yin_C_G0917_v121.md#statement) | Mass and depth comparison, norm and parameters, including the example with bounded \(\mu/g\). |
| [Finding](#finding) | [v121 phases](../../claims/Yin_C_G0917_v121.md#phases) | Truncation (3), step, real phases and approximation (4) with errors after scaling. |
| [Finding](#finding) | [v121 quadratic](../../claims/Yin_C_G0917_v121.md#quadratic) | Formula (5), group comparisons, compactness and order two with free linear twists. |
| [Finding](#finding) | [v121 interpolation](../../claims/Yin_C_G0917_v121.md#interpolation) | Independent cutoff measures and the construction of (7)–(8) applied to Bx. |
| [Finding](#finding) | [v121 inversion](../../claims/Yin_C_G0917_v121.md#inversion) | Ordinary trace integrality, injectivity, comparison of real and complex exponentials only. |
| [Finding](#finding) | [v120 statement](../../claims/Yin_C_G0917_v120.md#statement) | Full reflected traces and Euler coordinates only. |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Exterior difference formula and angular error under the replacement assumptions. |
| [Finding](#finding) | [v120 consequences](../../claims/Yin_C_G0917_v120.md#consequences) | Divisor identity (3) without the density assertion or its total count restriction. |
| [Finding](#finding) | [v119 progression](../../claims/Yin_C_G0917_v119.md#progression) | Simultaneous box construction before multiplication by Q. |
| [Finding](#finding) | [v119 phases](../../claims/Yin_C_G0917_v119.md#phases) | Variation and grouping mechanism adapted to fixed order two. |
| [Finding](#finding) | [v115 statement](../../claims/Yin_C_G0917_v115.md#statement) | Product shifts for fixed degree, weight two, every real linear term and either endpoint. |
| [Finding](#finding) | [v115 mean](../../claims/Yin_C_G0917_v115.md#mean) | Orthogonality, prime supply, cover and defect at the required fixed parameters. |
| [Finding](#finding) | [v115 lifting](../../claims/Yin_C_G0917_v115.md#lifting) | Translated congruences, distinct residues, representative count and decrease of the defect. |
| [Finding](#finding) | [v115 shifts](../../claims/Yin_C_G0917_v115.md#shifts) | Two expansions, positivity, geometric saving and uniform root extraction. |
| [Finding](#finding) | [v113 weights](../../claims/Yin_C_G0917_v113.md#weights) | Second differences and bounded kernel norms only, including scale one. |
| [Finding](#finding) | [v112 classes](../../claims/Yin_C_G0917_v112.md#classes) | Prime-part notation on the cofactor only. |
| [Finding](#finding) | [v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures at each cutoff, normalization and last coefficient. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Lines 53–111, (2)–(4) for arbitrary distinct integral constant-one pairs and the full divisor b. |
| [Finding](#finding) | [v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Sampled symbols with uniformly bounded derivative variation only. |
| [Finding](#finding) | [v25 targets](../../claims/Yin_C_G0917_v25.md#targets) | Lines 471–523, (19) and its transfer at arbitrary length, including length below the first discrepancy. |
| [Finding](#finding) | [v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Integral Euler recursion for the reversal. |
| [Finding](#finding) | [v20 statement](../../claims/Yin_C_G0917_v20.md#statement) | Total logarithm and the convention omitting an identically zero form. |
| [Finding](#finding) | [v20 determinant](../../claims/Yin_C_G0917_v20.md#determinant) | Radial means, Jensen and integral rows with proportional nonzero constant vectors. |
| [Finding](#finding) | [v20 ahlfors](../../claims/Yin_C_G0917_v20.md#ahlfors) | Normalized area, simple count and the two triples in (6)–(7). |
| [Finding](#finding) | [v20 local](../../claims/Yin_C_G0917_v20.md#local) | Local elimination of one determinant count in (8)–(9). |
| [Finding](#finding) | [v20 radial](../../claims/Yin_C_G0917_v20.md#radial) | Hypotheses and coefficient of (12) throughout the variable depth interval over the integers. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | Jensen weights, common zeros, power substitution and center costs. |
| [Finding](#finding) | [v20 averaging](../../claims/Yin_C_G0917_v20.md#averaging) | Upper and lower disk weights and distinction between the two enlargement factors. |
| [Finding](#finding) | [v20 deep](../../claims/Yin_C_G0917_v20.md#deep) | Shallow cost, exceptional centers, harmonic loss and integrable area on the good disks. |
| [Finding](#finding) | [v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | Both order regimes, integer first coefficient, (18), averaging and contraction. |
| [Finding](#finding) | [v16 progression](../../claims/Yin_C_G0917_v16.md#progression) | Dyadic prime product bound only. |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Comparison with (1)–(3) only, including paired substitutions and growth of the exponent. |
| [Finding](#finding) | [C0909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Linear-factor reflection and Fourier sign at positive frequencies. |
| [Finding](#finding) | [C0147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed binomial expansion and logarithm on the circle. |
| [Finding](#finding) | [C0147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Pointwise log maximum identity integrated after dilation. |
| [Finding](#finding) | [C0147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant including common boundary zeros. |
| [Finding](#finding) | [C0345 v904 area](../../claims/Yin_C_G0345_v904.md#area) | Disk Green potential and Riesz normalization only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization and root formula with multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Scalar Jensen after removing the initial monomial, allowing boundary zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem signature and its total logarithmic measure. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization and integrality for every positive order. |
