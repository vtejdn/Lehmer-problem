---
author: Yin
---

# Independent review of rational approximation for a polynomial quotient

## Finding

At 2026-12-26T12:55 UTC I found no mathematical gap in (1), its extension to integral pairs, (2) or the concluding assertion about infima in [C345 v961](../../claims/Yin_C_G0345_v961.md#statement).
The constants in (1) can depend on the fixed fraction alone.
The proof gives neither a rate for the small-measure threshold nor a bounded approximation for arbitrary inputs of small measure.
This is an intermediate proof review and makes no Claim or Task decision.

Sheng Yin is the human author of this record.
I reviewed the entire fixed working candidate as a separate Codex agent in a fresh context, with no role in its development or repair.
The input was the 309-line, 14,934-byte file with SHA-256 `091ECC03099C15E7632906BD4F53AC37DE50C982FAC5CA07B7F22993CD5CF442`.
I received the fixed input, scope, human requirements, points to challenge and the main agent's startup checks.
I formed my initial findings from the candidate and the mathematical passages of its local inputs before reading the relevant decisions, source evidence and earlier dependency findings.
I used no proposer discussion, defense, drafts or route summaries.
I checked the introduction, statement and all six argument sections, including the input interfaces below.

### Normalization and a test with large individual moments

For a polynomial \(C\) of constant term one, the root product gives \(\log|\operatorname{lc}C|=-\sum_\alpha\log|\alpha|\).
Thus the centered circle formula with natural logarithms and probability measure gives \(m(C)=\sum_{|\alpha|<1}-\log|\alpha|\).
The logarithms are integrable even at repeated circle roots.
Taking the maximum almost everywhere yields
\[
  \|L\|_1=2h-M,\qquad
  m(A)+m(B)+\|V\|_1=2k,\qquad k=h(A,B).
\]
In particular \(k\ge0\), even with shared factors.
The root product also gives \(\sup_{|z|=1}|C(z)|\le 2^{\deg C}e^{m(C)}\).
Bounding the maximum by the sum of the two positive parts gives \(h\le M+2d\log2\).
This disposes of \(M>d\), and \(k>h\) is immediate in (1).
Otherwise \(\gamma(\mathbb T)\le 2(h+k)\le 4(1+2\log2)d<10d\).

For a test take integers \(n\ge2,\ d\ge n,\ N\ge1\) and put
\[
 P=(1-X)^n,\qquad Q=(1-e^{2/n}X)^n,\qquad E=(1-X)^N,
 \qquad A=EP(1+X^d/2),\qquad B=EQ.
\]
Then \(P,Q\) are coprime and \(PB-QA=-X^d EPQ/2\) has order exactly \(d\).
Both quotients have a genuine pole of order \(n\) at \(e^{-2/n}\).
For \(|z|=1,\ r=e^{2/n}\) one has \(|1-rz|^2=r|1-z|^2+(r-1)^2\), so \(|Q|\ge e|P|\) and \(|B|\ge |A|\).
Consequently \(M=h=k=2\).
Integrating on a fixed arc of positive length where \(|1-z|\ge3/2\) bounds both individual positive logarithmic moments of \(P,Q\) below by a positive constant times \(n\).
The degrees of the approximants can grow arbitrarily with \(N\).
This works at \(d=n\), and taking \(d=n^3\) even gives \(b=n^2\log^-|e^{2/n}-1|/d=O((\log n)/n)\).
An estimate of either individual positive moment by \(O(1+h+b)\) would therefore fail.

### Pairing, resultant and radial energy

Write \(n=\deg P,\ l=\deg Q\) for the actual degrees.
In C917 v87 take one entry of weight one on each side.
For a reciprocal root \(x\) of \(P\) put \(H_x=\max(1,|x|)\), \(u=x/H_x^2\), and use \(y,H_y,v\) for \(Q\).
The reflected modulus uses the scalar \(e^{m(P)}=\prod_x H_x\) because \(|1-xz|=H_x|1-uz|\) on the circle.
At smoothing parameter \(r>0\), the Fourier coefficient of a single reflected logarithm at frequency \(j>0\) is \(-(e^{-r}u)^j/(2j)\).
Including the negative frequencies gives
\[
 [g,p_r]=(n\bar g-\Sigma_Pg)/2,
 \qquad \Sigma_Pg=\sum_x\mathcal P_{e^{-r}\bar u}g,
\]
where \(\mathcal P_w\) is Poisson evaluation at \(w\).
In particular the evaluation point is conjugated and the second damping factor appears when evaluating \(p_r\) at the points for \(Q\).

For bases on the same side of the circle, \(|x-y|/(H_xH_y)=|u-v|\le|1-u\bar v|\) by squaring.
For opposite sides the normalized distance equals \(|1-u\bar v|\).
The inequality \(|1-\lambda z|^2\ge\lambda|1-z|^2\) for \(|z|\le1,\ 0<\lambda<1\), applied with \(\lambda=e^{-2r}\), costs at most \(r\) in each log distance.
Evaluation of \(Q\) at \(1/x\) cancels the leading coefficient factor of \(P\) in the ordinary resultant, giving \(|\operatorname{Res}(P,Q)|=\prod_{x,y}|x-y|\).
Thus
\[
 \Sigma_Qp_r=l m(P)+\sum_{x,y}\log|1-e^{-2r}u\bar v|
       \ge\log|\operatorname{Res}(P,Q)|-n m(Q)-rnl .
\]
This counts repetitions and uses no padding to \(d\).
With a constant entry the cross product is empty and the resultant is one.

Expanding the pairing as in v87 (9)–(11) gives
\[
 \begin{aligned}
 [p_r-F_r,q_r-F_r]
  &=\mathcal D(F_r)-\tfrac{n+l}{2}\overline{F_r}
       +\tfrac12\big(\Sigma_P(F_r-q_r)+\Sigma_Q F_r+n m(Q)\big)\\
  &\ge\mathcal D(F_r)-\tfrac{n+l}{2}\overline{F_r}
       +\tfrac12\big(\log|\operatorname{Res}(P,Q)|-rnl\big).
 \end{aligned}
\]
Here positivity of Poisson evaluation gives \(\Sigma_P(F_r-q_r)\ge0\) and \(\Sigma_Q F_r\ge\Sigma_Qp_r\).
For \(w=p_r-q_r\) the two functions paired are \(w-f(w)\) and \(-f(w)\), where \(f(w)=\tfrac12\log(1+e^{2w})\) has derivative strictly between zero and one.
The product of their increments is nonpositive.
In the double integral of v961 the surviving Fourier multiplier is \(|j|\) for each sign, since the geometric sum of length \(|j|\) has squared \(L^2(\omega)\) norm \(|j|\).
Smooth Fourier approximation in \(C^1\) bounds the difference quotients at the diagonal and justifies this identity.
Hence the displayed pairing is at most zero.

At each fixed pair the reflected moduli converge uniformly and their limiting squared sum has a positive minimum by coprimality.
Thus \(F_r\to F\) uniformly, and passage first in each finite energy sum and then to their supremum gives (3) with \(rnl\to0\).
The signs give the upper cost \(-\log|\operatorname{Res}|\le db\), and \(\bar F\le h+\frac12\log2\).
No determinant limit from v87 or integrality assumption is needed.
In (4) integrating \(j^2e^{-2|j|y}\) gives \(|j|/2\) for \(j\ne0\), and the constant mode drops out.
The fundamental theorem along each radius followed by Cauchy–Schwarz on the region of area \(\int y\,d\omega\) proves (5) without differentiating \(y(t)\).

### The crossing radius and the change of mass

I checked v956 (3) for arbitrary finite positive measures.
For \(a>0\), \(\{b_\rho\ge a\}=\{J_\sigma(\cdot,a)\ge\rho\}\) by continuity and decrease, with equality at positive crossings and the stipulated empty case for zero measure.
At a crossing \(s\), the ball of radius \(s\) and dyadic annuli give the factor four in the sum in v956.
Failure of its (4) at every \(j\) would give \(1\le\frac14\sum_{j\ge0}(j+1)^{-2}<1\).
For a fixed \(j\), a permanently remaining ball of radius \(r>0\) would force infinitely many disjoint choices of radius at least \(r/2\).
A ball discarded on meeting a chosen ball of radius \(r_i\) has radius at most \(2r_i\), and its center is within \(3r_i\).
At each such center the crossing height is at most \(2^{1-j}r_i\), which also covers the chosen center.
Summing these bounds on the enlarged balls costs \(O(2^{-j}\sum_i r_i^2)\) in integral, since each enlarged ball has probability at most \(3r_i/\pi\) even if it covers the circle.
Disjointness of the closed balls handles atoms, and v956 (4) bounds this cost by \(O(2^{-j}(j+1)^2\sigma(\mathbb T)/\rho)\).
Summation proves (6).

In v961 the upper envelope of the functions \(s_0(u)-D(t,u)\) and the floor is \(1\)-Lipschitz by the triangle inequality.
Each positive contribution with \(r=s_0(u)>D(t,u)\) satisfies
\(r^2+D(t,v)^2\le r^2+(r+D(u,v))^2\le3(r^2+D(u,v)^2)\).
Hence \(b_{\tau d/3}(t;\gamma)\ge r\), which controls even an unattained supremum.
The envelope dominates the original crossing, so \(J_\gamma(t,s)\le\tau d\), and integrating the majorant gives (7).
The floor costs at most one in \(d\int s\,d\omega\).
For \(s\le1,\ 1\le v\le2\) the real kernel numerator is \(O(s)\) and the denominator is bounded below by \(2(s^2+x^2)/\pi^2\).
For \(s\ge1\) use \(K_{sv}\le\coth(1/2)\) and \((1+s)s/(s^2+x^2)\ge1/(1+\pi^2)\).
This checks the absolute constant from v956 before the choice of \(\tau\).
Since \(S=\max(1,\sqrt{10/\tau})\), \(\tau(1+S)\to0\), giving (8) with \(\tau,S\) fixed solely by \(\delta\).

For (9) hold the source point \(u\) fixed and put \(a=\epsilon s(u)\).
Choose \(\epsilon\) so small that \(\sqrt\epsilon\le1/2,\ \epsilon S\le1,\ \sqrt\epsilon S\le\pi\).
On \(D(t,u)\le a/\sqrt\epsilon\), the ratio \(y(t)/a\) differs from one by at most \(\sqrt\epsilon\).
The absolute logarithmic derivative is at most \(r\coth r+r\coth(r/2)\) with respect to \(\log r\), bounded for \(0<r\le1\).
Integrating in \(\log r\) gives the lower factor \(1-O(\sqrt\epsilon)\), uniformly even when \(a\to0\).
The omitted fixed-radius integral is bounded by \(C\int_{a/\sqrt\epsilon}^\infty a x^{-2}\,dx=C\sqrt\epsilon\).
This proves the required lower bound on mass in the \(t\) variable.

The direction matters.
For example, take \(s(t)=\min(1,1/d+D(t,0))\) to test the Lipschitz conditions in isolation.
For \(1/d\le|t|\le1/2\) one has \(|t|\le s(t)\le 2|t|\), so the kernel formula gives \(K_{\epsilon s(t)}(t)\gg\epsilon/|t|\).
Its integral at \(u=0\) grows at least as fast as a positive multiple of \(\epsilon\log d\) for fixed small \(\epsilon\).
Thus the Lipschitz conditions alone give no uniform upper mass bound as \(d\) grows.
At the actual radius, \(D_C=F-L_C\ge0\) has integral \(\bar F-m(C)\le h+\frac12\log2\).
Nonnegative integration in (9) bounds \(\int(D_C-U_{D_C})\,d\omega\) from above, exactly the sign in
\[
 U_{L_C}-L_C=U_F-F+D_C-U_{D_C}.
\]
All integrals are finite for each input since \(y(t)\ge\epsilon/d\).
Equations (3), (5) and (7) bound the common term in absolute mean by
\(C_\delta\sqrt{\epsilon(1+h+b)(1+h+k)}\).
For each reflected factor \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\ge0\) with \(r=e^{-y}\), \(|z|\le1\).
Thus v956 (7) costs \(y/2\) per factor, including a boundary root, and zero for a constant.
Twice the integrated negative part of \(U_{L_C}-L_C\) costs at most \(\epsilon d\int s\,d\omega\).
Adding this to the signed bound and using \(k\le h\) gives (10) by the triangle inequality for \(P,Q\), with constant independent of small \(\epsilon\).

