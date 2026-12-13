---
author: Yin
---

# Two Frobenius probes and an archimedean probe on the full powered polynomial

<a id="statement"></a>
## A negative height sum and two tests of the input

Let \(P\in\mathbb Q[z]\) be monic of degree \(d\ge1\) with \(z^dP(1/z)=P(z)\).
Count the roots \(\alpha\) with multiplicity and write
\[
 P_{[n]}(z)=\prod_\alpha(z-\alpha^n),\qquad T_n=\sum_\alpha\alpha^n,\qquad
 \mu=\sum_\alpha\log\max(1,|\alpha|).
\]
All logarithms are natural.
The [total logarithmic measure](../tasks/Yin_T_G0002_v1.md#contract) of \(P_{[n]}\) is \(n\mu\), even in the presence of collisions.
For a rational monic polynomial this convention describes its archimedean contribution before clearing denominators.

The [construction below](#parameters) gives three rational matrices per label and an insertion tensor \(X_m\) on four sites.
At infinity and away from \(2,3\) take \(E_v=X_m\).
At \(p=2,3\) replace the distinguished matrix by the probe indexed by \(p\), giving \(E_v\) at every \(v\mid p\).
Write \(Y_v=X_m-E_v\).
For all target labels \(2\le i\le N\), all symmetric powers \(t\ge1\) and every length \(1\le m\le m_*\), put \(h=tH_i\).
Each \(E_v\) is nonzero.
With the [norms and weights below](#height), the following conclusions hold.

1. If \(P\) is integral and \(0\le\mu\le1/6\), then
   \[
   \begin{split}
    \sum_v n_v\log F_v(E_v)&\le-(\log6-6\mu-0.06)h,\\
    \sum_v n_v\log^+F_v(E_v)&\le(6\mu+0.06)h,\qquad
    \sum_v n_v\log^+F_v(Y_v)=0 .
   \end{split}                                                     \tag{1}
   \]
   In particular the saving is at least \(h\) for \(\mu\le1/32\) and at least \(h/2\) throughout the larger range.
2. If the least coefficient denominator of \(P\) is \(q^J\) for any prime \(q\) and \(J\ge1\), then
   \[
           \sum_v n_v\log F_v(E_v)\ge (6J\log q-2\log6)h>0.          \tag{2}
   \]
   This includes \(q=2,3\) and requires no bound on \(\mu\).
3. Each probe matrix has rank \(t+1\) if \(P\) has no torsion root, and rank one if it has a torsion root.
   In particular multiplying a torsion-free integral input by any nonempty product of cyclotomic polynomials preserves its measure and destroys full column rank at every positive \(t\).

The estimates concern a specified decomposition.
They give no lower bound for the geometric functional of \(X_m\).

<a id="parameters"></a>
## Choices before taking residues

Fix \(N\ge5\) and \(m_*\ge1\), both integers.
For each degree \(d\), use
\[
 L_d=\prod_{f=1}^d(2^f-1)(3^f-1),\qquad
 H_i=L_d b_i,\quad b_i\in\mathbb Z_{>0},\quad (b_i,6)=1 ,
\]
\[
 H_1\ge1000\bigl(d+L_d+1+\log(Nm_*)\bigr),\qquad
 H_{i+1}\ge100m_*H_i\quad(1\le i<N).                                 \tag{3}
\]
One may impose any additional fixed lower bounds on \(H_1\) and the successive ratios before choosing the integers, for instance by taking the least admissible \(b_i\) at each step.
The same schedule works for all polynomials of that degree.
It uses no denominator prime, denominator exponent, factorization of \(P\) or test of the size of \(\mu\).
The choice of \(L_d\) both detects torsion and controls two valuations in the [subsequent matrix argument](#torsion).

<a id="probes"></a>
## Matrices in disjoint row blocks

**Definition.**
At each label \(1\le i\le N\) use the indices \(a=0,2,3\) with \(s_0=6,\ s_2=7,\ s_3=8\) and \(n_{ia}=s_a H_i\).
Read the complete descending coefficient list of \(P_{[n_{ia}]}\), starting with its leading one.
Let \(A_{ia}\) be the first coefficient of largest absolute value and \(B_{ia}\) the first coefficient of largest positive reduced denominator, using denominator one for zero.
Set
\[
 R_{ia}=P_{[n_{ia}]}(1),\qquad
 V_{ia}=\begin{pmatrix}1&B_{ia}\\ A_{ia}&A_{ia}B_{ia}+R_{ia}\end{pmatrix}.
                                                                    \tag{4}
\]
In particular \(B_{ia}=1\) on every integral input.

Put \(u_{i0}=1\) and, for \(p=2,3\), form
\[
          \delta_{ip}=T_{p^{H_i}}-T_{p^{H_i-1}} .
\]
If \(\delta_{ip}\in\mathbb Z_{(p)}\), let \(u_{ip}\) be its unique representative modulo \(p^{2H_i}\) in \(\{1,\ldots,p^{2H_i}\}\).
In particular the zero class gives \(p^{2H_i}\).
If \(\delta_{ip}\notin\mathbb Z_{(p)}\), set \(u_{ip}=\delta_{ip}\).
Thus no zero matrix can arise from a vanishing trace difference.
This convention deliberately retains only bounded precision at the selected prime, and the zero class alone can already give a large saving.

For \(t\in\mathbb Z_{\ge1}\) let \(r=t+1\) and use the symmetric power \(\rho_t(V)\) in the basis \(e_1^{t-j}e_2^j\), \(0\le j\le t\).
Its column \(j\) consists of the coefficients of \((Ve_1)^{t-j}(Ve_2)^j\) in the commutative symmetric algebra, without any binomial normalization.
Substitution gives \(\rho_t(VV')=\rho_t(V)\rho_t(V')\) and \(\rho_t(uV)=u^t\rho_t(V)\).
The probe \(S_{ia}\) is the \(3r\) by \(r\) matrix with \(\rho_t(u_{ia}V_{ia})\) in row block \(a\) and zeros in the other two blocks, in order \(0,2,3\).
All entries are rational because the coefficients of the powers and the traces are symmetric polynomials in the original roots.
They are integral wherever the coefficients of \(P\) and the chosen scalars are integral.

<a id="tensors"></a>
## Four sites and all insertion positions

**Definition.**
Fix four distinct planar points \(A,L,M,T\).
Index the transport rows and columns by \(0,1\) in order and put
\[
 J_i=\begin{pmatrix}1&i\\i&i^2+1\end{pmatrix},\qquad
 W_i=\sum_{x,y=0}^1 (J_i)_{yx}\,
     e_x^A\otimes e_x^L\otimes e_y^M\otimes e_y^T .
\]
Attach the column of each probe at \(M\) and its row at \(T\).
For \(1\le j\le N\), let \(U_j\) be the sum of
\[
          W_b\otimes(S_{b0}-S_{bp}),\qquad
          1\le b\le j,\quad p=2,3,
\]
with a separate coordinate block labelled \((b,p)\) at \(M\) alone.
Thus \(U_j\) has dimensions \((2,2,4jr,6r)\) in the displayed site order.
For a target \(2\le i\le N\) put \(U=U_{i-1}\).
Let \(C_a=W_i\otimes S_{ia}\) occupy just the block \((1,2)\) in the format of \(U\), with zero padding elsewhere.
For a tensor \(Z\) in this format write
\[
 \mathcal I_m(Z)=\sum_{k=1}^m e_k^M\otimes
              U^{\otimes(k-1)}\otimes Z\otimes U^{\otimes(m-k)} .
                                                                    \tag{5}
\]
The position tag is a new leg at \(M\).
In particular \(X_m=\mathcal I_m(C_0)\), and \(E_v=\mathcal I_m(C_p)\) for \(v\mid p\), \(p=2,3\).
The dimensions of \(X_m,E_v,Y_v\) are
\[
             \bigl(2^m,\,2^m,\,m(4(i-1)r)^m,\,(6r)^m\bigr).
\]
Each \(C_a\) is nonzero by the upper left entry in (4) and \(u_{ia}\ne0\).
Disjoint row blocks give \(U\ne0\) and disjoint position tags give \(E_v\ne0\), including at length one.
For \(v\mid p\), \(Y_v\) is obtained from \(U_i^{\otimes m}\) by a single map at \(M\).
Keep words with exactly one block \((i,p)\) and all remaining labels strictly below \(i\), record that position and replace its block label by \((1,2)\).
This gives all \(m\) summands without a separate addition estimate.

<a id="height"></a>
## Exact local norms

Use the [Ope26k-U001 conventions](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) over \(\mathbb Q(\mathrm i)\) with \(\mathrm i^2=-1\).
The weights \(n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\) sum to one over every rational place \(v_0\).
Here \(K=\mathbb Q(\mathrm i)\), \(F_\infty\) is the Euclidean entry norm, and \(F_p\) the maximum entry norm with \(|p|_p=p^{-1}\).
All arrays are rational, so each rational place contributes once, including the ramified prime two.
Use \(\log^+0=0\).

For nonzero \(Z\), disjointness in (5) gives
\[
 \log F_v(\mathcal I_m(Z))=(m-1)\log F_v(U)+\log F_v(Z)
                         +\mathbf1_{v\mid\infty}\tfrac12\log m .      \tag{6}
\]
Every \(J_i\) has an entry one and integral entries.
At any finite prime \(\ell\),
\[
 F_\ell(C_a)=\bigl(|u_{ia}|_\ell F_\ell(V_{ia})\bigr)^t,\qquad
 F_\ell(U)=\max_{b<i,\,a=0,2,3}
                   \bigl(|u_{ba}|_\ell F_\ell(V_{ba})\bigr)^t\ge1 .  \tag{7}
\]
Indeed each symmetric power entry is a homogeneous integral polynomial of degree \(t\) and every entry of the original matrix occurs to the pure power \(t\) in an extreme column.
Within each difference the two probes have disjoint row supports, so the maximum incurs no cancellation.
At infinity the exact squared norm of \(U\) is
\[
 \sum_{b<i} F_\infty(W_b)^2
 \bigl(2F_\infty(S_{b0})^2+F_\infty(S_{b2})^2+F_\infty(S_{b3})^2\bigr).
\]
Put
\[
 D_\infty=(m-1)\log F_\infty(U)+\tfrac12\log m+\log F_\infty(C_0),
 \qquad e_{ip}=v_p(u_{ip}) .
\]
The entry one in the zeroth block ensures \(D_\infty\ge0\), even for rational input.
When \(P\) is integral at \(p=2\) or \(3\), one has
\[
                         H_i\le e_{ip}\le2H_i.                       \tag{8}
\]
In fact [C911 v1, (3)](Yin_C_G0911_v1.md#digits) with exponent \(p^{H_i-1}\) gives the trace congruence by taking the coefficient just below the leading one.
The [coefficient contraction](Yin_C_G0904_v244.md#digits) works over \(\mathbb Z_p\) also at two.
The positive representative preserves divisibility by \(p^{H_i}\) and is at most \(p^{2H_i}\).
For any rational input one still has \(e_{ip}\le2H_i\), since the exceptional branch has negative valuation.

For integral \(P\), (7) gives \(F_\ell(U)=1\) everywhere finite.
Consequently the exact sum is
\[
     \sum_v n_v\log F_v(E_v)
             =D_\infty-t(e_{i2}\log2+e_{i3}\log3).                  \tag{9}
\]
The two positive-part sums are \(D_\infty\) and zero respectively, since \(Y_\infty=0\) and every finite entry of each decomposition is integral.

<a id="archimedean"></a>
## Bounding the cost of the earlier labels

Suppose \(P\) is integral and \(\mu\le1/6\).
The coefficient one-norm of \(P_{[n]}\) is at most
\(\prod_\alpha(1+|\alpha|^n)\le2^d e^{n\mu}\).
This also bounds its value in modulus at one.
Since \(B_{ia}=1\), the maximum modulus in \(V_{ia}\) is at most \(2^{d+1}e^{s_a H_i\mu}\).
For a matrix with entries bounded by \(D\), every column of its symmetric power has coefficient one-norm at most \((2D)^t\).
Thus
\[
 \log F_\infty(S_{ia})\le
          t\bigl(\log u_{ia}+(d+2)\log2+s_aH_i\mu\bigr)+\log(t+1).
                                                                    \tag{10}
\]
For this estimate at any label \(1\le i\le N\), use \(h=tH_i\) and the unpadded \(C_a=W_i\otimes S_{ia}\), whose norm is unchanged by any subsequent zero padding.
Using \(\log(t+1)\le t\log2\), \(F_\infty(W_i)\le2(N+1)^2\) and (3), the terms other than \(t\log u_{ia}+s_a\mu h\) in the upper bound for \(\log F_\infty(C_a)\) are at most \(0.01h\).
Indeed they are at most \(t((d+3)\log2+\log(2(N+1)^2))\).
Hence
\[
 \log F_\infty(C_0)\le(6\mu+0.01)h,\qquad
 \log F_\infty(C_p)\le(s_p\mu+2\log p+0.01)h<3.6h .
\]
Here \(7/6+2\log2+0.01<2.6\) and \(8/6+2\log3+0.01<3.6\).
For \(\mu\le1/32\) both prime bounds are below \(3h\).
Returning to a target \(i\ge2\), the exact squared norm above gives \(\log F_\infty(U)\le3.6tH_{i-1}+\tfrac12\log(4N)<4tH_{i-1}\).
Thus the earlier factors cost at most \(0.04h\) even at \(m=m_*\), and \(\tfrac12\log m\le0.01h\).
This proves (1) by (8) and (9).
In particular \(h>2\log(2)/\sigma\) for both stated choices \(\sigma=1,1/2\) in their respective ranges.

<a id="denominator"></a>
## A genuine denominator at a selected or unselected prime

Let \(q^J\) be the least denominator as in (2).
The maximum \(q\)-adic coefficient modulus of \(P_{[n]}\) is \(q^{Jn}\).
Indeed the coefficient maximum is multiplicative over a splitting field with its extended absolute value.
After scaling each factor to maximum one, their reductions are nonzero and their product remains nonzero.
Applying this to linear factors gives the product of \(\max(1,|\alpha|_q)\) for \(P\), and its \(n\)-th power for \(P_{[n]}\), as in [C901 v315](Yin_C_G0901_v315.md#slopes).
No other prime occurs in a coefficient denominator.
Thus the selected \(B_{ia}\) has modulus \(q^{Jn_{ia}}\) at \(q\).
This is the use of the full list in (4).

Write \(a(q)=q\) if \(q\in\{2,3\}\), and \(a(q)=0\) otherwise.
Set \(e_{i0}=0\) and
\[
 D_q=(m-1)\log F_q(U)+t\log F_q(V_{i,a(q)}) .
\]
At \(\ell\ne q\) all \(u_{ba}\) are integral locally, even if a trace difference was kept as a rational number at \(q\).
Hence (7) gives \(F_\ell(U)=1\) and only the selected primes other than \(q\) can contribute away from \(q,\infty\).
At \(q\), (6) gives \(\log F_q(E_q)=D_q-te_{i,a(q)}\log q>0\), since \(D_q\ge6Jh\log q\).
The exact sum and positive parts are therefore
\[
 \begin{split}
 \sum_v n_v\log F_v(E_v)&=D_\infty+D_q-t(e_{i2}\log2+e_{i3}\log3),\\
 \sum_v n_v\log^+ F_v(E_v)&=D_\infty+D_q-te_{i,a(q)}\log q .
 \end{split}                                                        \tag{11}
\]
The positive-part sum for \(Y_v\) is zero if \(q\notin\{2,3\}\).
For \(q=2,3\) it equals
\[
 (m-1)\log F_q(U)+t\max\{\log F_q(V_{i0}),\,
                                  \log F_q(V_{iq})-e_{iq}\log q\}
\]
by disjoint row supports.
In particular (11) charges the selected prime exactly once.
The upper bounds on \(e_{ip}\) give (2), since \(6\log2-2\log6=\log(16/9)>0\).
The positive-part bounds of (1) need not survive, and the signed sum alone already excludes the proposed negative budget.
Clearing denominators gives a primitive integral polynomial of total measure \(J\log q+\mu\).

<a id="torsion"></a>
## Torsion and determinant valuations

The order of any torsion root of a degree \(d\) rational polynomial divides \(L_d\).
Indeed at \(p=2,3\) such a root reduces to a nonzero element of degree at most \(d\) over \(\mathbb F_p\), by its monic integral minimum.
Its order after reduction divides \(p^f-1\) for some \(f\le d\), as in the [residue exponent calculation](Yin_C_G0910_v8.md#finite-primes).
The prime-to-\(p\) part of its order survives, since a root of unity of order prime to \(p\) reducing to one must be one by the geometric sum.
The two prime-to-\(p\) parts together have least common multiple equal to the original order.
Therefore \(R_{ia}=0\) for every \(i,a\) in the presence of torsion, and \(R_{ia}\ne0\) for every \(i,a\) otherwise.
Since \(\det V_{ia}=R_{ia}\) and \(V_{ia}\) contains a one, its rank is respectively one or two.
An invertible matrix induces an invertible symmetric power, whereas a rank-one map has image a line whose degree-\(t\) symmetric power is again a line.
This proves the rank assertion since \(u_{ia}\ne0\) and \(t+1>1\).

For integral \(P\) without torsion and \(\mu\le1/6\) we also have
\[
                   0\le v_p(R_{ia})<0.4H_i
                 \qquad (p=2,3,\ a=0,2,3).                         \tag{12}
\]
Each root is a unit at both primes since \(P\) has constant term one.
Its reduction satisfies \(\alpha^{L_d}\equiv1\) at both primes by the same residue field argument.
The quotient of \(1-\alpha^{s_a L_d b_i}\) by \(1-\alpha^{s_a L_d}\) is a geometric sum reducing to \(b_i\), a unit by (3).
Multiplying over all roots gives
\[
 v_p(R_{ia})=v_p(P_{[s_a L_d]}(1))
 \le\frac{d\log2+8 L_d/6}{\log p}
 \le d+2L_d<0.4H_i .
\]
For the smaller range \(\mu\le1/32\) even the direct bound
\((d\log2+8H_i/32)/\log2<0.4H_i\) suffices.

<a id="example"></a>
## An integral example with positive measure

Take Lehmer's polynomial from [McM02, Table 6, printed p. 180, row 1](../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum).
Only the identification is taken from the table.
The exact calculation is
\[
 z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1=z^5 f(z+z^{-1}),\qquad
 f(x)=x^5+x^4-5x^3-5x^2+4x+3 .
\]
At \(-2,-3/2,-1,0,1,2\) the respective values are \(-1,3/32,-1,3,-1,-1\), and \(f(73/36)=3275389/60466176>0\).
Thus four roots are strictly between \(-2\) and \(2\) and one is in \((2,73/36)\).
Modulo two \(f\) has no linear factor and its remainder modulo \(x^2+x+1\) is \(x\).
This proves irreducibility in degree five.
At an interior real embedding \(x^2-4<0\), so the quadratic lift is irreducible over the trace field.
The resulting minimum has one exterior root \(e^\mu\), with \(2+\mu^2\le2\cosh\mu<73/36=2+(1/6)^2\), hence \(0<\mu<1/6\).
The uniqueness of the largest modulus preserves degree under every positive power, since any embedding fixing that power fixes the exterior root.
Multiplication by \(z+1\) gives the same positive measure and the rank-one case, using the new degree in (3).
The wider range of (1) permits this comparison without assuming the existence of integral examples of arbitrarily small positive measure.

<a id="scope"></a>
## Origin and scope of the comparison

This proof draft is a project deduction by Yin's research delegate on 2026-12-13 UTC for [S14](../strategies/Yin_S_G0014.md#placewise-adelic-gluing) and the [unrestricted question](../tasks/Yin_T_G0001_v1.md#contract).
The [general matrix tests in v1](Yin_C_G0928_v1.md#statement) were developed separately and are not premises here.
The [prescribed traces in C910 v6](Yin_C_G0910_v6.md#range) show why a denominator need not appear in a finite prefix.
The [protected evaluations in draft v15](Yin_C_G0910_v15.md#statement) and [linear observation test in v16](Yin_C_G0910_v16.md#filters) are additional comparisons.
The selection of \(B_{ia}\) examines all powered coefficients and detects a single denominator prime by its actual valuation.
The cyclotomic test applies also to the [padded families of C147 v125](Yin_C_G0147_v125.md#tests).
It distinguishes torsion, leaving products of several nontorsion factors outside that distinction.

The placement and insertion adapt OpenAI, [Ope26l, 11 December 2026 edition](../audits/literature/Ope26l/readme.md), §§11.2–11.3, printed pp. 50–53, especially (11.3) and (11.6).
The [inspection record](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) checks Lemma 9.2 and Propositions 9.3–9.4 on pp. 43–45 conditional on Theorem 9.1, which uses [Ope26k, Theorem A.1](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001).
It records statement and mechanism reading for Theorem 2.1 and §§10–13.
The existence proof in Ope26k and the full assembly in Ope26l remain unaudited here.
Equations (1)–(12) use elementary estimates and the indicated power congruence, independently of these functional existence statements.

<a id="order"></a>
## Order of choices for the comparison with integral matrices

To compare with Ope26l, Theorem 2.1, pp. 9–10, fix its initial constants first, including its Witt length, degree and jet constants, with three alternatives, \(T_0=1\) and \(\zeta=1/2\).
After its integer \(k\) choose an aspect bound of three and a tuple bound \(1+12(4k+1)\).
Allow its prescribed list length, spacing, height threshold and slot cap before (3), increasing \(N\) to at least five for the four-site test.
For integral inputs with \(\mu\le1/6\) take the source heights \(5H_i/4\) and its matrix parameter \(T=t\).
The single-label maximum entry bounds in (10) are below \(3t(5H_i/4)\) in logarithms, and the weighted sum of the local minimum log norms is at most \((6\mu+0.01-\log6)h\) by the same place choices as (9).
This beats the required saving \(\zeta t(5H_i/4)\).
The rank and disjoint support hypotheses hold in the absence of torsion.
For example encode the twelve integer entries of \(u_{ia}V_{ia}\) over all three alternatives by signed digits in base \(\lceil\exp(H_i/k)\rceil\), including that base as one coordinate.
The bounds with \(t=1\) allow \(4k+1\) digits per entry, padded by zeros, and the base is at most \(\exp(2H_i/k)\) after increasing the initial threshold.
These tuples are fixed before \(t\), and a certificate prime tending to infinity comes after all characteristic-zero data for that \(t\).
The construction supplies no polynomial Witt certificate of the required degree and jet order in (2.2).
Theorem 2.1 is used only to specify the comparison, with no inference from its incompatibility conclusion.
The trace exponents and the preliminary work on the entire degree-\(d\) list can be very large.
No bound on that work or on \(d\) in terms of \(1/\mu\) is used.

## Assessment history

The coordinating agent verified the [R1672 digest](../audits/reviews/Yin_R_G1672_v1.md#finding) against the text preceding this history with one terminal line break and the two later bold definition labels omitted.
Those labels in the [probe](#probes) and [tensor](#tensors) sections account for the difference noted in [R1680](../audits/reviews/Yin_R_G1680_v1.md#finding) and [R1683](../audits/reviews/Yin_R_G1683_v1.md#finding).
The constructions and their scope are unchanged.

### Decision powered-coefficient-probes

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:25 |
| status | proved |
| reason | Retaining the extremal coefficients of the complete powered lists makes the local denominator visible. The height calculation is uniform at the indicated powers, while the determinant vanishes on the specified torsion control. As R1672 notes, padding with an odd number of factors z minus one changes reciprocity, although the torsion rank calculation still applies. These probes alone give no recovery map. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Height comparison](#statement) | (1)–(12), precise numerical ranges, denominator reversal, rank assertion and limitations. |
| argument | [Parameters](#parameters) | Degree-dependent lower thresholds, prime powers and spacing. |
| argument | [Matrices](#probes) | Coefficient selection, exact residue branches, ranks and symmetric powers. |
| argument | [Tensor](#tensors) | Site assignments, formats, position tags and single-point extraction of the difference from the enlarged stack. |
| argument | [Norms](#height) | All places, both positive sums, disjoint supports and normalizations. |
| argument | [Size](#archimedean) | Archimedean and earlier-label terms including the constants. |
| argument | [Denominator](#denominator) | Gauss norm, arbitrary single prime including two and three and distinction from the primitive normalization. |
| argument | [Torsion](#torsion) | Degree-only torsion coverage, rank and valuations for later comparison. |
| argument | [Example](#example) | Degree ten, exact signs, irreducibility, degree preservation and the degree-eleven control. |
| argument | [Choice order](#order) | Rank conditions and digit count for comparison only. No polynomial certificate. |
| dependency | [C911 v1](Yin_C_G0911_v1.md#digits) | Full power congruence and trace coefficient. |
| dependency | [C904 v244](Yin_C_G0904_v244.md#digits) | Local coefficient contraction at the two primes. |
| dependency | [C901 v315](Yin_C_G0901_v315.md#slopes) | Gauss product calculation. |
| dependency | [C910 v8](Yin_C_G0910_v8.md#finite-primes) | Residue degree and exponent. |
| support | [McM02](../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum) | Identification of the input only. |
| support | [Ope26k](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) | Norm and place conventions. |
| support | [Ope26l](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) | Height hypotheses and insertion model only. |
| review | [R1672](../audits/reviews/Yin_R_G1672_v1.md#finding) | Independent whole proof, exact thresholds, arithmetic, examples and conditional source boundaries. |

## Current assessment

[Selected decision](#decision-powered-coefficient-probes)
