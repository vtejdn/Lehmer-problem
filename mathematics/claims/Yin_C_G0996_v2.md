---
author: Yin
---

# Weighted sums of \(\log|\tan(\pi r x)|\) on finitely many frequency bands

<a id="origin"></a>
## Motivation and origin

On 30 December 2026 UTC I developed this argument as a research delegate for Sheng Yin in [the study of two rotations with cyclotomic cofactors](../strategies/Yin_S_G0068.md#product-order), under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [projection in C979 v10](Yin_C_G0979_v10.md#projection) bounds the joint height from below by half the integral of the absolute value of a sum of logarithms.
In [C979 v12](Yin_C_G0979_v12.md#fourier) an independent variable separates the odd harmonics of a binomial logarithm.
In one variable the harmonics overlap, even for frequencies between \(R\) and \(2R\).

I first treated that interval using the signed progressions given by the inverse Littlewood theorem.
I compared their grids on [arcs about reduced fractions](Yin_C_G0979_v12.md#arcs).
For a wider interval the main research agent proposed grouping all odd multiples of the selected harmonic and recovering the original Fourier sum from this group by Möbius inversion.
The main research agent also proposed merging bands with bounded ratios of left endpoints along a subsequence and using the first band carrying a positive power of the total weight.
Here I use the last band carrying such a power and retain both harmonic weights when estimating intersections of grids.
This allows the number of harmonics tested to grow as a fixed power of the weight along the subsequence, even when the ratios between successive scales tend to infinity arbitrarily slowly.
The main research agent added (3a) using the [grouped derivative estimate](Yin_C_G0979_v13.md#statement) after [R2842](../audits/reviews/Yin_R_G2842_v1.md#finding).

<a id="statement"></a>
## Growth on a bounded number of bands

Fix an integer \(b\ge1\) and a real \(C_0\ge2\).
Let \(a\) be a nonzero finitely supported function on \(\mathbb Z\) with nonnegative integer values.
Assume its support is covered by at most \(b\) intervals \([R_j,C_0R_j]\) with \(R_j>0\).
The frequencies can have either parity and there is no restriction on the gaps between intervals.
Write \(\mathbb T=\mathbb R/\mathbb Z\) with probability Haar measure, \(e(x)=\exp(2\pi i x)\), and \(\|x\|_{\mathbb T}\) for the distance to the nearest integer.
Use natural logarithms and put
\[
 \lambda=\sum_r a_r,\qquad N=\sum_r a_r^2,\qquad
 A(x)=\sum_r a_r e(rx),\qquad
 G(x)=\sum_{r\in\operatorname{supp}a}a_r\log|\tan(\pi r x)|.
\]
Values at the finitely many singular points are immaterial.
All function norms below are on \(\mathbb T\) unless a sequence norm is indicated.

For every fixed \(K>0\) and all sufficiently large \(N\) in terms of \(b,C_0,K\),
\[
 \boxed{\quad \|A\|_1\le K\log N
        \quad\Longrightarrow\quad
        \|G\|_1\asymp_{b,C_0,K}(\log N)^2 .\quad}                       \tag{1}
\]
Uniformly in the intervals, the occupied frequencies and the weights, with only \(b,C_0\) fixed,
\[
                 \boxed{\quad\frac{\|G\|_1}{\log\lambda}
                        \longrightarrow\infty
                        \quad(\lambda\to\infty).\quad}               \tag{2}
\]
If the distinct [placements of C979 v10, (1)–(4)](Yin_C_G0979_v10.md#statement) have such a cover, the joint height of the two polynomial rows satisfies
\[
                    \frac{h-\mu}{\log\lambda}\longrightarrow\infty
                    \quad(\lambda\to\infty).                          \tag{3}
\]
Here \(\lambda\) counts multiplicities and \(\mu\) is the total natural logarithmic Mahler measure of the input polynomial, including the leading coefficient.
The [application to shrinking strict records](#height) gives the substitution.
Write \(A_0,B_0\) for the two polynomial rows and \(C=(A_0+B_0)/2\) in that construction.
Under the same covering hypothesis, if \(\mu=O(\log\lambda)\) and \(\lambda\to\infty\), then
\[
                        \boxed{\quad m(C)/\log\lambda\to\infty .\quad}  \tag{3a}
\]
This holds in particular on all shrinking strict records with these placements.

<a id="multiples"></a>
## Grouping the multiples of an odd harmonic

We may replace each \(R_j\) by \(\max(1,R_j)\) because the support consists of positive integers.
For functions on the circle write \(\widehat f(n)=\int_{\mathbb T} f(x)e(-nx)\,dx\), so \(\widehat A(n)=a_n\).
The [Fourier series of the binomial logarithm](Yin_C_G0147_v130.md#coordinates) and subtraction of its translate by \(1/2\) give, as in [C979 v10, (9)](Yin_C_G0979_v10.md#projection),
\[
 G(x)=-\sum_{\substack{q\ge1\\q\ {\rm odd}}}
                    \frac{A(qx)+\overline{A(qx)}}q
                  \qquad\text{in }L^2(\mathbb T).                  \tag{4}
\]
Indeed \(|(1-e(t))/(1+e(t))|=|\tan(\pi t)|\), and integer dilation preserves Haar measure.
The odd index in (4) comes from subtraction before dilation by \(r\).

In particular the upper bound in (1) follows by summing through \(q\le N^2\) at cost at most \(2(1+2\log N)\|A\|_1\).
For each \(r\), Parseval bounds the omitted tail by \((2\sum_{q>N^2}q^{-2})^{1/2}\ll 1/N\) in \(L^2\), so the total tail costs \(O(\lambda/N)=O(1)\) in \(L^1\).
Here and below integrality and nonnegativity give \(\lambda\le N\le\lambda^2\).

To separate the harmonics, first consider a single interval \([R,CR]\) with \(R\ge1\) and \(C\ge2\).
For each \(C\) fix smooth real functions \(0\le\psi,\chi\le1\) with
\[
 \begin{aligned}
 &\operatorname{supp}\psi\subset(1/2,2C),\qquad
                  \psi=1\ \text{on }[3/4,3C/2],\\
 &\operatorname{supp}\chi\subset(3/4,3C/2),\qquad
                  \chi=1\ \text{on }[1,C].
 \end{aligned}
\]
Let \(T_m\) have multiplier \(\psi(n/(mR))\) for each positive integer \(m\), and let \(U\) have multiplier \(\chi(n/R)\).
Their kernels have \(L^1\) norms bounded in terms of \(C\).
In fact the kernel \(K_m\) of \(T_m\) satisfies
\[
 |K_m(x)|\ll_C\min\left(mR,\frac1{mR\|x\|_{\mathbb T}^2}\right).      \tag{5}
\]
The first bound sums the coefficients, and multiplying the kernel by \((1-e(x))^2\) replaces them by \(O_C(mR)\) second differences of size \(O_C((mR)^{-2})\).
Use \(|1-e(x)|\ge4\|x\|_{\mathbb T}\) and split the integral at \(1/(mR)\).
The proof for \(U\) is the same at scale \(R\).
This is the [smooth multiplier estimate of C147 v134](Yin_C_G0147_v134.md#scales).

Write \(\mathcal L=\{\ell\in\mathbb Z:1\le\ell<2C,\ \ell\ {\rm odd}\}\) and put
\[
 B(x)=-T_1G(x)=
       \sum_{\ell\in\mathcal L}\frac1\ell
            \sum_r a_r\psi(\ell r/R)e(\ell r x).
\]
For odd \(m\), all the terms of (4) with \(m\mid q\) contribute exactly \(B(mx)/m\) to \(-T_mG\).
In detail, if
\[
 \begin{aligned}
 \mathcal Q_m&=\{q\in\mathbb Z:q\text{ odd},\ m/(2C)<q<2Cm,\ m\nmid q\},\\
 F_{m,q}(x)&=\sum_r a_r\psi(qr/(mR))e(qrx),
 \end{aligned}
\]
then
\[
              -T_mG(x)=\frac{B(mx)}m+
                           \sum_{q\in\mathcal Q_m}\frac{F_{m,q}(x)}q. \tag{6}
\]
The support of \(\psi\) removes all nonpositive frequencies and gives both bounds on \(q\).
For \(q=m\ell\) the argument of \(\psi\) is \(\ell r/R\), which proves the grouping even when different pairs give the same frequency.

<a id="recovery"></a>
## Recovering the original Fourier sum

Let \(\mu_{\rm M}\) denote the Möbius function.
The inversion used in [C147 v134](Yin_C_G0147_v134.md#scales) here takes the form
\[
              A=U\left(\sum_{\ell\in\mathcal L}
                            \frac{\mu_{\rm M}(\ell)}{\ell}
                                     B(\ell\,\cdot)\right).           \tag{7}
\]
For a positive integer \(n\) with \(\chi(n/R)\ne0\), every contributing factorization \(n=\ell j r\) has \(\ell,j\) odd and \(r\) in the support of \(a\).
It satisfies \(\ell j<3C/2\) and \(R\le n/\ell<3CR/2\), so both factors are in \(\mathcal L\) and \(\psi(n/(\ell R))=1\).
Thus the coefficient before applying \(U\) at this \(n\) is
\[
       \sum_{\substack{s\mid n\\s\ {\rm odd}}}
                  \frac{a_{n/s}}s\sum_{\ell\mid s}\mu_{\rm M}(\ell)
         =a_n .
\]
The inner sum vanishes for \(s>1\) by expanding the product of \(1-1\) over its distinct prime divisors.
The multiplier of \(U\) equals one on the support of \(a\).
For instance, take \(C\ge3\), an integer \(R\) and support \(\{R,3R\}\).
At frequency \(3mR\) the harmonics \(m\) and \(3m\) both contribute to (6).
Here \(\widehat B(3R)=a_{3R}+a_R/3\), and (7) subtracts \(\widehat B(R)/3=a_R/3\) at \(3R\).
The kernel bounds and invariance under dilation in (7) give
\[
                       \|A\|_1\ll_C\|B\|_1\ll_C\|G\|_1.              \tag{8}
\]

<a id="bands"></a>
## Separating the bands and choosing a scale

Consider any sequence with \(N\to\infty\) in the setting of (1) and (2).
Order the left endpoints of the covering intervals and pass to a subsequence with a fixed number of intervals on which each ratio of successive left endpoints has a limit in \([1,\infty]\).
Merge consecutive intervals when these ratios have finite limits.
The product of the ratios within each group stays bounded.
We can therefore cover each group by \([R_j,CR_j]\) with its first left endpoint \(R_j\) and a single fixed \(C\ge2\) for the sequence.
The successive ratios \(R_{j+1}/R_j\) now tend to infinity.
After omitting empty intervals and passing to a further subsequence we have \(s\le b\) nonempty pairwise disjoint bands.
Write \(a^{(j)}, A_j,G_j,N_j,\lambda_j\) for the corresponding restrictions and sums, so that \(N=\sum_j N_j\).
Use \(T_m^{(j)}\) for \(T_m\) at scale \(R_j\).

On this subsequence we have \(\|A\|_1\ll_{b,C}\|G\|_1\).
Indeed \(T_1^{(j)}G_k=0\) for \(k>j\) eventually, since all positive frequencies of \(G_k\) are at least \(R_k\).
For \(k<j\), the only terms of (4) contributing to \(T_1^{(j)}G_k\) have
\[
                    \frac{R_j}{2CR_k}<q<\frac{2CR_j}{R_k}.
\]
The sum of \(1/q\) on this interval is bounded in terms of \(C\), and each \(T_1^{(j)}(A_k(q\,\cdot))\) has norm at most \(O_C(\|A_k\|_1)\) in \(L^1\).
Hence (8) on band \(j\) gives
\[
 \|A_j\|_1\ll_C\|T_1^{(j)}G_j\|_1
             \ll_C\|G\|_1+\sum_{k<j}\|A_k\|_1.
\]
Induction and summation give the comparison.

To prove the uniform lower bound in (1), suppose there were a sequence with \(N\to\infty\), \(\|A\|_1\le K\log N\) and \(\|G\|_1=o((\log N)^2)\).
Use the preceding subsequence and pass further so that each \(\log N_j/\log N\) has a limit.
At least one limit equals one since \(\max_j N_j\ge N/b\).
Take \(i\) to be the last index with a positive limit and fix \(\alpha>0\) equal to half that limit.
Set \(W=N_i\), \(R=R_i\), \(T_m=T_m^{(i)}\), and \(B=-T_1G_i\).
Eventually \(N^\alpha\le W\le N\), and the later bands satisfy
\[
         \left\|\sum_{j>i}G_j\right\|_2
           \ll\sum_{j>i}\lambda_j\le\sum_{j>i}N_j\le W^{o(1)}
\]
by dilation invariance and square integrability of the single logarithm.
Eventually \(\psi(n/R)\) equals one throughout band \(i\) and vanishes on all the other bands.
Hence \(T_1 A=A_i\) and \(\|A_i\|_1\ll_C K\log N\).
In the rest of the contradiction argument constants may depend on \(b,C,K,\alpha\), with all four fixed before taking the limit.

<a id="mass"></a>
## Large values on one progression grid

Set \(D=\{x:|A_i(x)|\ge\sqrt W\}\).
We have
\[
 |D|\ll W^{-1/2}\log N,\qquad
 \|\widehat{A_i1_D}-a^{(i)}\|_{\ell^2}^2
       =\int_{\mathbb T\setminus D}|A_i|^2
       \le \sqrt W\,\|A_i\|_1 .
\]
Apply [Alsalem, Als26, arXiv 2612.03970v2, Proposition 2.8, p. 7](../audits/literature/Als26/Yin_U001.md#outer) to \(A_i1_D\) with the integer sequence \(a^{(i)}\) and an initial half-line containing its support.
The squared error there is bounded by the full squared error, so
\[
        \int_D |A_i|\ge \frac1{64\pi}
          \log\frac{W}{64(1+\sqrt W\,\|A_i\|_1)}\gg\log N .
\]
The last comparison uses \(\log W\ge\alpha\log N\) and \(\|A_i\|_1\ll\log N\).
In (7) for band \(i\), the part of \(B\) where \(|B|<W^{1/3}\) contributes at most \(O_C(W^{1/3})\) pointwise, by the kernel norm of \(U\).
Its integral in absolute value on \(D\) is \(O(W^{-1/6}\log N)\).
Applying the \(L^1\) bound in (7) to the rest gives
\[
                \int_{\{|B|\ge W^{1/3}\}} |B|\gg\log N .             \tag{9}
\]

Apply [Alsalem, Als26b, arXiv 2612.39753v1, Theorem 2.2, p. 5](../audits/literature/Als26b/Yin_U001.md#inverse) to the full finite integer sequence \(a\) with \(\eta=\alpha/8\).
Its Fourier sum has the required norm by hypothesis, with the [Fourier conventions of Als26](../audits/literature/Als26/Yin_U001.md#conventions) and \(\widehat A=a\).
Intersect each progression in the conclusion with each band.
The nonempty intersections are progressions of lengths at most \(N\).
On band \(j\) this gives
\[
 a^{(j)}=\sum_{\nu=1}^{k_j}\epsilon_{j,\nu}1_{P_{j,\nu}}+b_j,\qquad
 k_j\ll1,\quad \epsilon_{j,\nu}\in\{-1,1\},\qquad
 \sum_j\|b_j\|_{\ell^2}^2\le N^{\alpha/8}\le W^{1/8}.                \tag{10}
\]
The errors are restrictions of the same error to disjoint sets.
In particular we can use this estimate for bands with very different weights.

Put \(D_N(t)=\min(N,1/(2\|t\|_{\mathbb T}))\), with value \(N\) at integers.
For a progression \(P\) of length \(n\le N\) and positive step \(d'\), chosen arbitrarily at a singleton, and positive integers \(q,m\), we have
\[
 \left|\sum_{r\in P}\psi(qr/(mR))e(qrx)\right|
                  \ll_C\min(n,D_N(qd'x)).                           \tag{11}
\]
Indeed each initial geometric sum has this bound, and summation by parts costs at most \(\|\psi\|_\infty+\int_{\mathbb R}|\psi'|\) since the arguments of \(\psi\) increase.
Replacing the progression indicator by \(b_j\) gives an \(L^2\) norm at most \(\|b_j\|_{\ell^2}\le W^{1/16}\) by Parseval, since the frequencies \(qr\) are distinct and \(|\psi|\le1\).

Insert (10) into \(B\) on band \(i\).
The resulting error \(Z\) has \(\|Z\|_2\ll W^{1/16}\) by summing over the bounded set \(\mathcal L\).
In (9) the points where \(|Z|\ge|B|/2\) cost at most \(4W^{-1/3}\|Z\|_2^2\ll W^{-5/24}\).
Partition the remaining points of (9) by the largest modulus among the individual weighted progression sums indexed by \((\ell,\nu)\), breaking ties in a fixed order.
There are boundedly many sums, and the largest modulus is at least a fixed positive multiple of \(|B|\).
Choose a part \(E\) carrying at least a fixed positive fraction of the remaining integral and put \(g=|B|1_E\).
If \(d'\) is its progression step, put \(d=\ell d'\).
By (11) there are fixed constants \(c_1,c_2>0\) such that
\[
 \int g\ge c_1\log N,\qquad 0\le g(x)\le c_2 D_N(dx),\qquad
 E\subseteq\{\|dx\|_{\mathbb T}\le\rho\},\qquad
 \rho=c_2 W^{-1/3}.                                                  \tag{12}
\]
The chosen progression has length \(\gg W^{1/3}\) by (11) and lies in \([R,CR]\).
Its length \(n\) therefore satisfies \((n-1)d'\le(C-1)R\), so \(\ell<2C\) gives \(d/R\ll W^{-1/3}\).

<a id="arcs"></a>
## Localizing the convolutions at reduced fractions

Take \(Q=\lfloor W^{1/24}\rfloor\).
For \(1\le m\le Q\) let
\[
 E_m=\big\{x:\|mdx\|_{\mathbb T}\le\rho,\quad
                \gcd(\operatorname{nint}(mdx),m)=1\big\},
\]
where \(\operatorname{nint}\) takes the nearest integer on a real lift.
The coprimality condition is independent of the lift.
Define \(E_m^+\) by replacing \(\rho\) by \(1/(4Q)\).
These enlarged sets are disjoint for different \(m\).
In the coordinate \(dx\bmod1\), distinct reduced centers of denominators \(m,m'\) have circular distance at least \(1/(mm')\), greater than the sum of the radii \(1/(4Qm)+1/(4Qm')\).
For \(m=1\) this includes the center zero.

Eventually \(\rho\le1/(8Q)\).
For \(x\in E_m,\ y\notin E_m^+\), we have \(\|x-y\|_{\mathbb T}\ge1/(8Qmd)\).
By (5) the integral of \(|K_m|\) over displacements of at least this size is \(O_C(Qd/R)\).
Splitting \(G\) over \(E_m^+\) and its complement in the convolution and integrating in \(x\) gives
\[
 \sum_{m\le Q}\int_{E_m}|T_mG|
       \ll_C\sum_{m\le Q}\int_{E_m^+}|G|+Q^2(d/R)\|G\|_1
       \ll\|G\|_1.                                                   \tag{13}
\]

Fix an integer \(P_0\ge2\) to be chosen later.
Let \(M_0\) be the product of the primes at most \(P_0\), and set
\[
   \mathcal D=\{1\le m\le Q:(m,M_0)=1\},\qquad
   H=\sum_{m\in\mathcal D}\frac1m .
\]
All these integers are odd and \(H\gg_{P_0}\log Q\) by the terms congruent to one modulo \(M_0\).
The constants in the following error estimates are independent of \(P_0\).

For each \(m\in\mathcal D\) the support condition in (12) restricts \(g(mx)\) to the arcs \(\|mdx\|_{\mathbb T}\le\rho\).
The integral lost by imposing coprimality is at most
\[
             c_2(1-\varphi(m)/m)(1+\log N),
\]
where \(\varphi\) is Euler's totient and \(\varphi(1)=1\).
Indeed \(dx\bmod1\) is uniform, and the majorant \(c_2D_N(mdx)\) has equal integral in each of the \(m\) cells centered at the fractions of denominator \(m\).
Its total integral is \(c_2(1+\log N)\) by splitting at distance \(1/(2N)\) in the coordinate \(mdx\).
This works even if \(m\mid d\).
By counting multiples of prime divisors,
\[
 \sum_{m\in\mathcal D}\frac{1-\varphi(m)/m}{m}
       \le H\sum_{p>P_0,\ p\ {\rm prime}}\frac1{p^2}\le\frac{H}{P_0}.
\]
It follows that
\[
  \sum_{m\in\mathcal D}\int_{E_m}\frac{g(mx)}m
        \ge H\left(c_1\log N-\frac{c_2(1+\log N)}{P_0}\right).        \tag{14}
\]

<a id="grids"></a>
## Intersections of two grids with different harmonic weights

Let \(d'\) be any positive progression step and reduce \(d'/d=u/v\) to lowest terms.
For positive integers \(m,q\) write
\[
   w=\gcd(md,qd'),\qquad h_1=\frac{md}{w}=\frac{mv}{\gcd(mv,qu)},
   \qquad h_2=\frac{qd'}{w}=\frac{qu}{\gcd(mv,qu)} .
\]
Then
\[
 \begin{aligned}
 I_{m,q}(d')&=\int_{E_m}
     \min\left(\frac{D_N(mdx)}m,\frac{D_N(qd'x)}q\right)\,dx\\
 &\ll \frac{\rho\log(2N)}q+
            \frac{\mathbf1_{m\mid qu}\log(2N)}{\max(mh_1,qh_2)} .
 \end{aligned}                                                       \tag{15}
\]
To see this, multiply the integrand by \(q\) and integrate the measures of its superlevel sets from zero to \(N\).
The levels below one cost at most \(|E_m|\le2\rho\).
For \(1\le t\le N\) put
\[
                 \delta=\min(\rho,q/(2mt)),\qquad \epsilon=1/(2t).
\]
We need intersections of arcs of radii \(\delta/(wh_1)\) and \(\epsilon/(wh_2)\) centered on the grids of orders \(wh_1\) and \(wh_2\), with the first numerator coprime to \(m\).

Before imposing coprimality, the center differences are multiples of \(1/(wh_1h_2)\) modulo one, each occurring \(w\) times.
Indeed the difference homomorphism has image of order \(wh_1h_2\) by coprimality of \(h_1,h_2\), and its kernel consists of the \(w\) pairs with equal centers.
At most \(2w(h_2\delta+h_1\epsilon)\) pairs with distinct centers can meet.
Each intersection has length at most \(2\min(\delta/h_1,\epsilon/h_2)/w\).
Their total length is at most \(8\delta\epsilon\).

At a common center \(j/w\) the first numerator is \(h_1j\), so coprimality requires \((h_1,m)=1\).
Since \(h_1qu=h_2mv\), this implies \(m\mid qu\).
All common centers together contribute at most \(2\min(\delta/h_1,\epsilon/h_2)\) when this divisibility holds.
After division by \(q\) the two bounds satisfy
\[
 \frac{8\delta\epsilon}{q}\le\frac{4\rho}{qt},\qquad
 \frac2q\min(\delta/h_1,\epsilon/h_2)
                 \le\frac1{t\max(mh_1,qh_2)} .
\]
Integration proves (15).

<a id="sum"></a>
## Summing over the other harmonics

For each \(j\le i\) put \(L=R/R_j\), which is one for \(j=i\) and tends to infinity for \(j<i\).
The contributing positive odd harmonics from band \(j\) lie in
\[
                         \frac{mL}{2C}<q<2CmL .                       \tag{16}
\]
Let \(\mathcal Q_{m,j}\) consist of all positive odd integers in (16) for \(j<i\), and of those with \(m\nmid q\) for \(j=i\).
Thus \(\mathcal Q_{m,i}=\mathcal Q_m\) from (6).
In both cases \(\sum_{q\in\mathcal Q_{m,j}}1/q\ll_C1\).

For a step \(d'\) of band \(j\), sum the second term of (15) first over \(q\).
Put \(c=\gcd(m,u)\).
The divisibility \(m\mid qu\) requires \(q=(m/c)t\) for a positive integer \(t\) with \(cL/(2C)<t<2CcL\).
Since \((u,v)=1\), this gives
\[
 h_1=\frac{v}{\gcd(v,t)},\qquad h_2=\frac{tu/c}{\gcd(v,t)},\qquad
 \frac1{\max(mh_1,qh_2)}
   =\frac{\gcd(v,t)}{m\max(v,(t/c)^2u)}
   \ll_C\frac{\gcd(v,t)}{m\max(v,L^2u)} .                             \tag{17}
\]
Write \(\tau\) for the number of positive divisors.
For \(X>0\), summing the divisors of \(v\) that divide each \(t\) gives
\[
 \sum_{1\le t\le X}\gcd(v,t)
 \le\sum_{z\mid v}z\lfloor X/z\rfloor\le X\tau(v).
\]
Taking \(X=2CcL\) in this inequality bounds the sum of (17) for a fixed \(m\) by \(O_C(cL\tau(v)/(m\max(v,L^2u)))\).
For the sum over \(m\) use
\[
 \sum_{m\in\mathcal D}\frac{\gcd(m,u)}m
 \le\sum_{\substack{z\mid u\\ (z,M_0)=1}}
              \ \sum_{\substack{n\le Q/z\\ (n,M_0)=1}}\frac1n
 \le\tau(u)H .
\]
Consequently
\[
 \sum_{m\in\mathcal D}\ \sum_{q\in\mathcal Q_{m,j}}
       \frac{\mathbf1_{m\mid qu}}{\max(mh_1,qh_2)}
       \ll_C H\,\frac{L\tau(u)\tau(v)}{\max(v,L^2u)} .                 \tag{18}
\]

For \(j=i\) and \(u\le P_0\) the left side vanishes, since \(c=1\) would force \(m\mid q\).
For \(u>P_0\) use the [elementary divisor estimate of C147 v7](Yin_C_G0147_v7.md#sampling), \(\tau(n)\ll n^{1/4}\).
At \(L=1\) this bounds the right side by \(O_C(HP_0^{-1/2})\).
For \(j<i\) we allow every multiple of \(m\) in (16).
The same divisor estimate gives
\[
          \frac{L\tau(u)\tau(v)}{\max(v,L^2u)}
           \ll\frac{L(uv)^{1/4}}{\max(v,L^2u)}
           \le\frac{1}{\sqrt{Lu}} \le L^{-1/2}.
\]
The middle inequality follows by considering \(v\le L^2u\) and \(v\ge L^2u\) separately.
The factor \(L^2\) in (17) comes from both the spacing of the second grid and its harmonic weight.
It compensates for the \(O_C(cL)\) possible values of \(t\).
Summing the first term of (15) uses the bounded sum of \(1/q\) in (16).
Thus, uniformly in \(d'\),
\[
 \sum_{m\in\mathcal D}\ \sum_{q\in\mathcal Q_{m,j}} I_{m,q}(d')
   \ll_C \log(2N)(Q\rho+H\beta_j),\qquad
 \beta_j=
   \begin{cases}
           P_0^{-1/2},&j=i,\\
           (R_j/R)^{1/2},&j<i
   \end{cases}.                                                       \tag{19}
\]

<a id="lower"></a>
## The lower bound for the full sum

For \(m\in\mathcal D\) use (6) to separate the term \(B(mx)/m\) of \(-T_mG\) from band \(i\).
For \(j\le i\) the other terms are \(F^{(j)}_{m,q}/q\) with \(q\in\mathcal Q_{m,j}\), where
\[
             F^{(j)}_{m,q}(x)=\sum_r a^{(j)}_r\psi(qr/(mR))e(qrx).
\]
Use (10) in each of these terms.
For a fixed \(m\), the total of their errors has \(L^2\) norm \(O(W^{1/16})\) by (11) and the bounded sum of \(1/q\) in (16).
The later bands contribute \(T_m(\sum_{j>i}G_j)\) up to sign, of norm at most \(W^{o(1)}\) in \(L^2\) by Parseval.
The sum of the \(L^1\) costs of these two errors on the respective \(E_m\) is at most
\[
                 O\left(Q\sqrt{\rho}\,(W^{1/16}+W^{o(1)})\right)
                    =o(1).                                         \tag{20}
\]

Put \(z=g(mx)/m\le |B(mx)|/m\).
For the remaining progression terms \(V_\nu\), including their signs and factors \(1/q\), the reverse triangle inequality gives
\[
 \left|\frac{B(mx)}m+\sum_\nu V_\nu(x)\right|
 \ge z-\min\left(z,\sum_\nu|V_\nu(x)|\right)
 \ge z-\sum_\nu\min(z,|V_\nu(x)|).
\]
By (11) and (12) the integral of each minimum over \(E_m\) is \(O(I_{m,q}(d'))\) for the corresponding harmonic and progression step.
This holds for both signs in (10), including exact cancellations among terms.

There are boundedly many bands and progression terms per band.
Combining (14), (19) and (20) therefore gives a constant \(C_1\) independent of \(P_0\) such that
\[
 \begin{aligned}
 \sum_{m\in\mathcal D}\int_{E_m}|T_mG|
 &\ge c_1H\log N\\
 &\quad-C_1\log(2N)
      \left(Q\rho+H\left(P_0^{-1/2}+
                      \sum_{j<i}(R_j/R)^{1/2}\right)\right)-o(1).
 \end{aligned}
\]
First fix \(P_0\) so large that the \(P_0^{-1/2}\) term costs at most a quarter of the main term for large \(N\).
Then \(Q\rho\to0\) and every \(R_j/R\to0\) for \(j<i\).
Since \(H\gg_{P_0}\log Q\gg_\alpha\log N\), (13) gives \(\|G\|_1\gg(\log N)^2\) on this subsequence.
This contradicts the chosen sequence.
Any failure of uniformity in (1) would have supplied such a sequence, so the possible dependence of the subsequence constants on \(C,\alpha\) causes no loss in (1).

If (2) fails, there is a sequence with \(\lambda\to\infty\) and \(\|G\|_1=O(\log\lambda)\).
On the [subsequence of separated bands](#bands) we have \(\|A\|_1\ll_{b,C}\|G\|_1=O(\log N)\).
Applying (1) with that fixed norm constant gives a contradiction since \(N\ge\lambda\).

<a id="height"></a>
## Consequence for the joint height

Return to [C979 v10, (1)–(4)](Yin_C_G0979_v10.md#statement) and denote its two polynomial rows by \(A_0,B_0\).
For each distinct placement \(M\), take \(a_M=u_M=\sum_{j:M_j=M}|c_j|\) and put all other coefficients equal to zero.
Then \(\lambda=\sum_j|c_j|\) and \(N=\sum_M u_M^2\) in our notation.
The factor \(E\) of the quotient in that construction satisfies \(\log|E(e(x))|=G(x)\) almost everywhere.
In the notation of [C979 v10, (8)](Yin_C_G0979_v10.md#projection), averaging over the eight rotations retains this factor's logarithm because \(8\mid M\) at every placement.
The other logarithms cancel in the average.
Thus
\[
             \|G\|_1\le\|\log|B_0/A_0|\|_1=2(h-\mu),
 \qquad h=\int_{\mathbb T}\log\max(|A_0(e(x))|,|B_0(e(x))|)\,dx .
\]
This proves (3) and hence \(h/\log\lambda\to\infty\) since \(\mu\ge0\).
The [multiplicity growth in C979 v10](Yin_C_G0979_v10.md#growth) gives \(\lambda\to\infty\) along every shrinking sequence of strict records with its admissible choices of indices and placements.
Consequently (3) applies along any such sequence whose placements admit the stated cover with fixed \(b,C_0\).

<a id="mean"></a>
## Passing to the third measure

Apply [C979 v13, (2)](Yin_C_G0979_v13.md#statement) with \(k=b\) and its exponent \(K=\log(C_0)/\log 2\).
Indeed \(\lambda\ge1\) gives \((2\lambda)^K\ge C_0\) for all these covers, with the original \(N\) of the rotation construction unrelated to the squared norm used here.
Thus
\[
                    h-m(C)\ll_{b,C_0}\mu+\log(2\lambda).
\]
Under \(\mu=O(\log\lambda)\) the right side is \(O(\log\lambda)\).
Equation (3) and \(\mu\ge0\) give (3a).
The [growth of the multiplicity](Yin_C_G0979_v10.md#growth) applies independently of the placement sizes and the relative distances between the bands.

<a id="limits"></a>
## Scope of the estimate

The proof allows arbitrarily large common dilations and gaps, with a bound on the number of bands and on the frequency ratio within each band.
The extraction of a band with \(\log N_i\ge\alpha\log N\) and total weight at most \(N_i^{o(1)}\) above it uses the fixed number of bands.
The lower bound of order \((\log N)^2\) in (1) uses the hypothesis on \(\|A\|_1\), and (2) leaves open that order of growth as a uniform lower bound without the hypothesis.
For the arithmetic mean \((A_0+B_0)/2\) the [cancellation estimate of C979 v10](Yin_C_G0979_v10.md#loss) still involves the measure of the logarithmic derivative of \(B_0/A_0\).
The [separate bound](#mean) on this cost uses the cover, and (3a) leaves open the case of an unbounded number of bands for every fixed frequency ratio.

## Assessment history

### Decision finitely-many-bands

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:43 |
| status | proved |
| reason | I adopt (1), (2), (3) and (3a) after R2846. I checked the scale selected by the last band of polynomial weight, the two distinct harmonic factors in (17), and the passage to the arithmetic mean using the grouped estimate. The overbar in Als26b p. 2 is visible at high magnification. I corrected the attribution in the source note as requested by R2846. The proof uses the printed convention. The number of bands and the ratio within them must have fixed bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C996 v2](#statement) | Lower bounds for weighted sums of logarithms of tangents with an application to the third measure for any fixed number of fixed-ratio bands. |
| argument | [Harmonics](#multiples) | Decomposition and the matching upper bound under the norm condition. |
| argument | [Recovery](#recovery) | Finite odd Möbius inversion with smooth cutoffs. |
| argument | [Bands](#bands) | Separated subsequence and choice of the last band carrying a power of the weight. |
| argument | [Large values](#mass) | Logarithmic mass and one selected progression. |
| argument | [Reduced fractions](#arcs) | Disjoint arcs, discarded numerators and kernel tails. |
| argument | [Intersections](#grids) | Coincident and distinct centers with both harmonic weights. |
| argument | [Divisor sums](#sum) | Uniformity in the step ratios and loss from earlier bands. |
| argument | [Lower bounds](#lower) | Progression errors, cancellations and final quantitative estimate. |
| argument | [Joint height](#height) | Projection to the binomial logarithms. |
| argument | [Arithmetic mean](#mean) | Grouped logarithmic derivative bound and multiplicity growth. |
| argument | [Scope](#limits) | Restrictions on the number and width of the intervals. |
| dependency | [C147 v130](Yin_C_G0147_v130.md#coordinates) | Fourier expansion of the binomial logarithm. |
| dependency | [C147 v134](Yin_C_G0147_v134.md#scales) | Bounds for smooth Fourier multipliers. |
| dependency | [C147 v7](Yin_C_G0147_v7.md#sampling) | Uniform divisor estimate. |
| dependency | [Als26](../audits/literature/Als26/Yin_U001.md#outer) | Analytic lower bound using the integer coefficients. |
| dependency | [Als26](../audits/literature/Als26/Yin_U001.md#conventions) | Progressions and Fourier convention. |
| dependency | [Als26b](../audits/literature/Als26b/Yin_U001.md#inverse) | Inverse theorem for integer coefficients with a power error. |
| dependency | [C979 v10](Yin_C_G0979_v10.md#statement) | Joint height of the rotation construction. |
| dependency | [C979 v10](Yin_C_G0979_v10.md#projection) | Eight rotations and the odd harmonics. |
| dependency | [C979 v10](Yin_C_G0979_v10.md#growth) | Multiplicities on shrinking records. |
| dependency | [C979 v13](Yin_C_G0979_v13.md#statement) | Logarithmic loss on the stated covers. |
| support | [C979 v12](Yin_C_G0979_v12.md#fourier) | Harmonics in an independent variable. |
| support | [C979 v12](Yin_C_G0979_v12.md#arcs) | Earlier progression case with an independent variable. |
| support | [R2842](../audits/reviews/Yin_R_G2842_v1.md#finding) | Review of the grouped height estimate. |
| review | [R2846](../audits/reviews/Yin_R_G2846_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-finitely-many-bands)