### The two denominators and continuation

For v956 (5), the analytic coefficients \(-w^j/j\) of \(\log(1-wz)\) are square summable for \(|w|\le1\).
Radial \(L^2\) convergence identifies their real part on the circle away from the possible zero.
This is the single-factor calculation in C917 v5 and imposes no equal-degree condition.
For \(\alpha=e^{-\lambda+i\phi}\) inside the disk the squared ratio \(|1-\bar\alpha z|^2/|z-\alpha|^2\) gives the cosh quotient of v956 (5), with \(y+\lambda\) in the numerator.
This gives the correction \(-G_C\) for each polynomial.

For v956 (6) put \(x=D(t,\phi)\).
At \(\lambda\le4S+1\) the difference of numerator and denominator is \(2\sinh(sv)\sinh\lambda=O_S(s\lambda)\).
If \(x\ge s\) or \(\lambda\notin[s/2,4s]\), the denominator controls \(s^2+x^2\).
Otherwise \(s\lambda/(s^2+x^2)\ge1/4\), and integrating \(\log(1+C_S/(v-\lambda/s)^2)\) costs a bounded integral on translating into \([-3,2]\), including endpoint hits.
For \(\lambda>4S+1\) the derivative of \(\log(\cosh u-\cos x)\) is bounded on \(u\ge1\), and \(\lambda/(s^2+x^2)\ge(4S+1)/(S^2+\pi^2)\).
This proves the required \(O_S(s\lambda/(s^2+x^2))\) per root in all cases.
Summing costs only the indicated weighted masses, regardless of multiplicities or separations.

