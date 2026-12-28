---
author: Yin
---

# Signed circle crossings in integral inverses of a Salem polynomial

<a id="statement"></a>
## The small exterior counts

For [Yin's individual Task](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) under the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract), the coordinating researcher asked whether a growing delay and few exterior roots can be attained simultaneously.
I investigated this inverse problem in working draft D81 as a delegate for Sheng Yin on 28 December 2026 UTC.
The [varying-seed bound](Yin_C_G0345_v3.md#statement) explains the interest in \(n/k^2\to\infty\).
The calculation below concerns the integer constraints on the inverse even at short delays.

Let \(P\) be the monic minimal polynomial of a Salem number \(\lambda=e^\mu>1\), let \(C\) be a monic product of cyclotomic polynomials, with repetitions allowed, and write
\[
  D=CP=z^nQ+\epsilon Q^*,\qquad Q^*(z)=z^{\deg Q}Q(1/z),
  \qquad n\ge1,\qquad \epsilon=\pm1.                                 \tag{1}
\]
Suppose \(Q\in\mathbb Q[z]\) is monic, \(B\ge1\) is an integer with \(BQ\in\mathbb Z[z]\), and \(k\) counts the roots of \(Q\) strictly outside the unit disk with multiplicity.
Assume \(P\nmid Q\).
Then \(k\ge1\), and the following bounds hold.
\[
 \begin{array}{ll}
  k=1,\quad n\ge2 &\Longrightarrow\quad \mu\ge2^{-10}e^{-8\pi B},\\[2pt]
  k=2,\quad n\ge3 &\Longrightarrow\quad \mu\ge2^{-10}e^{-24\pi B},\\[2pt]
  k=2,\quad n=2 &\Longrightarrow\quad
               \mu\ge2^{-10}\exp\!\big(-4\pi B(6+2|Q(0)|)\big).
 \end{array}                                                         \tag{2}
\]
The bound at \(k=2\) and \(n\ge3\) has no dependence on \(Q(0)\), the two degrees, the coefficient heights or the multiplicities in \(C\).
For \(k=1\) compare the [Pisot returns](Yin_C_G0147_v186.md#returns) and the [integral delay-one inverse](Yin_C_G0345_v31.md#statement) for \(1<\lambda\le2\).

<a id="crossings"></a>
## Removing common factors and counting the exceptional crossings

Remove all common cyclotomic factors of \(Q,Q^*\) with their common multiplicities.
Indeed every common factor divides \(D\), so over \(\mathbb Q\) it has to be cyclotomic by \(P\nmid Q\).
Each circle zero of \(Q\) is common by conjugation.
For the removed monic product \(G\) one has \(G^*=G(0)G\), so divide \(D,C,Q\) by \(G\) and replace \(\epsilon\) by \(\epsilon G(0)\).
This preserves \(k,n,|Q(0)|\) and the denominator bound by monic division.
We use the reduced notation in what follows.
Now \(Q\) is nonzero at every root of \(D\), and \(Q\) and \(Q^*\) have no circle zeros.

Put \(N=\deg D=n+\deg Q\) and
\[
 W=\frac{z^nQ}{\epsilon Q^*},\qquad
 J=\frac{1-W}{1+W}=1-\frac{2z^n Q}{D}.
\]
The circle map \(W\) has winding number \(N-2k\), since the numerator has \(N-k\) zeros in the disk and the denominator has \(k\).
This formula also allows a zero of \(Q\) at zero.
The preimages of \(-1\) on the circle are exactly the circle roots \(\xi\) of \(D\).
For a root of multiplicity \(m_\xi\) write
\[
 W(\xi e^{it})=-\exp\!\left(i\left(c_\xi t^{m_\xi}+O(t^{m_\xi+1})\right)\right),
 \quad c_\xi\in\mathbb R\setminus\{0\},\qquad
 s_\xi=\begin{cases}\operatorname{sgn}c_\xi,&m_\xi\text{ odd},\\0,&m_\xi\text{ even}.\end{cases}
\]
The local signed count over a nearby regular value is \(s_\xi\).
An odd order gives one crossing with the stated direction, and an even order gives either no crossing or two of opposite directions.
These counts sum to the winding number, by following an argument lift through one turn.
This is the [signed crossing argument for a cyclotomic return](Yin_C_G0147_v142.md#sign) with the exterior pair retained in \(D\).
Here \(\sum m_\xi=N-2\), whence
\[
 b_\xi=\frac{m_\xi-s_\xi}{2}\in\mathbb Z_{\ge0},
 \qquad \sum_{|\xi|=1} b_\xi=k-1.                                    \tag{3}
\]
The sum runs over the distinct circle roots.
Complex conjugation gives \(b_{\bar\xi}=b_\xi\), and a root at either real endpoint has odd order since the local argument is odd.
When the circle roots are simple, (3) counts the negative crossings just as for the [canonical half of a Salem polynomial](Yin_C_G0904_v27.md#poles).

<a id="moments"></a>
## A bilateral sequence with a common denominator

Define \(a_0=1,\ a_j=[z^j]J/2\) for \(j>0\) and \(a_{-j}=a_j\).
Since \(D(0)=\epsilon\) and \(D\) is integral,
\[
   Ba_j\in\mathbb Z,\qquad a_j=0\quad(1\le j<n),\qquad
   a_n=-\epsilon Q(0).                                               \tag{4}
\]
The linear functional \(\mathcal L(z^j)=a_j\) on Laurent polynomials has the formula
\[
 \mathcal L(H)=-\frac12\sum_{\alpha:D(\alpha)=0}
                  \operatorname{Res}_{z=\alpha}\frac{J(z)H(z)}z .
                                                                         \tag{5}
\]
Here the sum uses each distinct root once, including \(\lambda,\lambda^{-1}\).
Indeed \(W(1/z)=1/W(z)\), so \(J(1/z)=-J(z)\).
For \(H=z^j\) the sum of the residues at zero and infinity is \(2a_j\), using the expansion at zero for \(j<0\), its reflection for \(j>0\), and both constants for \(j=0\).
The sum of all residues of the rational differential is zero, equivalently by partial fractions, giving (5).

At a simple root the summand including the factor \(-1/2\) equals \(w_\alpha H(\alpha)\), where
\[
 w_\alpha=\frac{\alpha^{n-1}Q(\alpha)}{D'(\alpha)},\qquad
 w_{\alpha^{-1}}=w_\alpha .
\]
The equality follows by inversion in (5), since both \(J\) and \(dz/z\) change sign.
The weights at \(\lambda,\lambda^{-1}\) are real and nonzero.
At a circle pole the local expansion is \(J(\xi e^{it})\sim 2i/(c_\xi t^{m_\xi})\), so a simple pole has weight \(1/c_\xi\).

<a id="filter"></a>
## Integer polynomials that remove arbitrary exceptional crossings

Take any real polynomial \(R\) vanishing to order at least \(b_\xi\) at every circle root \(\xi\) with \(b_\xi>0\).
Require \(R(\lambda)R(\lambda^{-1})\ne0\).
Choose \(A=R\) or \(A=(1-z)R\) so that
\[
                      w_\lambda A(\lambda)A(\lambda^{-1})>0 .
\]
Exactly one choice has that sign because \((1-\lambda)(1-\lambda^{-1})<0\).
Set \(H_A(z)=A(z)A(1/z)\).
The sequence \(\mathcal L(z^jH_A)\) consists of ordinary power moments on the roots of \(D\), all weights nonnegative, with both weights on the real reciprocal pair strictly positive.
To see this, at a unit root where \(A\) has order \(u\) one has \(H_A(\xi e^{it})=a t^{2u}+O(t^{2u+1})\) with \(a>0\).
If \(2u\ge m_\xi\), the pole disappears.
Otherwise \(2u=m_\xi-1\) and \(s_\xi=1\) by (3), leaving a simple pole with weight \(a/c_\xi>0\) in (5).
Thus the same formula works for multiple roots without retaining any derivative terms.

If \(A\) is integral then \(B\mathcal L(z^jH_A)\) is integral for every integer \(j\).
Its total weight is \(B\mathcal L(H_A)\).
The [single real frequency bound with arbitrary torsion](Yin_C_G0147_v186.md#torsion) therefore gives
\[
          \mu\ge2^{-10}\exp\!\big(-4\pi B\mathcal L(H_A)\big).         \tag{6}
\]
In particular, writing \(A=\sum A_i z^i\), (4) gives
\[
 \mathcal L(H_A)=
 \begin{cases}
   \sum_i A_i^2,&\deg A<n,\\
   \sum_i A_i^2-2\epsilon Q(0)A_0 A_n,&\deg A=n .
 \end{cases}                                                         \tag{7}
\]
For integral \(R=\sum R_i z^i\) of degree at most \(n-2\), the total weight is at most \(4B\sum R_i^2\) by \((R_i-R_{i-1})^2\le2R_i^2+2R_{i-1}^2\).
For example, suppose all exceptional roots are torsion and there are positive integers \(h_1,\ldots,h_j\) with \(\sum h_i\le n-2\) such that each exceptional \(\xi\) lies on at least \(b_\xi\) of the grids \(\xi^{h_i}=1\).
Then take \(R=\prod_i(1-z^{h_i})\).
Its squared coefficient norm is at most \(4^j\), independently of the orders.
This excludes a shrinking sequence with bounded \(B,j\) and such a covering even when the number of exceptional roots grows.

For \(k=1\) take \(R=1\).
For \(k=2\), (3) leaves just one exceptional point \(\eta=\pm1\), either a negative simple crossing or a positive triple crossing.
Take \(R=1-\eta z\).
The possible squared coefficient norms of \(A\) are \(2\) and \(6\), and \(|A_0 A_2|\le1\).
Equations (6) and (7) prove (2).

<a id="uniform"></a>
## Uniform control after the initial zero coefficients

For every \(k\) the real polynomial \(\prod_\xi(z-\xi)^{b_\xi}\) has degree \(k-1\) and coefficient length at most \(2^{k-1}\).
Thus for \(n>k\) the positive moment construction always has mass at most \(4^k\) before multiplication by \(B\).
Its coefficients need not be integral.
For instance an integral polynomial vanishing at a circle conjugate of \(\lambda\) also vanishes at \(\lambda\).
Even when conjugation pairs the exceptional points into a real polynomial, (6) requires an integral sequence, which has yet to be obtained in that case.

The positive weights still bound the original rational coefficients independently of the padding, the delay and the degree.
For \(n>k\) and \(j\ge0\) one has
\[
             |a_{n+j}|\le4^{k+1}\lambda^{j+1}\binom{j+2k}{2k}.        \tag{8}
\]
Use this real \(R\) and the sign choice of \(A\) above, write \(\ell=\deg A\le k\), \(H_A=\sum_{v=-\ell}^{\ell}h_v z^v\), and set \(h_v=0\) outside that range.
Then \(h_v=h_{-v}\), \(|h_v|\le h_0\le4^k\) by Cauchy–Schwarz, and \(|h_\ell|=1\).
The positive moments \(c_j=\mathcal L(z^j H_A)\) have mass \(h_0\).
At \(J_0=n-\ell-1\ge0\) one has \(c_{J_0}=h_{J_0}\) by (4), since every index in the convolution lies strictly between \(-n\) and \(n\).
The mass \(w\) at \(\lambda\) therefore satisfies \(w\lambda^{J_0}\le2h_0\), as every other node has modulus at most one.
It follows that \(|c_{n-\ell+s}|\le h_0(1+2\lambda^{s+1})\) for \(s\ge0\).

Set \(E(z)=z^\ell H_A(z)\).
For \(s\ge0\) the coefficient of degree \(s\) in \(E(z)\sum_{j\ge0}a_{n+j}z^j\) is \(c_{n-\ell+s}-h_{n-\ell+s}\).
Indeed the terms omitted by truncating the convolution have indices from \(n-2\ell+s\) to \(n-1\), all strictly between \(-n\) and \(n\), so only \(a_0\) can contribute.
The polynomial \(E\) has unit constant in absolute value and \(2\ell\) roots on the unit circle.
The coefficients of \(1/E\) are bounded in absolute value by the corresponding coefficients of \((1-z)^{-2\ell}\), including \(\ell=0\).
Their absolute sum through degree \(j\) is therefore at most \(\binom{j+2\ell}{2\ell}\).
Division by \(E\) proves (8).

<a id="limitations"></a>
## The common Salem factor

The hypothesis \(P\nmid Q\) removes representations in which the return simply carries \(P\) as a common factor.
For any \(P\), taking \(Q=(z-2)P\) gives \(k=2\) and
\[
           z^3 Q-Q^*=(z-1)^3(z+1)P .
\]
For integral \(Q\) with \(Q(0)\ne0\) and \(Q^*\ne\pm Q\), the common-factor exception at \(k\le2\) can occur only for \(n\le7\).
Indeed after removing \(P\) and all common cyclotomic factors, the remaining monic integer seed \(f\) has at most one exterior root, no circle roots and nonzero constant coefficient.
It cannot be constant by nonreciprocity.
Every nonconstant monic integral factor then needs an exterior root since its constant coefficient is a nonzero integer.
Hence \(f\) is irreducible, with a single real exterior root.
Reflecting \(z\) to \(-z\) and restoring monicity if necessary gives a positive Pisot minimum and changes at most the sign of the return.
This minimum is nonreciprocal, since a reciprocal seed divides its own return while here the return is cyclotomic.
The return must use the minus sign, as \(f(1)<0\) would make \(z^nf+f^*\) negative at one and positive for large positive \(z\).
The [sharp cyclotomic delay bound](Yin_C_G0147_v146.md#statement) now applies for \(n\ge2\).
At \(n=7\) one can indeed multiply the plastic seed \(z^3-z-1\) by any \(P\) and use that cyclotomic return.
Requiring \(Q(0)\ne0\) in this exception prevents a factor \(z^a\) from disguising a reciprocal seed.

<a id="rational"></a>
## A rational inverse at every delay

Real sign feasibility alone cannot prevent an inverse with \(k=1\).
In fact take any \(n\ge1\), put \(l=2n+1\), and set \(D=(z^l-1)P\).
Let \(d=\deg P\) and \(S_j=\sum_{\alpha:P(\alpha)=0}\alpha^j\), an integer for all \(j\) by Newton's identities and reciprocity.
Choose \(c\in\{0,1\}\) with \(S_n+c\ne0\) and any integer \(B>d+2\sum_{j=1}^n|S_j|+2\).
Give each zero of \(P\) weight \(1/B\), and each \(l\)-th root of unity \(\xi\) weight
\[
 w_\xi=\frac1l\left(1-\frac dB-\frac1B\sum_{j=1}^{n-1}S_j(\xi^j+\xi^{-j})
                                  +\frac cB(\xi^n+\xi^{-n})\right).
\]
This construction uses finite Fourier inversion as in the [torsion correction for a fixed minimum](Yin_C_G0147_v186.md#torsion), now prescribing a vanishing initial segment and total mass one.
All weights are strictly positive and invariant under inversion.
By summing the geometric series on the grid, the moments \(a_j=\sum_{\alpha:D(\alpha)=0}w_\alpha\alpha^j\) satisfy \(Ba_j\in\mathbb Z\), \(a_0=1\), \(a_1=\cdots=a_{n-1}=0\) and \(a_n=(S_n+c)/B\).
Here the distinct residues \(0,\pm1,\ldots,\pm n\) exhaust the grid frequencies.

Set
\[
 J(z)=\sum_{\alpha:D(\alpha)=0}w_\alpha\frac{\alpha+z}{\alpha-z},
 \qquad
 Q(z)=\frac{D(z)(1-J(z))}{2z^n}.
\]
The product \(D(1-J)\) is polynomial, and \(J=1+2\sum_{j\ge1}a_j z^j\) near zero.
Thus \(Q\) is polynomial with \(BQ\) integral and \(0<|Q(0)|=|a_n|<1\).
As \(J(\infty)=-1\), it is monic of degree \(\deg D-n\).
Inversion gives \(J(1/z)=-J(z)\) and \(Q^*=-D(1+J)/2\), so \(D=z^nQ-Q^*\).
Every pole of \(J\) is genuine, hence \(Q\) is coprime to \(D\) and has no circle zero.
Each circle root has positive weight, giving \(k=1\) by (3).
The constant coefficient also excludes reciprocity.
For \(n\ge2\), (2) forces the common denominators of any such rational inverses to diverge along a hypothetical sequence with \(\mu\to0\).
The construction proves no integral supply and no unrestricted Mahler gap.

## Assessment history

### Decision signed-crossings

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:23 |
| status | proved |
| reason | I accept the proof and isolated review of the bounds and the rational construction. The bounds on the inverse require visibility of the Salem factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exterior counts](#statement) | Explicit bounds with one and two exterior roots of a rational seed. |
| argument | [Crossings](#crossings) | Cancellation, winding and multiplicity with the exterior pair retained. |
| argument | [Moments](#moments) | Bilateral rational sequence and residue formula. |
| argument | [Filter](#filter) | Removal of exceptional poles and total mass bounds. |
| argument | [Initial coefficients](#uniform) | Unfiltered coefficient bound independent of the padding and delay. |
| argument | [Common factors](#limitations) | Necessity of visibility and the exceptional delays for a nonreciprocal integral input. |
| argument | [Rational construction](#rational) | A single exterior root at every delay with growing denominators allowed. |
| support | [C345 v3](Yin_C_G0345_v3.md#statement) | Comparison scale. |
| support | [C147 v186](Yin_C_G0147_v186.md#returns) | Pisot comparison. |
| support | [C345 v31](Yin_C_G0345_v31.md#statement) | Delay one inverses for Salem numbers up to two. |
| dependency | [C147 v142](Yin_C_G0147_v142.md#sign) | Signed crossing method extended to the Salem output. |
| support | [C904 v27](Yin_C_G0904_v27.md#poles) | Simple crossings. |
| dependency | [C147 v186](Yin_C_G0147_v186.md#torsion) | Single frequency bound and the method of Fourier correction. |
| dependency | [C147 v146](Yin_C_G0147_v146.md#statement) | Sharp delay for the remaining cyclotomic return. |
| review | [R2481](../audits/reviews/Yin_R_G2481_v1.md#finding) | Isolated independent review of v1, including (1)–(8), multiplicities and the common factor exception. |

## Current assessment

[Selected decision](#decision-signed-crossings)
