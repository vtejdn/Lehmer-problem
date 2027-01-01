---
author: Yin
---

# Signed integrals on residue classes of corrections to a logarithmic derivative

<a id="origin"></a>
## The cost of the same coefficients on separate progressions

On 1 January 2027 UTC I investigated the [cyclotomic correction](../strategies/Yin_S_G0094.md#mechanism) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether several binomial denominators can make the signed numerator small by cancellation between different periods.
I apply the [two principal parts in C986 v31](Yin_C_G0986_v31.md#heights) after splitting by exponents.
An exact geometric sum on each side of the circle allows the [positive real part estimate of C992 v1](Yin_C_G0992_v1.md#circle) to apply separately to every progression.
This also gives a test on the quotient itself for a general cyclotomic denominator.

<a id="statement"></a>
## Lower bounds with a free monomial in each class

Use natural logarithms and probability arclength \(\nu\) on the unit circle, as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial define total logarithmic Mahler measure by
\[
  m\left(b\prod_i(X-\alpha_i)\right)
       =\log|b|+\sum_i\log^+|\alpha_i|
       =\int\log\left|b\prod_i(X-\alpha_i)\right|\,d\nu .
\]
Use \(\log^+x=\log\max(1,x)\), count multiplicities and clear Laurent shifts by a monomial.
The [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) uses [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including boundary zeros.
For a rational function \(Z\), write \(I(Z)=\int\log^+|Z|\,d\nu\), omitting finite pole sets.

Let \(P\in\mathbb Z[X]\) be monic irreducible of degree \(d\) with \(P(0)\ne0\) and \(\mu=m(P)>0\).
Take an integer \(q\ge2\) with \(q\mu\le1\) such that the \(q\)-th powers of the roots of \(P\) are distinct.
Let \(p\ge1\) be an integer.
Put \(R=dP-XP'\).
Let \(D\) be a signed monomial times a product of cyclotomic polynomials, with arbitrary multiplicities, allowing \(D=1\).
Here the signed monomial has coefficient \(1\) or \(-1\) and integer exponent.
Take \(B,E\in\mathbb Z[X,X^{-1}]\) with \(P\nmid B\) and
\[
      PE\equiv BD R\pmod p,\qquad
      A=\frac{E}{pD},\qquad h=\frac{d}{p}(1+\log s)\sum_b |\,[X^b]B\,| .              \tag{1}
\]
Here \(s\) is the number of residue classes modulo \(q\) met by the support of \(B\).
The congruence is coefficientwise.
Neither reciprocity nor a restriction on the span is required.

For every rational function \(Z\) use the sections
\[
 Z(z)=\sum_{j=0}^{q-1}z^j Z_j(z^q),\qquad
 Z_j(z^q)=\frac{z^{-j}}q\sum_{\omega^q=1}\omega^{-j} Z(\omega z).
                                                                         \tag{2}
\]
For \(0\le j<q\), \(t>0\), put
\[
 \mathcal I_j(t)=
       \inf_{\substack{c\in\mathbb C\\ a\in\mathbb Z}}
                        I\big((A_j-cX^a)/t\big),\qquad
 L(u)=u^{-1/12}\log^{1/4}(2+1/u) \quad (u>0).
\]
For \(0\le j<k<q\), set \(g=\gcd(k-j,q)\).
With an absolute constant \(C_0\),
\[
 \boxed{\quad
   \max(\mathcal I_j(t),\mathcal I_k(t))
       \ \ge\ \tfrac12\log\frac{L(g\mu)}t
                        -\log(1+h/t)-C_0 .\quad}                       \tag{3}
\]
In particular at least \(\lceil q/2\rceil\) of the classes satisfy this lower bound with \(g=1\), and at least \(q-1\) do if \(q\) is prime.
The set of classes can depend on \(t\).

Suppose now that \(\mu\to0\) and \(h\) stays bounded.
Then there is an absolute \(c_*>0\) such that on a tail at least \(\lceil q/2\rceil\) classes, or at least \(q-1\) for prime \(q\), satisfy
\[
                     \mathcal I_j(c_* L(\mu))\ge1.                    \tag{4}
\]
At \(t=1\) the same counts give a lower bound \(\tfrac12\log L(\mu)-O(1)\), with the constant allowed to depend on the bound for \(h\).

<a id="residues"></a>
## Consequences for an integral multiplier and for a cyclotomic quotient

For \(D=1\) let \(e_n\) be the coefficient of \(X^n\) in \(E\), and let \(\|x\|_{\mathbb R/\mathbb Z}\) be the distance to the nearest integer.
On the tail in (4), for at least the indicated number of classes we have
\[
  \boxed{\quad
   \inf_{m\equiv j\bmod q}
     \sum_{\substack{n\equiv j\bmod q\\ n\ne m}}
                    \|e_n/p\|_{\mathbb R/\mathbb Z}^2
                  \ \gg\ \mu^{-1/6}\sqrt{\log(2+1/\mu)} .\quad}          \tag{5}
\]
In particular if \(q=\lfloor1/\mu\rfloor\) is permitted then
\[
       \sum_n\|e_n/p\|_{\mathbb R/\mathbb Z}^2
          \gg\mu^{-7/6}\sqrt{\log(2+1/\mu)},\qquad
       |\operatorname{supp}(E\bmod p)|
          \gg\mu^{-7/6}\sqrt{\log(2+1/\mu)}.                           \tag{6}
\]
These two bounds still hold after deleting any one position per class, with the second count taken on the remaining positions.
The implied constants are absolute on the stated tail.

For instance let \(p>d\) be prime and let \(C\) be a product of any fixed number of factors \(1-X^{n_i}\) with \(n_i>0\), including repeated factors.
Suppose \(PE\equiv CR\bmod p\).
For \(r\) such factors put \(B=C,D=1\) in (1), so \(h\le(1+r\log2)2^r\).
This gives (5) and (6) even for two unrelated periods.
Alternatively let \(C\) be any product of cyclotomic polynomials with a possible sign and monomial, and use \(B=1,D=C\).
This gives (3) and (4) on the sections of \(E/(pC)\) with no bound on the number, order or multiplicities of its auxiliary factors.

If the [strict minima in C933 v35, (9)](Yin_C_G0933_v35.md#records) tend to zero through strict decreases, the monic minimizing polynomials eventually have the hypotheses on \(P\) for all integers \(q\) in the stated range.
We use just irreducibility, nonzero constant coefficient and preservation of the degree under all powers as in [C986 v31](Yin_C_G0986_v31.md#records).
In particular (6) rules out a construction in which the centered coefficient norm divided by \(p\) stays bounded for a fixed number of binomial factors.

<a id="derivative"></a>
## Cost of a single progression of the logarithmic derivative

For \(W=R/P\), we have \(W(z)=\sum_\alpha (1-z/\alpha)^{-1}\), with \(\alpha\) running over the \(d\) roots.
We first show that for every \(0\le i<q\) and every \(u>0\),
\[
             I\big(W_i/(d u)\big)\le C_1/u                          \tag{7}
\]
with an absolute constant.
For a root with \(|\alpha|\ge1\), put \(a=1/\alpha\).
Its contribution to \(W_i(y)\), \(y=z^q\), is
\[
                            \frac{a^i}{1-a^q y}.
\]
Indeed, group the powers of \(az\) by their exponents modulo \(q\) in the geometric series and then use the rational identity.
For \(|\alpha|<1\), expand in negative powers using
\((1-z/\alpha)^{-1}=-\sum_{n\ge1}(\alpha/z)^n\) for \(|z|>|\alpha|\).
Now \(n=q-i,q-i+q,\ldots\), so the contribution is
\[
                          -\frac{\alpha^{q-i}y^{-1}}{1-\alpha^q y^{-1}} .
\]
This includes the class \(i=0\) with the first negative exponent \(-q\).

Consequently \(W_i/d\) is the sum of two functions of the form
\[
                   \sum_\ell\frac{c_\ell}{1-b_\ell v},
                  \qquad |b_\ell|\le1,\qquad \sum_\ell |c_\ell|\le1 ,
\]
using \(v=y\) and \(v=y^{-1}\) respectively, the latter with an extra factor of modulus one on the circle.
Split the real and imaginary parts of the coefficients into positive and negative parts.
Up to factors of modulus one we obtain at most eight functions
\[
                  H(v)=\sum_\ell \frac{a_\ell}{1-b_\ell v},
                  \qquad a_\ell\ge0,\quad\sum_\ell a_\ell\le1.
\]
At points of the closed disk where \(H\) is regular it has nonnegative real part, since the real part of each denominator is nonnegative there and positive inside.
Zero coefficients can be omitted and the boundary inequality is only needed off the finite set of exceptional points.
For \(\lambda>0\), \(1+\lambda H\) has no poles or zeros in the open disk.
Factoring numerator and denominator, the root formula gives
\[
 \int\log^+(\lambda|H|)\,d\nu
       \le\int\log|1+\lambda H|\,d\nu
       =\log(1+\lambda H(0))\le\lambda .
\]
For the equality, each factor with root \(\gamma\) of modulus at least one has mean logarithm \(\log|\gamma|\), its logarithm at zero in absolute value.
Inversion of \(y\) preserves the measure.
Use the largest of the eight absolute values at each point and sum their positive logarithms with \(\lambda=8/u\).
This gives (7).

<a id="multiplier"></a>
## A multiplier supported in several classes

Set \(V=BW/p\).
For a class \(r\) of \(B\), put \(M_r=\sum_{b\equiv r\bmod q}|\,[X^b]B\,|\) and \(M=\sum_r M_r\).
For \(M_r>0\) let \(i_r\) be the representative of \(j-r\) in \(\{0,\ldots,q-1\}\) and write
\[
 X_r(y)=|W_{i_r}(y)|/d,\qquad \theta_r=M_r/M .
\]
In each product term contributing to \(V_j\) the extra shift in \(y\) has exponent \((b+i_r-j)/q\).
Therefore almost everywhere
\[
                    |V_j|\le(dM/p)\sum_{r:M_r>0}\theta_r X_r .
\]
By (7), the set \(X_r\ge u\) has measure at most \(e C_1/u\), using (7) at \(u/e\).
It follows that \(\int\min(X_r,s)\,d\nu\ll1+\log s\).
Indeed the portion below one costs at most one, and on each interval \([2^a,2^{a+1})\) of truncated values with \(0\le a\le\lfloor\log_2 s\rfloor\) the integral is at most \(2 e C_1\).
At every regular point,
\[
 \max(1,|V_j|/h)\le
   \left(1+\frac{\sum_r\theta_r\min(X_r,s)}{1+\log s}\right)
              \prod_{r:M_r>0}\max(1,X_r/s).
\]
Here and below sums involving \(X_r\) run over occupied classes.
The product covers the loss on every truncated summand.
Integrate logarithms, using \(\log(1+x)\le x\) for the first factor and (7) at \(s\) for the others.
We obtain
\[
                   I(V_j/h)\ll1,\qquad
                   I(V_j/t)\le\log(1+h/t)+O(1).                       \tag{8}
\]
The bound does not require the scalar \(p\) to exceed \(d\).

<a id="comparison"></a>
## Comparing two principal parts after correction

By (1),
\[
 F=(PE-BDR)/p\in\mathbb Z[X,X^{-1}],\qquad
                   Y=A-V=\frac F{PD}.
\]
Every root \(\alpha\) of \(P\) is nontorsion by irreducibility and positive measure.
It is simple in \(P\), and \(F(\alpha)=B(\alpha)D(\alpha)\alpha P'(\alpha)/p\ne0\).
Here \(B(\alpha)\ne0\) by irreducibility and the [primitive divisibility criterion](../audits/literature/Hun74/readme.md#primitive-products) after a Laurent shift, and \(D\) has only torsion roots in \(\mathbb C^\times\).
Thus the nontorsion poles are exactly the roots of \(P\) and are all simple.
The denominator has measure \(\mu\).

Apply [C986 v31, (8)–(9)](Yin_C_G0986_v31.md#sections) to \(Y\).
To recall why the integral representation works, first make numerator and denominator ordinary by a common monomial shift, writing them as \(F_0,T_0\).
The product of \(T_0(\omega z)\) over the \(q\)-th roots of unity is \(T_1(z^q)\), with \(T_1\) integral and \(m(T_1)=q\mu\).
After omitting the factor at \(\omega=1\) the remaining product is still integral in \(z\), by the same Galois invariance.
Multiplying \(F_0\) by this remaining product and collecting the coefficients by residue classes yields \(Y_i=G_i/T_1\) with integral \(G_i\).
At \(\beta=\alpha^q\), every \(Y_i\) has a simple pole, because only \(\omega=1\) in (2) contributes a pole at \(z=\alpha\).
Here the power map is locally invertible and no torsion point maps to \(\beta\).

For any choices of \(a_j,a_k\in\mathbb Z\), consider the two fractions \(y^{-a_i}G_i/T_1\), \(i=j,k\).
The ratio of their leading coefficients at that pole is
\(\alpha^{k-j+q(a_k-a_j)}\), since the common change of local variable cancels from the ratio in (2).
The exponent is not divisible by \(q\), and its gcd with \(q\) is \(g\).
In [C986 v31, (4)](Yin_C_G0986_v31.md#heights) the denominator parameter is \(q\mu\le1\), and its positive height parameter \(\lambda\) is at most \(g(q\mu)/q=g\mu\), using pole order one.
Apply that estimate with arbitrary \(c_j,c_k\in\mathbb C\) and determinant one matrices
\[
           M_i=\begin{pmatrix}t^{-1/2}&-c_i t^{-1/2}\\0&t^{1/2}\end{pmatrix}
              \qquad(i=j,k).
\]
Since \(L\) decreases, the larger of the two heights is at least
\(\tfrac12\log L(g\mu)-O(1)\).
As in [C986 v31, proof of (11)](Yin_C_G0986_v31.md#moments), the heights at the chosen shifts are exactly
\[
                    q\mu+\tfrac12\log t+I\big((Y_i-c_i X^{a_i})/t\big).
\]
Indeed factoring out \(t^{1/2}|T_1|\) from the maximum norm leaves the maximum of one and \(|Y_i-c_i X^{a_i}|/t\).
Use \(Y_i=A_i-V_i\), the triangle inequality and (8) to obtain
\[
 I\big((Y_i-c_i X^{a_i})/t\big)
       \le I\big((A_i-c_i X^{a_i})/t\big)+\log 2+\log(1+h/t)+O(1).
\]
Taking independent choices approaching the two infima proves (3).

The indices falling below the right side for \(g=1\) contain no two cyclically adjacent indices.
That set and its translate by one are disjoint, giving the first count.
For prime \(q\) every two different classes have \(g=1\).
Choose \(c_*>0\) with \(\tfrac12\log(1/c_*)\ge C_0+2\).
Then \(h/(c_*L(\mu))\to0\) under the boundedness assumption, giving (4).

<a id="deletion"></a>
## Centering the actual coefficients

Let \(D=1\).
Independently subtract multiples of \(p\) from all \(e_n\) to minimize their absolute values, keeping zeros zero.
Call the resulting polynomial \(E'\).
Equation (1) still holds with \(E'\) in place of \(E\).
Apply (4) to these simultaneous centered choices, so \(A=E'/p\).
For \(m\equiv j\bmod q\) subtract from \(A_j\) its term at \((m-j)/q\), allowing a zero coefficient.
Write \(U\) for the result.
By (4), for every such \(m\) in every class counted there,
\[
   1\le I(U/(c_*L(\mu)))\le
    \frac{\int|U|^2\,d\nu}{c_*^2 L(\mu)^2}
     =\frac{\sum_{n\equiv j\bmod q,\ n\ne m}
                    \|e_n/p\|_{\mathbb R/\mathbb Z}^2}{c_*^2L(\mu)^2}.
\]
The inequality follows from \(\log^+x\le x^2\).
The last equality follows by integrating the integer powers on the full circle, as in the [convention of Sha23, top of p. 97](../audits/literature/Sha23/readme.md#fourier-scope).
This proves (5).
Summation for \(q=\lfloor1/\mu\rfloor\) gives the first bound of (6), and each surviving nonzero summand is at most \(1/4\), giving the second.

<a id="limits"></a>
## Distinction between the two integrals

The estimate at \(t=1\) concerns the signed logarithmic integral in each of many sections.
The identity (2) allows each section to mix \(q\) boundary values of the original rational function.
For example \(I(A_j)\le qI(A)\) follows immediately by bounding the absolute value of the average by the maximum.
The count of costly sections gives no corresponding sum of independent lower bounds on \(I(A)\) by this argument.
The obstruction (6) uses orthogonality instead and requires \(D=1\) and the stated bound on \(h\).
It does not settle the existence of corrections of sufficiently small signed cost on the original circle.

## Assessment history

### Decision cost-on-progressions

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:35 |
| status | proved |
| reason | I accept (3) through (6) after R3290 and R3291. The split into positive real parts gives a uniform estimate for each class. The multiplier can correlate the classes, so the truncation uses the sum of their exceptional logarithms and needs no independence. The pole ratio preserves the gcd under the two separate monomial shifts. Centering first then taking the infimum permits deletion of any one coefficient per class with the same count of classes. The global support conclusion needs the denominator and multiplier conditions of (5). The section integrals cannot simply be summed to bound the original signed integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v2](#statement) | Logarithmic costs on separate progressions of a signed lift, paired bound after arbitrary monomial changes, simultaneous centering and deletion in the polynomial case. |
| argument | [Consequences](#residues) | Distinction between the polynomial and quotient applications on strict records. |
| argument | [Single section](#derivative) | Geometric sums and a uniform bound using positive real parts. |
| argument | [Several classes](#multiplier) | Weighted truncation and the loss depending on the occupied classes. |
| argument | [Two principal parts](#comparison) | Full pole, section height, gcd after shifts and the coverage counts. |
| argument | [Centering](#deletion) | An admissible new lift and the coefficient estimate after deletion. |
| argument | [Scope](#limits) | Distinction between the section integrals and the original signed integral. |
| dependency | [C986 v31](Yin_C_G0986_v31.md#heights) | Principal part ratio and lower bound after independent determinant one changes. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#circle) | Positive real part method for the logarithmic derivative. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Normalization of the circle integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure via the root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including the boundary. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Monic irreducible minimizers and power degrees. |
| dependency | [C986 v31](Yin_C_G0986_v31.md#records) | Application of degree preservation to sections. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Divisibility after a Laurent shift. |
| dependency | [C986 v31](Yin_C_G0986_v31.md#sections) | Integral sections and their principal parts. |
| dependency | [C986 v31](Yin_C_G0986_v31.md#moments) | Exact shifted height identity. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Orthogonality on the full circle. |
| review | [R3290](../audits/reviews/Yin_R_G3290_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3291](../audits/reviews/Yin_R_G3291_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cost-on-progressions)