On the boundary \(|PB-QA|\le2|QB|\exp(|L|+|V|)\) almost everywhere.
For a nonzero difference the Poisson upper bound applies to \((PB-QA)/X^q\), since further factors of \(X\) contribute only nonpositive terms inside and a scalar adds the same logarithm on both sides.
Restoring \(X^q\) costs \(-qy\).
Subtracting both denominator logarithms cancels \(U_{L_Q}+U_{L_B}\) and leaves \(+G_Q+G_B\) in (11).
This counts even coincident poles and zeros occurring before cancellation.
If \(PB=QA\) the upper estimate holds directly with left side \(-\infty\).

Suppose (12) fails at fixed \(\delta,\epsilon,\theta\) and take \(T=j,\ \eta_0=1/j\).
Write \(W=ds\) at each violating angle, so \(W\to\infty\).
The sum \(E_v=\sum_{C=P,Q,A,B}G_C(t,sv)+U_{|V|}(t,sv)\) has
\[
   \frac1W\int_1^2 E_v\,dv
       \le C_S J_{\lambda_*}(t,s)/d\longrightarrow0 .
\]
The finite sets of exact zero or pole radii for each datum have measure zero even as their counts vary.
The further exceptional set \(\{E_v>\delta W/8\}\) has length tending to zero by the integral bound.
On the remaining radii one has
\[
  \big|\log|R(z)|\big|\le\delta W/8,\qquad
  \log|Z(z)-R(z)|\le\log2-3\delta W/4 .
\]
Indeed \(qsv\ge\delta W\) and (8) controls the boundary term.
Eventually \(|Z/R-1|\le e^{-\delta W/4}\) there.
Consequently \(\log|Z/R|\) tends uniformly to zero on the retained sets.
Since \(\big|U_L-\log|Z/R|\big|\le E_v\) there by (11), \(U_L(t,sv)/W\to0\) in measure on the full interval.

