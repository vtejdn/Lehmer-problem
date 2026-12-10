---
author: Yin
---

# The logarithmic radii that enter a first unequal power coefficient

<a id="radial"></a>
## Contracting to the radius of the first coefficient discrepancy

Let \(F,G\) be distinct complex polynomials of the same degree with constant coefficient one.
In their factorizations into \(1-\gamma z\), combine the two lists of \(\log^+|\gamma|\) and arrange the entries in decreasing order \(\lambda_1\ge\lambda_2\ge\cdots\).
Let \(r\) be the first differing coefficient index, \(c=[z^r](G-F)\), \(E_r=\sum_{i=1}^r\lambda_i\), and let \(\nu\) be probability Haar measure on the circle.
Then
\[
              |c|\le e^{E_r}\left(1+
                    4\int\log\max(|F|,|G|)\,d\nu\right).                 \tag{1}
\]
For \(s\ge0\) apply the [first unequal coefficient estimate](Yin_C_G0917_v5.md#coefficient) to \(F(e^{-s}z),G(e^{-s}z)\).
The new difference is \(e^{-rs}c\) and Jensen gives the sum of the two measures as \(M_s=\sum_i(\lambda_i-s)_+\).
The mean \(H_s\) of the logarithm of their maximum is bounded by \(H_0\), since \(\max(\log|F|,\log|G|)\) is subharmonic and its circular means are nondecreasing in the radius.
The estimate gives \(|c|\le e^{rs+M_s}(1+4H_s-2M_s)\le e^{rs+M_s}(1+4H_0)\).
For every \(s\), the exponent bounds the sum of the largest \(r\) entries from above, with equality at \(s=\lambda_r\).
This proves (1), including zero entries and ties.

<a id="orbit"></a>
## A test at the given power and a signed correction

Let \(P\) be a monic integer polynomial with unit constant term and positive logarithmic Mahler measure \(\mu\).
Write \(F_n(z)=\prod_i(1-\alpha_i^n z)\) for the reversal of its full power polynomial, including repeated roots.
Take a prime \(p\), a positive integer \(n\), \(F=F_n,\ G=F_{pn}\), and the \(r,c,E_r\) of the preceding section.
The unequal measures guarantee a finite \(r\), and the [power congruence](Yin_C_G0911_v1.md#digits) gives \(p^{1+v_p(n)}\mid c\).
The index \(r\) is also the first \(j\) at which the true power sums \(t_{nj},t_{pnj}\) differ, since the formal logarithms give \(rc=t_{nr}-t_{pnr}\).
For every finite signed cyclotomic product \(K\) in constant-one reversal convention whose conductors are prime to \(p\), one has
\[
  4(p+1)\int\log^+|F_n K|\,d\nu
                 \ \ge\ |c|e^{-E_r}-1
                 \ \ge\ p^{1+v_p(n)}e^{-E_r}-1 .                        \tag{2}
\]
There is no bound on the signed multiplicities or on the degrees of these corrections.
Indeed write \(K=A/B\) with constant-one cyclotomic products.
The pair \(F_n A,F_{pn}A\) has the same first difference and the same \(E_r\), since \(A(0)=1\) and its added entries in the radius list are zero.
Its maximum-log mean equals that of \(F_nK,F_{pn}K\) because \(m(B)=0\).
Raising primitive roots of order prime to \(p\) to their \(p\)-th powers permutes them, also with signed multiplicities.
The [power folding identity](Yin_C_G0917_v7.md#transfer) therefore sends \(F_n K\) to \(F_{pn}K\).
Its positive-log integral is at most \(p\) times that of \(F_n K\), by averaging the sum of the logarithms over the \(p\)-th roots of each angle and using the positive part inequality.
Bounding the integral of the maximum by the sum of the two positive-log integrals proves (2).

For example let \(n\) be dyadic, \(p=2\), and \(b=\max_i\log|\alpha_i|\).
Then \(E_r\le2nrb\).
If \(nrb\le C\), (2) with \(K=1\) gives \(\log\|F_n\|_2\gg_C n\), irrespective of the size of \(n\mu\).
Indeed \(2\int\log^+|F_n|\le\log(1+\|F_n\|_2^2)\), and the two unit endpoints cover bounded \(n\).
Conversely, take \(n\) to be the largest power of two at most \(k\), and let \(W=\log\max_{j\le k}\|F_j\|_2\).
Inequality (2) then requires \(E_r\ge\log(k/(1+W))-O(1)\).
This test distinguishes a short first discrepancy on a diffuse list of radii from agreement through many coefficients.

<a id="prefix"></a>
## What every extension of the first coefficients must pay

Let \(Q\) be any complex polynomial with constant coefficient one whose coefficients agree with \(F_n\) through index \(pr\), allowing zero padding.
Write \(Q_{[p]}(z)=\prod_i(1-\beta_i^p z)\) when \(Q(z)=\prod_i(1-\beta_i z)\).
Then \(Q_{[p]}-Q\) has the same first differing coefficient \(c\) at \(r\).
Indeed
\[
          Q_{[p]}(z^p)=\prod_{\zeta^p=1}Q(\zeta z),
\]
so its first \(r\) coefficients are determined by the input through \(pr\).
The same assertion about the first differing coefficient holds for a constant-one signed cyclotomic rational function \(Q\) matching the same Taylor coefficients.
Taking \(K=1\) in the proof of (2) for the polynomial pair \(Q,Q_{[p]}\) gives
\[
     4(p+1)\int\log^+|Q|\,d\nu
       \ \ge\ |c|\exp\!\bigl(-(p+1)m(Q)\bigr)-1 .                       \tag{3}
\]
In fact (1) permits the sum of the largest \(r\) positive logarithmic radii of the two lists in place of \((p+1)m(Q)\).
The polynomial obtained by truncating \(F_n\) after \(pr\) gives a test using only the indicated input coefficients.

For every matching signed cyclotomic \(Q\), one has the stronger explicit right side \(|c|-1\) in (3).
Clear a common constant-one cyclotomic denominator from \(Q,Q_{[p]}\).
The resulting polynomials have equal degree because powering keeps the difference of numerator and denominator degrees fixed.
They retain \(c\) and have only cyclotomic zeros, so their \(E_r\) vanishes, while the cleared denominator adds zero to the boundary maximum-log mean.
The folding estimate again applies, even when \(Q_{[p]}\ne Q\).
For \(p=2\) and dyadic \(n\) this gives a lower bound \(\gg n\) for the positive-log integral of every matching signed cyclotomic extension, and for \(\log\|Q\|_2\) when that extension is a polynomial and \(n\) is sufficiently large.
The bound holds for arbitrarily large \(n\mu\).

There is also a finite coefficient inequality for the data themselves.
For \(p=2\) set \(D=\sum_{j=0}^{2r}|[z^j]F_n|^2\), using zero coefficients beyond the degree.
By the folding identity the coefficient of \(F_{2n}\) at \(r\) is a signed convolution of those coefficients at index \(2r\), of absolute value at most \(D\) by Cauchy–Schwarz.
The coefficient of \(F_n\) at \(r\) is at most \(\sqrt D\) in modulus, whence \(D+\sqrt D\ge |c|\ge 2^{1+v_2(n)}\).

<a id="layers"></a>
## Two conductor levels required of a cyclotomic extension

For a matching signed cyclotomic \(Q=\prod_h(\Phi_h^*)^{b_h}\) as above put \(v=v_p(r)\).
Then
\[
 \sum_{v_p(h)\in\{v+1,v+2\}}|b_h|\varphi(h)
             \ \ge\ (1-1/p)\,r\,|c|
             \ \ge\ (1-1/p)\,r\,p^{1+v_p(n)} .                          \tag{4}
\]
Indeed the power sums of the signed root list satisfy \(s_{pr}(Q)-s_r(Q)=-rc\) by the first unequal logarithmic coefficient.
Define \(c_h(t)=\sum_{\zeta\ {\rm primitive}\ h}\zeta^t\).
For \(p\nmid M\), the Chinese remainder theorem gives \(c_{p^j M}(t)=c_{p^j}(t)c_M(t)\) and \(c_M(pr)=c_M(r)\).
For \(j>0\), subtracting the sum over all \(p^{j-1}\)-th roots from the sum over all \(p^j\)-th roots gives \(c_{p^j}(t)=p^j{\bf1}_{p^j\mid t}-p^{j-1}{\bf1}_{p^{j-1}\mid t}\).
Consequently only levels \(v+1,v+2\) contribute to the difference, with multipliers \(p^{v+1}c_M(r)\) and \(-p^{v+1}c_M(r)\), respectively.
Since \(|c_M(r)|\le\varphi(M)\), the absolute contribution per unit of signed-factor degree is at most \(p/(p-1)\) at the first level and \(1/(p-1)\) at the second.
This proves (4).
The matching requirement is always realizable by some signed product.
Successively multiply by integer powers of \(1-z^j\), for \(j=1,\ldots,pr\), to set the \(j\)-th integral coefficient without changing an earlier one, and factor these binomials into constant-one cyclotomic factors.
The expense in (4) concerns the two specified levels of any such extension.

<a id="angles"></a>
## Angular traces on the same frequency interval

Retain \(F_n,F_{pn},r,c,E_r\) and put \(s_n(j)=\sum_i e^{ij n\arg\alpha_i}\).
Define
\[
          A=\bigl(|c|e^{-E_r}-1-2(p+1)n\mu\bigr)_+ .
\]
Then
\[
          \left(\sum_{j=1}^r|s_n(pj)-s_n(j)|^2\right)^{1/2}\ge r A .
\]
To verify the angular error after contraction, take \(s=\lambda_r\) as in (1).
For a root parameter with signed logarithmic modulus \(l\) and direction \(\xi\), its contracted and reflected parameter is \(e^{-|l-s|}\xi\).
Project it to \(e^{-s}\xi\).
The distance is at most \(|l|\), since \(x\mapsto e^{-|x-s|}\) is one-Lipschitz on the real line.
The sum of these costs over the two lists is at most \(2(p+1)n\mu\), by the unit constant term of \(P\).
The [reflected polynomial test](Yin_C_G0917_v6.md#angular-band) applied to the contracted constant-one pair bounds its first discrepancy \(e^{-rs}|c|\) by an inner contribution of modulus at most \(e^{M_s}\) plus the absolute difference of two sums of a polynomial
\[
       T_r(w)=r^{-1}\sum_{j=1}^r u_{r-j}w^j,\quad
       \sup_{|w|\le1}|T_r'(w)|\le e^{M_s},\quad
       \sum_{i\ge0}|u_i|^2=e^{2M_s}.
\]
These three analytic estimates from the coefficient calculation apply to complex polynomials with constant coefficient one before any integer congruence is used.
The total projection error is at most \(2(p+1)n\mu e^{M_s}\).
The difference on the projected lists has coefficients \(u_{r-j}e^{-js}/r\) against the angular traces.
Cauchy–Schwarz bounds it by \(e^{M_s}(\sum_{j\le r}|s_n(pj)-s_n(j)|^2)^{1/2}/r\), proving the inequality since \(rs+M_s=E_r\).

For example, write \(V_n(y)\) for the variance under translation of the number of powered angles in an arc of length \(y\) in turns.
With \(x=1/(2r)\) the [arc Fourier calculation](Yin_C_G0917_v6.md#pair-variance) now gives
\[
       \sqrt{V_n(x)}+p\sqrt{V_n(x/p)}\ge(\sqrt2/\pi)A .
\]
For dyadic \(n\to\infty\), \(p=2\), and a sequence with \(\mu\to0\) and \(E_r=O(1)\), this forces one of the two variances to be \(\gg n^2\), even if \(n\mu\to\infty\).
A bound \(V_n(y)\le C d y\) at both lengths consequently requires \(r\ll_C d/n^2\), with the implicit constant also depending on the ceiling for \(E_r\).

<a id="example"></a>
## A full-degree orbit whose first discrepancy is proportional to its degree

For a dyadic \(n\ge4\), choose \(h=3^t>3\) arbitrarily large subject to \(h\equiv3\bmod 2n\).
These exponents exist by periodicity of the powers of three in the units modulo \(2n\).
Put
\[
               P_h(z)=(z^h-1)^2-3z^{h-1}(z^2+1).
\]
This is reciprocal of degree \(d=2h\), with unit endpoints.
Modulo three it equals \((z-1)^{2h}\), while \(P_h(1)=-6\), so translation by one is Eisenstein at three.

For \(u>1\) set \(f(u)=3(u+u^{-1})/(u^h+u^{-h}-2)\).
It decreases strictly from infinity to zero, since for \(u=e^b\), \(b>0\), the logarithmic derivative in \(b\) is \(\tanh b-h\coth(hb/2)<0\).
There is a positive root \(R>1\) with \(f(R)=1\).
At every root \(z\) of modulus \(u>1\), the modulus identity \(1=3|z|^{h-1}|z^2+1|/|z^h-1|^2\) gives \(1\le f(u)\).
Equality requires \(z^h\) and \(z^2\) positive real, which forces \(z=u\) since \(h\) is odd.
Thus \(R\) is the unique root of largest modulus and Galois transitivity rules out any degree loss under powering.
Writing \(b=\log R\) gives \(\cosh(hb)=1+3\cosh b\).
For large \(h\) this forces \(b=O(1/h)\), since \(f(e^{3/h})<1\) eventually.
Hence \(hb\to\operatorname{arcosh}4\).

The nonconstant terms of \(P_h\) have degrees \(h-1,h,h+1,2h\), congruent to \(2,3,4,6\) respectively modulo \(2n\).
The powers appearing in \(-\log P_h\) are sums of these degrees.
Each degree is at least \((h+1)/4\) times its indicated positive representative, with equality only for \(h+1\).
For \(m=n,2n\), any nonempty sum divisible by \(m\) has sum of representatives at least \(m\).
Thus \(t_{mj}=0\) for \(0<j<(h+1)/4\).
Equality of the degree sum to \(m(h+1)/4\) requires exactly \(m/4\) copies of \(h+1\).
Expanding \(-\log P_h\) gives \(t_{m(h+1)/4}=(h+1)3^{m/4}\).
It follows that the first differing index is exactly \(r=(h+1)/4>d/8\), the coefficient of \(F_n\) there is \(-4\cdot3^{n/4}\), and the difference is \(-4(3^{n/2}-3^{n/4})\).

The measures \(m(P_h)\) are bounded above by the logarithm of the coefficient length and bounded away from zero.
For the lower bound, reciprocity and the house estimate give \(|\log|\alpha_i||\le O(1/h)\) at every root.
For any fixed \(j\ge1\), the true power trace is zero for \(h>j+1\) by the gap in the terms of \(P_h\).
The mean of \(e^{ij\arg\alpha_i}\) therefore tends to zero, as replacing \(\alpha_i^j\) by its direction changes each term by \(O_j(1/h)\).
Trigonometric polynomial approximation now shows that a positive proportion of all arguments satisfy \(\cos\arg\alpha_i\ge1/2\).
For any such root \(z=e^{a+i\theta}\), the real part of \(z^h+z^{-h}=2+3(z+z^{-1})\) gives \(\cosh(ha)\cos(h\theta)=1+3\cosh(a)\cos\theta\ge5/2\).
Thus \(|a|\ge\operatorname{arcosh}(5/2)/h\), and \(m(P_h)=\frac12\sum_i|\log|\alpha_i||\) is bounded below as claimed.
Since the \(2d\) entries of the pooled radius list sum to \(3n m(P_h)\), its largest \(r>d/8\) entries have sum \(E_r\gg n\).
These irreducible reciprocal examples have full power degree, house tending to one, and \(n m(P_h)\to\infty\) along the dyadic choices.
They show why those three conditions alone do not keep \(E_r\) bounded or force an early coefficient discrepancy.

## Assessment history

### Decision radial-first-coefficient

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:53 |
| status | proved |
| reason | The first discrepancy pays only its leading logarithmic radii, with angular, signed-extension and conductor consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Contracted coefficient bound](#radial) | Contracted coefficient bound. |
| argument | [One power and a signed correction](#orbit) | One power and a signed correction. |
| argument | [Prefix extensions](#prefix) | Prefix extensions. |
| argument | [Two conductor levels](#layers) | Two conductor levels. |
| argument | [Contracted angular test](#angles) | Contracted angular test. |
| argument | [Explicit full-degree family](#example) | Explicit full-degree family. |
| dependency | [Original first unequal coefficient](Yin_C_G0917_v5.md#coefficient) | Original first unequal coefficient. |
| dependency | [Power congruence](Yin_C_G0911_v1.md#digits) | Power congruence. |
| dependency | [Folding signed power lists](Yin_C_G0917_v7.md#transfer) | Folding signed power lists. |
| dependency | [Reflected polynomial test](Yin_C_G0917_v6.md#angular-band) | Reflected polynomial test. |
| dependency | [Two arc variances](Yin_C_G0917_v6.md#pair-variance) | Two arc variances. |
| review | [Independent review of radial contraction and prefix tests](../audits/reviews/Yin_R_G1219_v1.md#finding) | Independent review of radial contraction and prefix tests. |

## Current assessment

[Selected decision](#decision-radial-first-coefficient)
