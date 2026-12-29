---
author: Yin
---

# How many exterior roots must an integer factor contain at each radius?

<a id="origin"></a>
## Separating the norms

I obtained these necessary conditions in draft D127 as a research delegate for Sheng Yin on 29 December 2026 UTC in [S50](../strategies/Yin_S_G0050.md#trace) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [norm estimate of C964](Yin_C_G0964_v1.md#upper) combines all the factors of \(A\).
Taking their norms separately gives a count at each radius because each norm divides the corresponding norm for the full polynomial.
The [localization argument of C877](Yin_C_G0877_v1.md#singular-test) suggested comparing a norm with its mean on the unit circle.
Here the elementary [discriminant and Fourier series argument of C390](Yin_C_G0390_v1.md#argument) gives explicit errors for all the required means.
The main agent extended the range from \(k=q^2,\ b=\lfloor q/r\rfloor\) to arbitrary even \(k\ge16\) and \(1\le b\le q\) by retaining the logarithm of the degree in the uniform estimate.

<a id="counts"></a>
## The counts for every monic integer divisor

Use the [notation of C964](Yin_C_G0964_v1.md#statement) with
\[
 q=2^r,\quad r\ge3,\quad k\ge16\ \text{even},\quad 1\le b\le q,\quad
 D=q^k-1,\quad d=q^{k-1}-2,\quad s=b(b+1)/2,\quad N=D-qs .
\]
Put \(h_j=qj\), \(P_j(X)=X^{h_j}-2\) and \(\lambda_j=2^{1/h_j}\) for \(1\le j\le b\).
Thus
\[
 F(X)=X^N\prod_{j=1}^b P_j(X)+B(X^q),\qquad B(X^q)=\prod_{j=1}^b(1-2X^{h_j}).
\]
Every zero \(\beta\) of \(P_j\) has exactly one zero \(\alpha_\beta\) of \(F\) within distance \(D^{-2}\).
These \(qs\) roots account for all zeros of \(F\) outside the unit circle.
Call the \(h_j\) roots near the zeros of \(P_j\) the \(j\)-th cluster.

Let \(R\in\mathbb Z[X]\) be any monic divisor of \(F\) of degree \(e\ge1\).
Write \(n_j\) for the number of roots of \(R\) in the \(j\)-th cluster and \(t=n_1\).
Then
\[
 \left|n_j-\frac{e h_j}{D}\right|
 \le E_q:=\frac{50q^8\log q}{D}+2q^3\sqrt{\frac{\log D+7q^3}{D}}<\frac1{4q},
 \qquad
 \boxed{n_j=jt}.                                                     \tag{1}
\]
Consequently
\[
 \left|m(R)-\frac{tb\log 2}{q}\right|\le \frac{qs}{D^2}.              \tag{2}
\]
If \(e=d\), then \(t=1\).
Such an \(R\) has exactly one noncyclotomic irreducible factor, which is reciprocal and contains all its exterior roots.
There are at most two such noncyclotomic irreducible factors with \(t=1\) in the entire polynomial \(F\).
These statements apply to every integral factor of the given degree irrespective of its reduction modulo two.
The count by itself does not decide existence.

<a id="geometry"></a>
## The roots of the full polynomial

We have \(D\ge q^{15}\), \(h_j\le q^2\) and \(qs\le q^3\).
The distinct zeros of \(\prod_j P_j\) have mutual distances greater than \(2\delta\), where \(\delta=q^{-6}\).
Indeed two successive radii differ by at least \((\log 2)/q^3\) by the mean value theorem, and the distance between neighbors on the same circle is at least \(4/h_j\).
On each closed radius-\(\delta\) disk about a zero \(\beta\) one has
\[
 1+\frac1{2q^2}\le |z|\le 2,\qquad
 |B(z^q)|\le 2^{3qs},\qquad
 |z|^N\ge \exp(D/(8q^2)).
\]
On the boundary every linear factor of \(\prod_j P_j\) has modulus at least \(\delta\).
For this range of \(q\),
\[
 \frac{D}{8q^2}>2\log D+(6\log q+3\log 2)q^3,                        \tag{3}
\]
as follows from \(D\ge q^{15}\) and \(\log D\le\sqrt D\).
Thus adding \(B(z^q)\) to \(z^N\prod_jP_j(z)\) gives one zero \(\alpha_\beta\) per disk by Rouché's theorem.
Indeed the straight interpolation never vanishes on the boundary, so the change of argument divided by \(2\pi\) stays fixed and counts the enclosed roots by linear factorization.
At this zero all the linear factors except \(z-\beta\) still have modulus at least \(\delta\).
The equation for \(F\) and (3) give
\[
 |\alpha_\beta-\beta|\le
 \delta^{1-qs}2^{3qs}\exp(-D/(8q^2))<D^{-2}.                         \tag{4}
\]

On \(z=\exp(i\theta)\) the quotient \(z^N\prod_j P_j(z)/B(z^q)\) has modulus one.
Its continuous argument has derivative
\[
 N-\sum_{j=1}^b \frac{3h_j}{5-4\cos(h_j\theta)}
 \ \ge\ D-4qs>0
\]
by logarithmic differentiation.
The numerator has winding number \(N\) and the denominator has winding number \(qs\), by their linear factorizations.
Thus the quotient takes the value \(-1\) exactly \(D-2qs\) times on one turn.
Reciprocity supplies the \(qs\) interior roots from (4), exhausting degree \(D\).
All roots are simple, also seen from the squarefree reduction modulo two in [C964](Yin_C_G0964_v1.md#lift).

<a id="means"></a>
## A uniform mean estimate for the roots on the circle

Let \(\gamma_1,\ldots,\gamma_u\) be the unit circle roots of \(R\) and put \(S_a=\sum_i\gamma_i^a\).
There are at most \(2qs\) other roots.
In the product of ordered pairwise distances giving \(|\operatorname{disc}R|\), at most \(4eqs\) terms involve any of these other roots.
Each is at most four, and the discriminant is a nonzero integer.
Therefore
\[
 \sum_{i\ne l}\log|\gamma_i-\gamma_l|\ge -4eqs\log 4 .
\]
For \(\rho=1-1/D\), expand the absolutely convergent logarithmic series and use
\(|1-\rho z|^2=\rho|1-z|^2+(1-\rho)^2\) on the circle.
The \(u\) diagonal terms give \(u\log D\), so
\[
 \begin{aligned}
 \mathcal E
 &=\sum_{a\ge1}\frac{\rho^a}{a}|S_a|^2
   =-\sum_{i,l}\log|1-\rho\gamma_i\overline{\gamma_l}|\\
 &\le e\log D+4eqs\log4-\tfrac12u(u-1)\log\rho
 \le e(\log D+7q^3) .
 \end{aligned}
\]
Here \(-\log\rho\le2/D\) and \(u\le e\le D\).
For \(h=h_j\), Bernoulli's inequality gives \(\rho^h\ge1-h/D\ge1/2\).
Expanding \(\log|2-z^h|\) and applying Cauchy–Schwarz yields
\[
 \begin{aligned}
 \left|\sum_i\log|P_j(\gamma_i)|-u\log2\right|
 &\le \sum_{a\ge1}\frac{|S_{ha}|}{a2^a}\\
 &\le \sqrt{\mathcal E}
       \left(h\sum_{a\ge1}\frac{(4\rho^h)^{-a}}a\right)^{1/2}
 \le q\sqrt{e(\log D+7q^3)} .
 \end{aligned}
 \tag{5}
\]

<a id="norms"></a>
## Each cluster supplies its own integer norm

Define \(V_j(R)=\prod_{R(\alpha)=0}P_j(\alpha)\).
It is a nonzero integer by the same multiplication determinant as in [C964](Yin_C_G0964_v1.md#upper).
It divides \(V_j(F)\) by multiplicativity.
Since \(h_j\) is even, interchanging the two sets of roots gives
\[
 V_j(F)=\prod_{\beta^{h_j}=2}F(\beta)
       =\prod_{\beta^{h_j}=2}B(\beta^q),\qquad
 0\le \log|V_j(R)|\le 3h_j qs\log2 .                                \tag{6}
\]

For any exterior zero \(\alpha\) of \(F\) in cluster \(j\),
\[
 \log|P_j(\alpha)|=-N\log|\alpha|+\log|B(\alpha^q)|
                    -\sum_{i\ne j}\log|P_i(\alpha)|.
\]
By (4), \(|\log|\alpha|-(\log2)/h_j|\le D^{-2}\).
Each factor of \(B(\alpha^q)\) has modulus greater than one, and their product has modulus at most \(2^{3qs}\).
The last product over \(i\ne j\) has modulus between \(\delta^{qs}\) and \(2^{2qs}\), by the distances to its zeros and \(|\alpha|\le2\).
It follows that
\[
 \left|\log|P_j(\alpha)|+\frac{D\log 2}{h_j}\right|
 \le D^{-1}+4qs\log2+6qs\log q\le 10q^3\log q.                     \tag{7}
\]
For an exterior zero in another cluster the same distance bounds give
\(\delta^{h_j}\le|P_j(\alpha)|\le2^{2h_j}\).
For an interior zero we have \(1<|P_j(\alpha)|<3\).
Thus for each of the at most \(2qs\) roots off the circle the error in using \(\log2-\mathbf 1_{\{\alpha\text{ in cluster }j\}}D(\log2)/h_j\) is at most \(12q^3\log q\).
Combining (5)–(7) gives
\[
 \left| e\log2-n_j\frac{D\log2}{h_j}\right|
 \le q\sqrt{e(\log D+7q^3)}+24q^6\log q+3q^5\log2 .
\]
Multiplication by \(h_j/(D\log2)\) proves the stated bound by \(E_q\).
Both terms decrease in \(D\) in the stated range.
At \(D=q^{15}\) the bound is at most \(50q^{-7}\log q+6q^{-3}<1/(4q)\) since \(15\log q\le q^3\) and \(q\ge8\).
Now \(|n_j-j n_1|\le(1+j)E_q<1\), proving the integer identity in (1).
Summing (4) in logarithmic form gives (2).

<a id="real"></a>
## Irreducible factors and signs

A monic irreducible divisor with \(t=0\) has all roots on the unit circle since (1) excludes exterior roots and the constant term is a unit.
It is cyclotomic by the [period bound of C964](Yin_C_G0964_v1.md#torsion), which forces each such root to have \(2D\)-th power one.
Every irreducible divisor with \(t>0\) has degree at least \((1-E_q)D/q>2qs\) by (1).
It therefore has a unit circle root, so its root set is invariant under inversion by conjugation and irreducibility.
It is reciprocal since it has no root at one.
For \(e=d\), the identity \(dq=D-(2q-1)\) gives \(t=1\) by (1).
Additivity of \(t\) under multiplication proves uniqueness of its noncyclotomic irreducible divisor.
Conjugation fixes the one root selected from the first cluster, which contains exactly two real roots by the disjoint disks in (4).
Thus at most two irreducible divisors of \(F\) can have \(t=1\).

More precisely, for \(t=1\) every odd \(j\) contributes one real exterior root and every even \(j\) contributes zero or two.
For each \(j\), one of the two real exterior roots has modulus greater than \(\lambda_j\) and the other has modulus less than \(\lambda_j\).
The farther root is positive precisely when \(b-j\) is even.
Indeed at either real root \(\alpha\) in the cluster, \(\operatorname{sgn}B(\alpha^q)=(-1)^b\), while \(\prod_{i\ne j}P_i(\alpha)\) has sign \((-1)^{j-1}\) by separation of the radii.
Since \(N\) is odd, the equation for \(F\) gives \(\operatorname{sgn}P_j(\alpha)=(-1)^{b-j}\operatorname{sgn}\alpha\).

For any \(R\) as in (1), put \(a=e\bmod 2\) in \(\{0,1\}\) and \(R_*=R/(X+1)^a\).
All irreducible divisors are reciprocal by the preceding argument, including the cyclotomic divisors since \(F(1)\ne0\).
The only possible root fixed by inversion is \(-1\), and it is simple in \(F\).
Thus \(R_*\) is a polynomial with neither \(1\) nor \(-1\) as a root.
Let \(\eta_j\) be one if \(R\) contains the farther real root of cluster \(j\), and zero otherwise.
Then
\[
 \operatorname{sgn} V_j(R)=(-1)^{e+tj(j-1)/2+\eta_j},
 \qquad \operatorname{sgn}\big(R_*(1)R_*(-1)\big)=(-1)^{st}.           \tag{8}
\]
Indeed conjugate nonreal pairs give positive factors in the norm.
Among real roots only those from earlier exterior clusters and the farther root of cluster \(j\) have \(P_j(\alpha)>0\).
The number of real roots has parity \(e\), and in earlier clusters the number of real roots has parity \(t\sum_{i<j}i\).
This proves the first sign.
Each real exterior root gives one negative factor in \(R_*(1)R_*(-1)\), and the number of such roots has parity \(t\sum_j j=st\).
This proves the second sign.
As \(R_*\) divides \(F/(X+1)\), we have \(R_*(1)=\pm1\).
Reciprocity gives \(2R_*'(1)=(e-a)R_*(1)\), hence \(R_*(-1)\equiv (1-e+a)R_*(1)\pmod4\).
Together with (8) this gives
\[
             |R_*(-1)|\equiv (-1)^{st+(e-a)/2}\pmod4 .
\]
For \(e=d\) this becomes \(|R(-1)|\equiv(-1)^{s+1}\pmod4\).

<a id="squares"></a>
## The product of the norms and the trace parity

Put \(V(R)=\prod_j V_j(R)\) and \(T_j(R)=\sum_{R(\alpha)=0}\alpha^j\).
The latter is an integer by symmetry.
There is a positive odd integer \(c_R\) such that
\[
 V(R)=(-1)^{ab} R_*(1)c_R^2
     =(-1)^{\sum_{j=1}^b T_j(R)}c_R^2 .                             \tag{9}
\]
To see this, observe that
\[
 V(R)=\prod_{R(\alpha)=0}B(\alpha^q).
\]
Indeed \(\prod_jP_j(\alpha)=\alpha^{qs}B(\alpha^{-q})\), the roots are closed under inversion and \((\prod_\alpha\alpha)^{qs}=1\).
Write \(w(\alpha)=\alpha^{(D-1)/2}B(\alpha^{-q})\).
The root equation \(\alpha^D B(\alpha^{-q})=-B(\alpha^q)\) gives \(w(\alpha^{-1})=-\alpha w(\alpha)\).
Thus \((1-\alpha)w(\alpha)\) is independent of the choice of representative of each inverse pair in \(R_*\), and
\[
 (1-\alpha)(1-\alpha^{-1}) B(\alpha^q)B(\alpha^{-q})
       =\big((1-\alpha)w(\alpha)\big)^2.
\]
The product of these square roots over the inverse pairs is an algebraic integer fixed by every automorphism of the splitting field, hence an integer.
It is nonzero and its square is \(R_*(1)V(R_*)\).
Since \(V(X+1)=(-1)^b\), taking the absolute value of this integer gives the first expression in (9).
Each \(V_j(R)\) is odd by the unit constant term.
Expansion to first order modulo four gives
\[
 V_j(R)=\prod_{R(\alpha)=0}(1-2\alpha^{qj})
      \equiv 1-2T_j(R)\pmod4 ,
\]
using inversion and the even exponent \(qj\) in the equality, and \(T_{qj}(R)\equiv T_j(R)\pmod2\) by Frobenius in the congruence.
Multiplication and \(c_R^2\equiv1\pmod4\) give the second expression in (9).

<a id="rotations"></a>
## Rotation resultants and the discriminants after squaring

List the roots of \(R\) as \(\alpha_1,\ldots,\alpha_e\) and put \(H=F/R\).
For each positive divisor \(m\) of \(q\) put
\[
 R^{[m]}(X)=\prod_i(X-\alpha_i^m),\qquad
 W_m(R)=\prod_{i<l}(\alpha_i^m+\alpha_l^m).
\]
Both expressions have integer coefficients or values by symmetry.
The roots remain distinct under every such power, and for \(2m\mid q\) we have
\[
 \frac{\operatorname{disc} R^{[2m]}}{\operatorname{disc} R^{[m]}}
     =W_m(R)^2,\qquad
                         |W_m(R)|\mid c_R^m .                         \tag{10}
\]
In particular all prime divisors \(p\) of these discriminant ratios are odd and satisfy \(\operatorname{ord}_p(2)\le2b\).

Indeed, for any nonidentity \(q\)-th root of unity \(\xi\),
\[
 F(\xi\alpha_i)=(1-\xi^{-1}) B(\alpha_i^q)\ne0
\]
since \(D\equiv-1\pmod q\) and no zero of \(B(X^q)\) is a zero of \(F\).
This proves the distinctness and the discriminant quotient follows by taking differences of squares.
Separating the term \((\xi-1)\alpha_i\) in \(R(\xi\alpha_i)\) and taking products now gives
\[
 \left(\prod_i\prod_{l\ne i}(\xi\alpha_i-\alpha_l)\right)
     \prod_i H(\xi\alpha_i)
         =(-1)^e\xi^{-e} V(R).
\]
Take the product over the \(m\) roots of \(\xi^m=-1\), all nonidentity \(q\)-th roots since \(2m\mid q\).
The first parenthesis gives \(W_m(R)^2\) because
\(\prod_{\xi^m=-1}(\xi\alpha_i-\alpha_l)=(-1)^m(\alpha_i^m+\alpha_l^m)\) and the pairs are ordered.
The product of the second factors is an integer by symmetry in both root sets.
Thus \(W_m(R)^2\mid V(R)^m\), giving (10) by (9).

For the prime support, (6) has the explicit form
\[
 V_j(F)=\prod_{i=1}^b
       \left(1-2^{(i+j)/\gcd(i,j)}\right)^{q\gcd(i,j)}.               \tag{11}
\]
Indeed \(\beta^q\) runs through the \(j\)-th roots of two, each \(q\) times.
Writing \(g=\gcd(i,j)\), the \(i\)-th powers of these \(j\) roots run through the roots of \(X^{j/g}-2^{i/g}\), each \(g\) times.
Evaluating this polynomial at \(1/2\) and multiplying by \(2^{j/g}\) proves (11).
Since \(V(R)\mid V(F)\), the claimed restriction on prime divisors follows.
The bounds so obtained allow nontrivial discriminant quotients and do not determine the selection within a cluster.

## Assessment history

### Decision counts

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:00 |
| status | proved |
| reason | I accept the counts because the error in each separate norm is small enough to force the exact integer ratios, including for large extension degrees. The signs and divisibility conditions leave open which roots belong to a given factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Counting separately at each exterior radius and extending the range of degrees. |
| statement | [Counts](#counts) | The disk assertion, counts, total measure, irreducible factors and all additional sign, square, discriminant and prime restrictions (1)–(11). |
| argument | [Locations](#geometry) | Separation, disk bounds and the exact number of circle roots. |
| argument | [Means](#means) | Discriminant and power sums with the dependence on the degree retained. |
| argument | [Norms](#norms) | Divisibility, the separate integer restrictions and rounding at all radii. |
| argument | [Real roots](#real) | Reciprocal factors, both signs and the endpoint congruence. |
| argument | [Squares](#squares) | The product over inverse pairs and its trace parity. |
| argument | [Rotations](#rotations) | Discriminant quotients after squaring, divisibility and prime support. |
| dependency | [Selection](Yin_C_G0964_v1.md#statement) | Parameter conventions and reciprocal polynomial. |
| dependency | [Reduction](Yin_C_G0964_v1.md#lift) | Simple roots from the full reduction. |
| dependency | [Norm bound](Yin_C_G0964_v1.md#torsion) | Excluding a nontorsion factor on the unit circle. |
| dependency | [Determinant](Yin_C_G0964_v1.md#upper) | Taking separate integral norms. |
| dependency | [Measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure by the exterior roots. |
| support | [Rouché](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Attribution of the disk comparison with multiplicities. |
| support | [Localization](Yin_C_G0877_v1.md#singular-test) | Comparing a norm with the logarithmic mean. |
| support | [Energy](Yin_C_G0390_v1.md#argument) | Regularizing the sum over ordered pairs. |
| review | [R2564](../audits/reviews/Yin_R_G2564_v1.md#finding) | Isolated independent review of the full range of degrees, (1)–(11), all signs and the restrictions on discriminants. |

## Current assessment

[Selected decision](#decision-counts)