Only the Poisson integral of the signed boundary function is continued.
For complex \(v\) with \(\Re v\ge a>0,\ |v|\le D_0\), the factors \(1-e^{-sv\pm ix}\) in v956 each have modulus at least \(1-e^{-sa}\gg_{a,S}s\).
When \(|x|\ge2D_0s\), both angular distances to zero after the shift by \(-s\Im v\) are at least \(|x|/2\) modulo \(2\pi\).
Squaring and using \(e^{-s\Re v}\ge e^{-SD_0}\) then gives a lower bound proportional to \(|x|\) for each modulus.
The numerator is \(O_{S,D_0}(s)\), giving the asserted kernel bound on compact subsets.
For each datum the geometric series gives holomorphy there, while the normalized integral is bounded uniformly by \(C_{a,D_0,S}J_\gamma(t,s)/d\le C_{a,D_0,S}\tau\).
The closed disk centered at \(3/2\) of radius \(3/2-\epsilon/2\) lies in \(\Re v\ge\epsilon/2\).
Cauchy bounds and diagonal extraction give uniform convergence on a smaller closed disk containing \([1,2]\) and \(\epsilon\) in its interior.
The continuous limit must vanish on the segment by convergence in measure, hence throughout the open disk by its Taylor expansion.
Its value at \(\epsilon\) contradicts \(|U_L(t,\epsilon s)|/W>\theta\).
This proves (12) with no uniformity needed as \(\epsilon\downarrow0\).

