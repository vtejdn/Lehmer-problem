---
author: Yin
---

# Independent review of the sharp primitive rational pullback bound

<a id="finding"></a>
## Finding on the whole theorem

**I recommend acceptance of [C0345 v919](../../claims/Yin_C_G0345_v919.md#statement) at its stated scope.**
I found no mathematical gap in (1)–(12), the signed powers, the factor and padding statements or attainment.
Fix \(M>0\) and a monic irreducible \(P\in\mathbb Z[X]\) of degree \(d\ge2\) with \(P(0)=\pm1\) and \(m(P)\le M\).
Writing \(B_M=1+M\), I obtain for every nonconstant \(R\in\mathbb Q(z)\) outside the signed powers
\[
 \frac{m(T_0)}d\ge\log\theta-125000 B_M^2 d^{-1/4}\log(2d).
\]
Here \(\theta>1\) solves \(\theta^3-\theta-1=0\), and the numerical allowance is conservative.
Sharpness concerns the limiting constant, with the source degree in the denominator.
The estimate gives no general lower bound of this size for a chosen irreducible factor.

At 2026-12-13T02:43 UTC I reviewed the fixed working file for Yin, the human record author, as a separate Codex agent outside proof development and repair.
The input was the entire 20,208-byte file through “Arithmetic scope”, SHA-256 `85D9AB883E2750790A9121B3E6B533FAAA1DD35CBF23DCA944EF3B514BC29019`.
I received the fixed input and scope without proposer discussion or defenses.
I formed my findings from the candidate, the actual dependency arguments and the cited source passages before consulting the earlier project proof reviews listed below.
I then also checked the supplementary Milne and Bell references.
This is a mathematical review without proof-assistant verification, adoption or a Task decision.

### Maps, normalization and content

Write \(n=\max(\deg U,\deg V)\ge1\).
Removing a common polynomial, clearing denominators and dividing the joint content gives the required pair.
Cross multiplication and coprimality leave only a rational scalar, whose denominator and then numerator have absolute value one by the two joint gcd conditions.
The constant vector is nonzero by coprimality and the degree-\(n\) vector by definition.
Neither can be annihilated by \((1,-\alpha_i)\) since \(d\ge2\) and \(P\) is irreducible.
Thus every fiber has degree \(n\), with nonzero constant, and \(T\) is integral of degree \(dn\).
None of these \(d\) fibers meets \(z=\infty\) or a pole.
Division by the locally nonzero \(V\) preserves the multiplicities, and distinct fibers cannot share a zero.
Changing the common sign multiplies \(T\) by \((-1)^d\).
For \(j>0\) the two orientations give, up to sign, \(P(\pm z^j)\) and \(z^{dj}P(\pm z^{-j})\).
Both have a unit endpoint and hence content one, and both circle maps preserve probability arclength in the sense of pushforward.
This proves the exact exceptional value.

A first nonparallel coefficient vector exists since the map is nonconstant.
Fix one place over each \(\ell\) on the full splitting field, scaling its additive valuation to give \(\ell\) value one.
Monicity gives \(t_{\ell i}\ge0\).
Dividing each \(P_i\) by a coefficient of minimal valuation leaves a polynomial over the valuation ring with nonzero reduction.
The product of reductions is nonzero even when some coincide.
Thus the minimum for \(T\) is \(\sum_i t_{\ell i}=v_\ell(c)\), since the minimum on rational integer coefficients is the valuation of their gcd.
Eliminating \(\alpha_i\) with \(V_b,V_0\) gives the upper bound \(v_\ell(\Delta)\) for each minimum.
If any minimum is positive, joint primitivity forces a unit among the \(V_j\), since otherwise all \(U_j\) also reduce to zero.
Subtraction at this one index bounds every \(v_\ell(\alpha_i-\alpha_h)\) from below by the smaller depth.

Integration of \(n_\ell(n_\ell-1)\) counts the minimum depth once for each ordered unequal pair.
The valuation of the monic discriminant counts the corresponding difference valuations with precisely this ordering.
No residue degree or count of places multiplies this sum.
Real intervals retain fractional depths.
For instance \(P=X^2+1,\ U=1+2z,\ V=1\) gives both depths \(1/2\) at \(2\) since \((1\pm i)^2=\pm2i\), and indeed \(c=2\).
Only primes dividing \(\Delta\) contribute to \(\log c\), and the weighted interval lengths sum to \(\log|\Delta|\).
Integrating \(n_\ell\le1+\sqrt{n_\ell(n_\ell-1)}\) with weights \(\log\ell\) and applying Cauchy–Schwarz gives (2) with coefficient one in each term, even for empty intervals when \(|\Delta|=1\).
No measure bound or exclusion of signed powers entered.

### The two orders and the finite test

The maximum of the two log moduli is subharmonic and is continuous since the rows have no common zero.
Its circular means increase weakly with radius, giving \(0\le\log L(0)\le H(s)\le H(0)<\infty\) for each pair.
In Jensen's formula a first term \(a z^h\) contributes \(\log|a|+h\log r\), after removing \(z^h\).
Applied to \(U_0V-V_0U\) this gives \(\log|\Delta|-bs\le\log(2L(0))+H(s)\).
The squared Vandermonde row estimate gives \(\log|\operatorname{disc}P|\le d\log d+2(d-1)M\).
Put \(\ell_d=\log(2d)\) and \(\tau=d^{-1/4}\).
For \(0<s\le1/J\), we have \(bs\le1\), so \(\log|\Delta|\le2(1+H(s))\) and the discriminant logarithm is at most \(2B_Md\ell_d\).
Hence (2) gives (5) and in particular
\[
 \frac{\log c}{d}\le
 \frac{2(1+H(s))}{d}+2\sqrt{\frac{B_M(1+H(s))\ell_d}{d}}
 \le 6B_M\tau(1+H(s)).
\]
Here \(\ell_d\le2d^{1/4}\) by maximizing \(\log(2x)x^{-1/4}\).

I checked the [finite test](../../claims/Yin_C_G0345_v903.md#finite) through \(2k\) independently of the residue-class hypotheses there.
If both multiplication norms are below \(\theta\), take a common strict upper bound \(N\in(1,\theta)\), divide both series by \(N\) and write \(p=1/N,\ B_0=1-p^2\).
For either scaled coefficient list \(e\) and \(1\le i\le2k\), the two-coordinate test with \(\beta=\operatorname{sgn}(e_i)/p\) gives \(|e_i|<B_0\) for nonzero \(e_i\), with the inequality immediate if \(e_i=0\).
The three-coordinate test with coefficients \(\sigma/p,\ \sigma e_i/((\eta-p)p),\ 1\) at \(0,i,2i\) gives
\[
 \left|\sigma p^2+e_i^2/(\eta-p)+e_{2i}\right|\le1
 \qquad(\sigma,\eta=\pm1).
\]
Using both signs gives exactly v903 (2) for \(1\le i\le k\).
Since \(\theta<4/3\) and \(|a_k|p=|c_k-d_k|<2B_0\) in the notation of v903, we have \(3/4<p<(\sqrt{17}-1)/4\).
The integer \(a_k\) has modulus one and the scaled coefficients \(c_k,d_k\) have opposite signs since \(B_0<p\).
The next nonzero quotient coefficient through \(2k\), if present, has modulus one by \(|a_l|p\le |c_l|+|d_l|+|d_{l-k}|<3B_0<2p\).

If its index \(l<2k\), inversion negates the two coefficients and allows \(a_k=1\).
With \(q=l-k\) the four retained coordinates are distinct, and the sums at \(k,l\) in the two tests are \(-p,\ a_l p-c_q+\gamma p+2\beta p\) in v903 notation.
This uses agreement below \(k\) even if \(q=k-q\).
After averaging and the sign changes, put \(x=-a_l c_q\) and \(t=p^2,\ D_0=4t^2-9t+4,\ A_1=5-8t\).
Both denominators are positive by the strict bound on \(p\).
Maximization in \(\beta\) leaves \((p+x-\gamma p)^2/(4(1-t))\) from the last square and its penalty.
The remaining quadratic coefficient in \(\gamma\) is \(-D_0/(4(1-t))\).
Maximizing and completing the square gives
\[
 5t/4+t/A_1+(A_1/D_0)(x+p(1-2t)/A_1)^2\le2.
\]
This requires \(40N^4-93N^2+40\ge0\).
The quartic increases on the permitted interval and at \(\theta\) equals \(\theta^2(40\theta-53)<0\), since the defining cubic at \(53/40\) is \(77/64000>0\).

Otherwise both \(a_{2k}\) and \(1-a_{2k}\) have modulus at most one by testing both quotient orders.
Take the order with \(a_{2k}=0\), also covering \(k=1\) and a missing next term.
For \(u_0=|c_k|,\ v_0=|d_k|\) we have \(u_0+v_0=p\) and \(c_{2k}-d_{2k}=-v_0\).
The three-coordinate inequalities give
\[
 p-B_0\le v_0\le2B_0-u_0^2/(1+p)-(p-u_0)^2/(1-p).
\]
The right side increases up to \(B_0<(p+p^2)/2\).
At \(B_0\) its excess over \(p-B_0\), multiplied by \(1-p\), is \(1-p^2-p^3<0\).
Thus the finite test needs neither integrality of a norm nor information past \(2k\).

A constant of modulus at least two gives \(H(s)\ge\log2\).
For a row vanishing initially with first coefficient of modulus at least two, its order is \(b\) and its mean gives \(\log2-bs\).
With two unit constants the separately sign-normalized quotient first differs at \(b\).
In the remaining case \(B\) has order \(b\) and \(B/(u z^b A)\) is integral as a series since \(A(0)=1\) and \(u=\pm1\).
An identically constant quotient would give a signed power in either orientation.
This gives a finite \(k\) and \(J=b+k\), possibly larger than \(n\).
All row changes preserve \(L\) and \(|W|\) and leave the original fibers in the argument.

For real dilates the even continuous boundary function \(\log L(rz)\) gives a zero-free exponential of its analytic Poisson integral with real coefficients and value \(e^{H(s)}\) at zero.
The log modulus of this exponential majorizes each row logarithm by subharmonicity.
The resulting disk bounds survive division of the second quotient in (3) by \(u z^b\) by the maximum principle on circles tending to one.
Parseval on products with test polynomials bounds the truncated operators after constant normalization by \(e^{H(s)}r^{-b}\), or \(e^{H(s)}\) for two units.
Conjugation by \(\operatorname{diag}(r^{-j})_{0\le j\le2k}\) costs at most \(r^{-2k}\) and undoes the dilation of the quotient after the common denominator cancels.
Thus \(H(s)+(b+2k)s\ge\log\theta\) in (3), and \(H(s)+2bs\ge\log\theta\) for two units with \(k=b\).
This proves (4) including \(s=0\).

### Phases, omission and separated partners

The unit endpoints give \(\sum x_i^+=\sum(-x_i)^+=m(P)\).
In particular \(|x_i|\le M\).
For two interior points the squared disk inequality has difference \((1-|v_i|^2)(1-|v_j|^2)\ge0\).
Reflecting both exterior points costs their two moduli, and a mixed pair gives equality after removing the exterior modulus.
Smoothing the resulting \(|1-\bar v_i v_j|\) costs at most \(\rho^{-1}\) by the squared identity in the sharpness argument with \(\lambda=\rho^2\).
Expansion is absolutely convergent at this radius.
Summing the ordered distinct pairs and then adding the diagonal gives the left side of (6) at most
\[
 2(d-1)m(P)-\log|\operatorname{disc}P|+d-1+
 d\log\frac1{1-e^{-2/d}}\le2B_Md\ell_d.
\]
Here \(1-e^{-2/d}\ge1/d\) and the discriminant is a nonzero integer.
This checks v113 (4) without any assumption on a trace output.

For \(d\ge4\), \((\lambda/\rho)^2\le e^{-\epsilon}\), so the second squared norm in the logarithmic Cauchy–Schwarz estimate is at most \(\log(2/\epsilon)\le\ell_d\).
The reflected sum in (7) costs at most \(2B_M\sqrt d\,\ell_d\).
Replacement at frequency \(j\) costs at most \(2Mj\) before the logarithmic weight, hence at most \(2M/\epsilon\) in all.
The phase sum costs at most \(4B_M\sqrt d\,\ell_d\) for the entire closed disk of \(w\).
For \(d=2,3\) the bounds \(\epsilon\le|1-\lambda w v_i|,|1-\lambda w u_i|\le2\) suffice.

For the periodic tent of half-width \(0<h\le1\), the mean is \(h/(2\pi)\) and the other Fourier coefficients are \((1-\cos(jh))/(\pi h j^2)\).
Using \(\min(h,1/(hj^2))\) and splitting at \(\lfloor1/h\rfloor\) gives \(\sum_{j\ge1}j|\widehat\psi_h(j)|^2\le3\).
Through \(d\) we have \(\rho^{-j}\le e\).
Cauchy–Schwarz on both frequency signs, the replacement above and the tail \(2d\sum_{j>d}1/(hj^2)\le2/h\) bound the error from \(dh/(2\pi)\) by
\[
 14\sqrt{B_M d\ell_d}+10 B_M\ell_d/h.
\]
This verifies the uniform two-sided use of v108 (4), whose angular argument includes nonreciprocal and torsion sources and counts repeated directions.

For definiteness take \(\tau\le1/(10000B_M)\) in the following large-degree estimates.
At most \(2M\sqrt d\) indices fail the radial test.
If \(c_i<\tau\), then \(w\ne0\) and replacing \(\lambda w\) by \(w/|w|\) costs less than \(\tau\).
A chord shorter than \(2\tau\) has angular length less than \(\pi\tau\).
The tent with \(h=2\pi\tau\le1\) thus counts each such index with weight at least \(1/2\).
The total omitted count is at most \(60B_Md^{3/4}\) by the preceding error bound and \(\ell_d\le2\sqrt d\).
At \(h=1/4\) the error plus radial deletions is at most \(103 B_Md^{3/4}<d/(16\pi)\).
The antipodal tent therefore has positive remaining mass for each \(i\).
Projection gives separation at least \(e^{-\epsilon}\cos(1/4)>1/2\), with partners chosen independently of \(z\).

After replacing \(\alpha_i\) by \(u_i\), the normalized distance is \(|1-wu_i|\) in either chart, using \(|U/V-u_i|=|1-\overline{U/V}u_i|\) in the second.
The radial change costs at most \(2\epsilon\) and smoothing costs at most \(\epsilon\).
For retained indices \(c_i\ge\tau\), so this loses at most \(6\tau\) in the logarithm.
Subtracting the omitted \(\log c_i\) costs at most \(\log2\) apiece regardless of their lower tails.
Together with (7) and \(\ell_d\le2d^{1/4}\) this proves (8) with \(80B_M\), pointwise even though the retained set varies.

### Unequal initial values and the annulus

A common \(r_0\) exists since the forbidden radii are finite.
The integer \(T(0)\ne0\) gives \(\sum h_i\ge0\), while Jensen and \(|P_i|\le(1+e^M)L\) give \(h_i\le m_{r_0}(P_i)\le B_*\).
Each deficit \(B_*-h_i\) is nonnegative and their sum is at most \(dB_*\).
For \(F=P_i/P_j\) the identity \(|a-b|=2\max(a,b)-a-b\) on the two log moduli bounds the boundary absolute log integral by \(2B_*-h_i-h_j\).
The same bound for the combined zero and pole sum follows from the two individual Jensen differences, with cancellation only decreasing the sum.
Both quantities are therefore at most \(2dB_*\), with no separate lower bound assumed for any one constant.

Put \(x=r/r_0\).
Then \(s/6\le-\log x\le3s/4,\ x>1/3,\ 1-x\ge s/12,\ |I_s|\ge s/6\), and the \(x\)-interval has length at most \(s\).
The Euler derivative commutes with dilation.
Dividing out zero factors and inserting pole factors of modulus one on the circle leaves an analytic nonvanishing function near the closed disk with the same boundary log modulus.
The absolute angular integral of the differentiated analytic Poisson kernel is \(2x/(1-x^2)\le6/s\).
This costs at most \(12dB_*/s\).

For a zero or pole of scaled modulus \(p=|a|/r_0\), the absolute Euler logarithmic derivative is
\[
 \frac{x(1-p^2)}{|xe^{it}-p|\,|1-pxe^{it}|}
\]
after rotation.
For \(p<1/4\) the inverse distance product is at most \(16\).
Otherwise both squared distances contain \(4xp\sin^2(t/2)\ge t^2/36\) for \(|t|\le\pi\).
The region \(|t|\ge s\) costs at most \(36/(\pi s)\) for the inverse product.
For \(|t|<s\) it is bounded by \(72/(s\sqrt{(x-p)^2+t^2})\).
The inverse square root integrates in \(dx\,dt\) to at most \((2\pi+2)s\), using a disk of radius \(s\) and bounding the remaining area by \(2s^2\).
With \(dr=r_0\,dx\) and the divisor \(2\pi|I_s|\) the two regions together cost less than \(600/s\).
The numerator is at most \(2(1-p)\le2\log(1/p)\).
Thus each ratio costs at most \(2500dB_*/s\) on average, counting all multiplicities.
An individual angular integral of the absolute derivative can diverge at a zero radius.
The joint integral is finite and the angular logarithms there are integrable.

The maximum \(K\) is bounded by the sum of the absolute values of the \(d\) chosen differences.
Concavity now gives (9) with \(C_M=2500 B_M\), using \(B_*\le B_M(1+H_*)\).
In particular, for \(Q_s=\ell_d+\log(1/(Js))+H_*\),
\[
 \operatorname{avg}_{I_s}D\le\log(2501B_M)+2\log d+\log(1/(Js))+H_*
 \le10B_M Q_s.
\]

### Restoring the distances and iterating

Cross multiplication in the derivative difference gives \((\alpha_j-\alpha_i)W\).
Thus \(C_W=2(1+e^M)^2\) works for both pointwise inequalities, with \(a=\log C_W\le3B_M\).
Replacing \(K\) by \(J+K\) gives \(\Lambda\ge0\) and a lower bound \(-\Lambda\) for each omitted log distance.
Before \(b\) all coefficient vectors are parallel to the constant vector.
Consequently \(W\) starts with \(b\Delta z^b\) and is nonzero.
When \(J=b\), Jensen gives \(\log J-m_r(W)\le1\) on the entire annulus.

In (3), \(W_{A,B}=A^2\partial(B/A)=\pm W\), giving the discrepancy \((J/b)a_k\) at degree \(k\) in \(G/A^2\).
I checked the centered inequality for \(Y/X=1+v z^k+\cdots\) with both constants one.
For each polynomial \(T=X,Y\) write \(T=B_T O_T\) as in C0917 v5 by reflecting the reciprocal root parameters of modulus greater than one.
Then \(B_T(0)=1\) and \(|B_T|=e^{m(T)}\) on the circle.
Set \(S=m(X)+m(Y),\ \mathcal B=B_XB_Y,\ h=\log(O_Y/O_X)\) with \(h(0)=0\).
The coefficient at \(k\) of
\[
 \mathcal B\partial\log(Y/X)=B_X\partial B_Y-B_Y\partial B_X+\mathcal B\partial h
\]
divided by \(k\) is \(v\).
The first two terms together contribute at most \(e^S\) by the weights \(1-2j/k\) for \(0\le j\le k\), Cauchy–Schwarz and Parseval.
The last term contributes
\[
 2\int e^{-ikt}\sum_{j=0}^{k-1}(1-j/k)[z^j]\mathcal B\, e^{ijt}
       \big(\log|Y/X|-w\big)\,d\nu .
\]
Indeed the positive Fourier coefficients of the log modulus are half the analytic coefficients of \(h\), including circle roots by the square-summable logarithm series.
Only positive indices \(k-j\) occur, so every real center \(w\) works.
The polynomial sum has supremum at most \(e^S\) by convolution with \(k^{-1}|\sum_{j=0}^{k-1}e^{ijt}|^2\), nonnegative of mass one.
This proves the factor \(1+2\|\log|Y/X|-w\|_1\) multiplying \(e^S\) without matching roots or requiring equal degrees.

Take \(X=A(rz)^2,\ Y=G(rz)\).
Now \(v=(J/b)a_k r^k,\ m(Y)=m_r(W)-\log b-b\log r\).
Subtracting \(\log J-\log b-b\log r\) gives exactly \(Z\), and multiplication by \(br^b\) gives \(J|a_k|r^J\) on the left.
In particular no \(\log(J/b)\) is lost.
Write \(E=\log J-m_r(W)\).
We have \(0\le m_r(A)\le H_r,\ \int Z\,d\nu=-E-2m_r(A)\) and \(\int Z_+\,d\nu\le a+2(H_r-m_r(A))+D(r)\) by the bound on \(W\).
Consequently
\[
 \|Z\|_1\le E+2a+4H_r-2m_r(A)+2D(r).
\]
For \(E>0\), use \(r^J\ge e^{-1}\), \(|a_k|\ge1\) and \(\log(1+2E)\le1+E/2\) in the coefficient bound.
It follows that \(E_+\le4+8a+20H_r+8D(r)\), including the other cases automatically.
Thus (10)–(11) hold with
\[
 \int\Lambda(rz)\,d\nu=a+2H_r+D(r)+E\le32(B_M+H_r+D(r)).
\]

All pointwise exceptions are null sets on each circle.
The last bound averages to at most \(384 B_M Q_s\) since \(H(s)\le H_r\le H_*\).
Jensen gives \(m_r(T)\le m(T_0)+\log c\).
After division by \(d\), (5), (8) and the omitted count give (12) with \(\delta_d=25000B_M^2\tau\), since \(6+80+60\cdot384<25000\).
If \(\delta_d\le1/2\), the preceding large-degree restriction holds.
At \(s/4^j\) the explicit logarithm increases by \(j\log4\).
The tail \(\delta_d^j H(0)\) vanishes for each fixed input before any variation of the map.
Summing gives the displayed inequality following (12), including \(\delta_d\log4/(1-\delta_d)\) inside the parentheses.
At \(s=1/(dJ)\) the loss from \(\log\theta\) is at most \(2/d+4\delta_d\ell_d\) by (4).
For \(\delta_d>1/2\) the error stated in this finding already exceeds \(\log\theta\), and \(m(T_0)\ge0\) by integrality.
This covers every \(d\ge2\) uniformly without imposing a common bound on \(H(0)\).

### Attainment and arithmetic limits

For the proposed cubic pair, \(U+V=-z(z+1)\) and \(U(0)=U(-1)=-1\), proving coprimality.
Both rows are primitive, \(b=1,\ \Delta=1,\ c=1\), and the finite nonzero value at zero excludes both orientations of a nonconstant signed power.
The local maximum \(2/(3\sqrt3)-1<0\) gives one real root \(\theta>1\).
The conjugate pair has modulus \(\theta^{-1/2}\) since the product is one.
Neither row vanishes on the circle and reversal gives equal moduli there, so \(m(V)=m(U)=\log\theta\).

For \(|w|=1\), reflection of exterior roots contributes exactly \(m(P)\) to the logarithm.
The squared smoothing identity costs \(-\tfrac12\log\lambda\) per root in an upper bound.
For \(d\ge4\), \(-d\log\lambda/2\le\sqrt d\), so (7) gives \(\log|P(w)|\le4B_M\sqrt d\,\ell_d\).
For \(d=2,3\) use \(m(P)+d\log2\) instead.
The bound allows zeros of \(P\), and after composition integrability follows from the nonzero polynomial \(T\) and the nonvanishing of \(V\) on the circle.
Integration at \(w=U/V\) and (1) give \(m(T_0)/d\to\log\theta\) for this same map along every admissible sequence with \(d\to\infty\).
For odd primes \(p\), \(\Phi_p\) has degree \(p-1\), constant one and logarithmic measure zero.
Its translate by one reduces to \(X^{p-1}\) modulo \(p\) and has constant \(p\), excluding a nontrivial monic integral factorization.
Thus attainment is nonvacuous for every \(M>0\).

The denominator warning has concrete force.
For odd \(N>4d^{2d}\) consider the rational monic polynomial \((X-1)^d+2X/N\).
After clearing and translating, \(NX^d+2X+2\) is primitive and irreducible since both factors of a nontrivial integral factorization would have even constant by reduction modulo two.
The equation \(|\alpha-1|^d=2|\alpha|/N\) first forces \(|\alpha-1|<1\), then \(|\alpha-1|<d^{-2}\).
Thus the archimedean logarithmic measure is at most \(1/d\), yet the discriminant has modulus below one and the first reflected power sum has modulus \(d-O(1/d)\), violating (6) asymptotically.
For \(R=1+z\) the full polynomial has constant \(2/N\) and fails integrality.
This tests the missing premises of (2) and (9) without asserting failure of a derivative estimate under its own hypotheses.

Homogenizing a product uses the sum of the degrees and multiplies the pullbacks.
No factor pulls back identically to zero for a nonconstant map.
The same valuation calculation gives multiplicativity of contents, even if a cyclotomic factor loses degree or has a zero at the origin after substitution.
Thus the irreducible unit factor retains its own degree in (1), and the other primitive factors have nonnegative measure.
Additivity gives the complement assertion after subtracting \(o(d)\).
The comparison with [v124](../../claims/Yin_C_G0345_v124.md#statement) concerns its interlacing inverse and different source conditions.
The [C0917 v41 application](../../claims/Yin_C_G0917_v41.md#applications) needs an upper bound on optimized differences of powered polynomials.
This proof gives no such comparison or resolution of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and prior coverage

The proof inputs are supported at the scopes used.
I inspected the cited local editions and the corresponding source units.
Den09, arXiv:0905.0604v1, §1, pp. 1–2, supplies the Haar integral.
The normalized-height sentence on p. 1 is unused.
I accept Hay59, TIFR electronic text, Part I §1.2, pp. 1–4, specifically the centered corollary (1.2) on p. 4.
The malformed general display on pp. 1–2 is unnecessary.
Boundary zeros contribute integrable logarithms and zero radial weight.
I checked the tests and both optimizations against Smy71, published pp. 170–175, §§2–5.
The scaled constant is strictly between zero and one, avoiding the undefined endpoint fractions.
The finite contraction argument is the project deduction.
I checked Bel17, author notes of 12 April 2017, pp. 3, 6–7, for cyclotomic conventions, integrality and the irreducibility statement.
Only the prime case of irreducibility is needed above.

For source attribution, v919 lines 150–151 name Hadamard and give the row computation.
The resulting classical discriminant estimate also has a precise source in [Mah64, Theorem 1, p. 261](../../literature/pdf/Mah64--reprint.pdf#page=6), with Lemma 1 and (3) on pp. 257–258.
I checked the 2019 facsimile for degree \(d\ge2\) and multiplicative measure \(e^{m(P)}\).
This supplies the Mahler attribution absent from that passage and can be cited with the assessment.
For the valuation choice I checked [Mil20b, v3.08, Chapter 8, pp. 135–136, Proposition 8.1](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=137).
The splitting field is finite separable over \(\mathbb Q\), so an irreducible factor over \(\mathbb Q_\ell\) of a primitive element's minimum supplies an extending absolute value.
I accept this standard extension fact without re-auditing the complete-field theorem.
The [published argument in CGHR23, §4, pp. 154–155](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/001EF5A09364963489B5ED7360612587/S1446788722000118a.pdf/description_of_growth_and_oscillation_of_solutions_of_complex_ldes.pdf#page=10) supports the differentiated Poisson–Jensen method after multiplication by \(z\).
I also checked Theorem 3.1 on p. 152, which permits dependence on initial values.
The uniform constants come from the local integrations.
I found no unresolved source premise and make no claim of a full audit of those external works.

After my own checks I compared [R1494](Yin_R_G1494_v1.md#finding) for the finite test, scaling and centered two-polynomial estimate, [R1473](Yin_R_G1473_v1.md#finding) for the denominator, [R1162](Yin_R_G1162_v1.md#finding) for reflection and Fejér weights, and [R1490](Yin_R_G1490_v1.md#finding) for centering and the annulus.
I also compared [R0562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) and [v113](Yin_R_G0562_v113.md#rational-trace-height) for the angular and energy calculations and [R1577](Yin_R_G1577_v1.md#finding) for the local coefficient norm.
These comparisons concern only the indicated passages.
The regular grid, equality of fiber means, matching of root lists and earlier convergence theorem for a fixed seed are unnecessary here.
I checked the changed interfaces directly and found no circular dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v919.md#statement) | Whole theorem (1), quantifiers in both degrees, joint normalization, signed powers, complement, limiting sharpness and all proof sections below. |
| [Finding](#finding) | [Pullback](../../claims/Yin_C_G0345_v919.md#pullback) | Uniqueness, content, multiplicities, endpoints, poles and exact total degree. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0345_v919.md#content) | Complete proof of (2) including ramified primes, joint gcd, ordered pairs and \(\lvert\Delta\rvert=1\). |
| [Finding](#finding) | [First determinant](../../claims/Yin_C_G0345_v919.md#first-determinant) | Existence, upper bound at each prime and integration with fractional depths. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0345_v919.md#scale) | Radial monotonicity, all row cases, (3)–(5) and the discriminant bound. |
| [Finding](#finding) | [Effective order](../../claims/Yin_C_G0345_v919.md#effective-order) | Separate signs, orientation, truncation through twice the discrepancy and the distinction between \(b\) and \(J\). |
| [Finding](#finding) | [Orbit](../../claims/Yin_C_G0345_v919.md#orbit) | (6)–(8), smoothing, both charts, variable deletions, counts and fixed partners. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0345_v919.md#annulus) | (9), integer initial product, both factor signs, radial probability, singularities and the maximum. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0345_v919.md#wronskian) | Both orders, exact coefficient and center, unequal degrees, exceptional radii and (10)–(11). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v919.md#iteration) | (12), full versus primitive means, constants, geometric sums, all degrees and map uniformity. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0345_v919.md#sharpness) | Fixed coprime cubic pair, unit content, upper error, all bounded-measure sequences and existence. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v919.md#limits) | Arithmetic hypotheses, product normalization, padding, individual orbits and the remaining upper estimate. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0345_v903.md#finite) | Strict contraction, inversion, early and late branches on the truncated space. |
| [Finding](#finding) | [Row scaling](../../claims/Yin_C_G0345_v903.md#scale) | Division at a zero of order \(b\) and diagonal conjugation independent of support. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real dilates, boundary majorization, value at zero and disk norms only. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0345_v113.md#energy) | Equation (4) specialized to the original monic polynomial. |
| [Finding](#finding) | [Angular test](../../claims/Yin_C_G0345_v108.md#phases) | Disk comparison and (3)–(4) for arbitrary monic irreducible unit inputs. |
| [Finding](#finding) | [Annular calculation](../../claims/Yin_C_G0345_v901.md#annulus) | Poisson kernel and the integral per disk factor over the normalized interval. |
| [Finding](#finding) | [Derivative differences](../../claims/Yin_C_G0345_v903.md#derivative) | Quotient and pole treatment in (4), with the initial values estimated anew. |
| [Finding](#finding) | [Centered estimate](../../claims/Yin_C_G0345_v903.md#wronskian) | Arbitrary real center and different polynomial degrees, including radial normalization. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality mechanism, boundary zeros and both coefficient sums only. |
| [Finding](#finding) | [Choice of center](../../claims/Yin_C_G0345_v901.md#centering) | Removal of a constant at positive Fourier indices. |
| [Finding](#finding) | [Finite-place norm](../../claims/Yin_C_G0917_v54.md#controls) | Multiplicativity by scaling and reduction only. |
| [Finding](#finding) | [Two classes](../../claims/Yin_C_G0345_v903.md#statement) | Scope of the grid comparison only. |
| [Finding](#finding) | [Cubic source](../../claims/Yin_C_G0345_v903.md#consequences) | Choice of the fixed cubic and reversal only. |
| [Finding](#finding) | [Interlacing](../../claims/Yin_C_G0345_v124.md#statement) | Comparison of source, map and complement statements only. |
| [Finding](#finding) | [Unrotated difference](../../claims/Yin_C_G0917_v41.md#applications) | Identification of the open upper estimate only. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, unnormalized logarithm and leading coefficient. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula after monomial removal, including boundary zeros. |
| [Finding](#finding) | [Coefficient tests](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Two and three coordinates with the endpoint excluded. |
| [Finding](#finding) | [Early branch](../literature/Smy71/Yin_U001.md#smy71-early-coefficient-branch) | Four coordinates, signs, quadratic optimizations and quartic. |
| [Finding](#finding) | [Late branch](../literature/Smy71/Yin_U001.md#smy71-late-coefficient-branch) | Inversion, endpoint minimum and cubic threshold. |
| [Finding](#finding) | [Cyclotomic conventions](../literature/Bel17/Yin_U001.md#bel17-u001) | Prime polynomial, degree, integrality, irreducibility and torsion roots. |
| [Finding](#finding) | [Discriminant attribution](../../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1 for the discriminant bound in multiplicative measure notation. |