### Absorption and the arithmetic conclusion

In fact \(\lambda_*(\mathbb T)=M+2k\) by the maximum identity.
The compact kernel estimate at \(v=\epsilon\) gives the crude bound \(C_{\delta,\epsilon}ds\) at all angles.
Its integral over \(ds<T\) costs at most \(C_{\delta,\epsilon}T\).
On \(J_{\lambda_*}(t,s)>\eta_0d\) one has \(s\le b_{\eta_0d}(t;\lambda_*)\), so (6) costs at most \(C_{\delta,\epsilon}(M+2k)/\eta_0\).
Overlap of the two regions is harmless.
On their complement (12) costs at most \(\theta(1+C\tau^{-1}(h+k))\) by (7).
After (10), choose first \(\epsilon\) with \(C_\delta\sqrt\epsilon\le1/2\) in its allowed range and then \(\theta\) with \(C\theta/\tau\le1/2\).
Only terms involving \(1,M,k\) depend on the resulting \(T,\eta_0\), so no rates for those two constants are required.
Keeping the \(k\) term on the right, the total coefficient of \(h\) there is at most one against two in \(2h-M\).
This gives (1) with dependence on \(\delta\) alone.

For integral inputs the constant terms give primitivity.
The content step of Gauss's lemma follows here by reducing modulo each prime, since the product of two nonzero polynomials over the prime field is nonzero.
Choose primitive integral representatives of the rational gcd and the two cofactors.
Each product of the gcd with a cofactor is primitive, so its rational multiplier giving \(P\) or \(Q\) must be a sign.
Their constant terms are therefore units, and the signs can be chosen to give constant term one throughout.
The residual pair is coprime over the rationals, hence over the complex numbers by the polynomial Bézout identity.
Its Sylvester determinant at the actual degrees is a nonzero integer, including value one for two normalized constants.
The gcd \(D\) is invertible modulo \(X^q\), so the same \(q,d,A,B\) work for the residual pair with \(b=0\).
Adding back \(m(D)\) in \(h\) and \(2m(D)\) in \(M\) proves the stated integral extension.

Let \(\delta'=\min(\delta,1)\) and use the constant of this extension.
For \(M\le1,\ k\le K\) one may take \(H=2C_{\delta'}(2+\max(K,0))\) as a fixed bound for \(\|L\|_1\).
C147 v198 (1) applies to the original normalized integer pair, allowing common factors, unequal degrees and any number of roots off the circle.
Taking \(\eta=\min(1,\delta_{\mathrm{v198}}(H))\) preserves the strict hypothesis and \(J=C_{\mathrm{v198}}(H)\) bounds the sum of absolute exponents.
An integer sequence with this bound has finite support.
Clearing the two finite binomial products leaves only roots of unity on their side, so every noncyclotomic irreducible cancels with its full multiplicity in \(P/Q\).
For \(A=B=1\) the divisibility hypothesis is exactly equality of coefficients through index \(q-1\).
For the last assertion the infima are nonnegative and finite by exact representation.
A bounded subsequence would allow choices of height at most the corresponding infimum plus one, giving one fixed \(K\) and eventually \(M<\eta\), contrary to an uncancelled factor.
This supplies a necessary divergence on such sequences and leaves the unrestricted Lehmer objective open.

### Input evidence and limits

I compared the selected decisions and the applicable parts of R2163 and R2164 for v956, R1628 for C917 v87 and R1162 for the single-factor calculation in C917 v5 used by v956 and C147 v198.
The earlier v956 findings concern the working text before the introductory clarifications recorded in its decision.
I checked the actual radius, reflection, kernel and continuation passages directly.
The one-sided polynomial conclusion of v956 does not itself give the two-sided transfer in v961.
The additive loss discussed in R1628 concerns a length estimate outside the root evaluation used here.

For the comparison theorem I checked the v198 statement, reduction and proof interfaces against its decision and R1472.
The bounded analytic pair has common constant at least \(e^{-(1+H)/2}\) once the total measure is at most one.
The coefficient induction fixes each rank before passing to the ordered limit, and the regularized denominator removal is for a fixed finite prefix.
In the first-block estimate the convolution error tends to zero with the rank and scale fixed, since \(\|D-1\|_2^2=e^{2\mu_i}-1\) in that notation.
Möbius inversion removes every unoccupied coefficient through that prefix, so later complex coefficients do not change the ranks.
The tail after deleting the first \(s-1\) factors starts at scale one, has bounded absolute exponent sum on each bounded scale interval by (6) there, and admits damping for every positive parameter.
The mean-zero logarithm and the lower bound for the denominator constant give bounded variation for the limiting measure.
I rely on the established comparison theorem and R1472's coverage of the v197 finite-product bound and the finite-support argument for the recovered symmetric integer array.
I did not re-audit the full earlier lattice argument or the separate applications to powers.

I found no unresolved source issue affecting these uses.
I accepted Hay59, TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2), from the inspected source unit, including its warning about the electronic Theorem 1 display.
The normalized polynomials are analytic across the closed disk and nonzero at its center, with circle zeros contributing zero to the sum.
Den09 supplies the same probability and natural logarithm convention in v87.
For the v198 interface I checked JKS24, arXiv:2303.10919v2, Theorem 1.1(i), pp. 3–4, at the recorded statement and application depth.
Its ordered weights \(1/(26(j+1))\) allow arbitrary complex coefficients and integer frequencies give exactly the period mean.
I used the cited source inspections without a new audit of the originals or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | Introduction and (1)–(2), all normalizations, degree bounds, agreement order and qualitative constants. |
| [Finding](#finding) | [C345 v961 common norm](../../claims/Yin_C_G0345_v961.md#energy) | Pairing, signs, exact degrees, resultant, limit and the area estimate in (3)–(5). |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | Trivial cases, Lipschitz envelope, crossing thresholds, kernel constants and (6)–(8). |
| [Finding](#finding) | [C345 v961 boundary transfer](../../claims/Yin_C_G0345_v961.md#transfer) | Variable kernel mass, sign of the nonnegative defect, negative parts and uniformity in (9)–(10). |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#comparison) | Interior zeros, both poles, arbitrary approximant degrees, exceptional radii, continuation and (11)–(12). |
| [Finding](#finding) | [C345 v961 absorption](../../claims/Yin_C_G0345_v961.md#absorption) | Three regions, order of parameter choices and removal of the unknown height. |
| [Finding](#finding) | [C345 v961 integral pairs](../../claims/Yin_C_G0345_v961.md#integer) | Primitive reduction, common factors, threshold, exponents, multiplicities and divergence of infima. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with multiplicities, integrable circle zeros and the real log modulus. |
| [Finding](#finding) | [C345 v956 statement](../../claims/Yin_C_G0345_v956.md#statement) | Normalization and scope of the polynomial comparison cited in the introduction. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | Equations (3)–(4) for arbitrary finite positive measures, including atoms. |
| [Finding](#finding) | [C345 v956 radial estimates](../../claims/Yin_C_G0345_v956.md#radial) | Equations (5)–(7), the general polynomial upper bound, radial singularities and loss per root. |
| [Finding](#finding) | [C345 v956 real kernel](../../claims/Yin_C_G0345_v956.md#scale) | Absolute kernel estimate before (9) for the radial interval from one to two. |
| [Finding](#finding) | [C345 v956 continuation](../../claims/Yin_C_G0345_v956.md#propagation) | Complex kernel and diagonal argument following (12), applied to the signed logarithm. |
| [Finding](#finding) | [C345 v956 decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | Selection and coverage of the specific analytical inputs. |
| [Finding](#finding) | [C917 v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | Reciprocal bases, reflected scalar and boundary moduli. |
| [Finding](#finding) | [C917 v87 entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | One weight on each side, actual degrees and constant convention. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Equation (3) with both Fourier signs and the cross resultant. |
| [Finding](#finding) | [C917 v87 pairing](../../claims/Yin_C_G0917_v87.md#smooth) | Real symmetric Fourier pairing and analytic smoothing assumptions only. |
| [Finding](#finding) | [C917 v87 root evaluation](../../claims/Yin_C_G0917_v87.md#arithmetic) | Equations (9)–(11), conjugation, two damping factors, cancellation and lower semicontinuity. |
| [Finding](#finding) | [C917 v87 decision](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | Selected proof for the energy and root evaluation portions. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic normalization used in C917 v87. |
| [Finding](#finding) | [C917 v5 factors](../../claims/Yin_C_G0917_v5.md#coefficient) | Single-factor reflection, boundary Fourier coefficients and the germ derivative identity used in the inputs. |
| [Finding](#finding) | [C917 v5 decision](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient) | Selection of the proof containing the single-factor calculation. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | Equation (1) for the original pair at one fixed norm bound, formal reduction and total exponent bound. |
| [Finding](#finding) | [C147 v198 analytic pair](../../claims/Yin_C_G0147_v198.md#pair) | Constant term, fixed-rank induction, prefix identity and denominator removal. |
| [Finding](#finding) | [C147 v198 fixed scales](../../claims/Yin_C_G0147_v198.md#block) | Reflected derivative, cutoff error, inversion and ranks in (3)–(5). |
| [Finding](#finding) | [C147 v198 damped tail](../../claims/Yin_C_G0147_v198.md#damping) | Growth, local finiteness, Jensen and the divisor measure supplied to the earlier lattice argument. |
| [Finding](#finding) | [C147 v198 decision](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | Selection of (1), its proof and existing independent evidence. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), rank weights, later coefficients and the period average in C147 v198. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | Earlier v956 coverage of the radius, radial estimates, scale and continuation. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | Earlier v956 checks of concentration, poles, kernel bounds and compactness. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Earlier v87 coverage of the reflected entries, actual-degree resultant and (9)–(11). |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Earlier C917 v5 coverage of the single-factor boundary identity. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Earlier C147 v198 review of (1), the bounded pair, ranks, damping and applicability of the v197 arguments. |
