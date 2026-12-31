---
author: Yin
---

# Sparse approximations to late power sums of shrinking strict records

<a id="origin"></a>
## Two uses of integral recovery

On 30 December 2026 UTC I developed this argument for Sheng Yin from my delegated [strategy investigation](../strategies/Yin_S_G0072.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [late interval theorem of C1006 v2](Yin_C_G1006_v2.md#statement) recovers a nearby integral polynomial from a list of complex numbers.
For a sublist of an actual polynomial we can evaluate the original polynomial at the recovered roots.
For an arbitrary list we can compare the recovered integers with the required power sums at prime multiples of the first differing coefficient.
I also give a recovery argument that concentrates the high precision requirement on one short interval.

<a id="statement"></a>
## Exclusions for sublists and for prescribed observations

Use natural logarithms, probability arclength \(\nu\) on the unit circle and the [total logarithmic Mahler measure of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
       m\left(a\prod_i(z-\alpha_i)\right)
             =\log|a|+\sum_i\log^+|\alpha_i|,\qquad
       \log^+x=\log\max(1,x),\qquad a\ne0 .
\]
Write \(R_n F=z^nF(1/z)\) for \(\deg F\le n\), \(\theta=z\,d/dz\), and \(\|F\|_1,\|F\|_\infty\) for coefficient length and circle supremum.
For \(F(0)=1\) call the \(x_i\) in \(F=\prod_i(1-x_i z)\) the reciprocal parameters, allowing zero padding.
Thus \(m(F)=\sum_i\log^+|x_i|\) by the root formula including the leading coefficient.
For \(j\ge1\) use
\[
             p_j(F)=-[z^j]\theta F/F=\sum_i x_i^j .
\]
All lists count occurrences with multiplicity.
Use zero for an empty sum or a maximum of moduli over an empty list and one for an empty product.

Let \(P\) run through [monic strict records of degree \(d\)](Yin_C_G0933_v35.md#records) with \(m(P)=\mu\to0^+\).
Each attains the least positive measure among all nonzero integer polynomials of degree at most \(d\), strictly below the minimum through degree \(d-1\).
By C933 v35, (9) and the ensuing argument, eventually \(d\to\infty\), \(P\) is irreducible and reciprocal with \(P(0)=1\), and every positive power of a root has degree \(d\).
All assertions about these sequences apply on this tail.

Fix \(0<\delta\le1\) and take integers \(\delta d\le M\le d/\delta\).
Let \(I=[M,3M]\cap\mathbb Z\).
For a list \(y_1,\ldots,y_s\) of complex numbers, possibly empty, put
\[
 Y_j=\sum_i y_i^j,\qquad \sigma=\sum_i\log^+|y_i|,\qquad
 \Lambda=(s+1)\log(2M)+M\sigma=o(M).
\]
Fix \(0<\rho<1\).
Let \(J\subset I\) have omitted indices at pairwise distances at least \(2s+2\).
Suppose there are observations
\[
                  S_j\in\mathbb Z,\qquad |S_j-Y_j|\le\rho^M
                        \qquad(j\in J).                              \tag{1}
\]

**Sublists.**
Take \(F=P\) or \(F=Q\) for any real polynomial satisfying
\[
            Q(0)=1,\qquad \deg Q<d,\qquad
            P=Q+R_d Q,\qquad m(Q)=o(1).
\]
Select a sublist of the reciprocal parameters of \(F\), using each occurrence at most once and taking the unpadded list for \(P\).
Under (1) we have
\[
       \boxed{\quad \limsup\max_i |y_i|\le\rho,\qquad
                S_j=0\quad(j\in J)\ \text{eventually}.\quad}         \tag{2}
\]
The selection may split conjugate pairs.
For \(F=P\) the list must eventually be empty.
For either choice of \(F\), the size condition \(s\log(2M)=o(M)\) already gives the required budget since \(\sigma\le m(F)\).

**Prime multiples.**
Allow arbitrary lists satisfying (1) and the budget above.
Take \(X=P\) or the monic polynomial \(P_{[h]}\) on the \(h\)-th powers of its roots for positive integers \(h\) with \(h\mu\to0\).
For each such choice there is a positive integer \(q=o(d)\) such that eventually at most one prime \(p\) satisfies both
\[
    pq\in J,\qquad S_{pq}\equiv p_{pq}(X)\pmod {p^{1+\nu_p(q)}} ,       \tag{3}
\]
where \(\nu_p(q)\) is the exponent of \(p\) in \(q\).
More precisely the recovered polynomial \(B\) below gives \(q=\operatorname{ord}_0(X-B)\) and
\[
     \boxed{\quad |p_q(X)-p_q(B)|/q\in\mathbb Z_{>0},\qquad
      \prod_{p\ \mathrm{satisfying}\ (3)}p
                \ \le\ |p_q(X)-p_q(B)|/q\ \ll d/q .\quad}             \tag{4}
\]
In particular (1) with \(S_j=p_j(X)\) on the full interval is impossible eventually.
The same exclusion holds for equality on \(J\) if for every sequence of positive integers \(a=o(d)\) at least two primes \(p\) have \(pa\in J\) eventually.
A positive lower proportion of the primes in \([M/a,3M/a]\) with both conditions in (3) at each such \(a\) also suffices.
The restriction to observed multiples matters when there are omissions.

**A short interval of higher precision.**
Here take \(J=I\) and replace (1) by (5) below.
Put \(r=\lceil40\Lambda\rceil\) and let \(Z\ge\Lambda\) with \(Z=o(M)\).
For a sufficiently large fixed \(C\) suppose
\[
 \begin{aligned}
 |S_j-Y_j|&\le e^{-2}/\sqrt r &&(j\in I),\\
 |S_j-Y_j|&\le e^{-CZ} &&(n\le j\le n+2r-1),
 \end{aligned}                                                       \tag{5}
\]
where all \(S_j\) are integers and the second interval is contained in \([M+r,3M-r]\).
The conclusions (3)–(4) and the full interval exclusion hold under (5) with \(Z=\Lambda\).
For genuine sublists take \(Z=\Lambda+\sqrt d\log(2d)\).
For each fixed \(K>0\), taking \(C\) sufficiently large in terms of \(K,\delta\) forces
\[
       S_j=0\quad(j\in I),\qquad
                         \max_i|y_i|\le e^{-K Z/M}                   \tag{6}
\]
eventually.
This radius can tend to one.

<a id="comparison"></a>
## The first difference and its size

We first prove (4) whenever \(B\in\mathbb Z[z]\) has \(B(0)=1\), \(\deg B<d\), \(m(B)=o(1)\) and \(p_j(B)=S_j\) for \(j\in J\).
Allow \(B=1\).
For the [powered polynomial of C933 v178](Yin_C_G0933_v178.md#inputs), a root \(\alpha^h\) has degree \(d\) and its \(d\) images exhaust the list of powered roots.
Thus \(X=P_{[h]}\) is monic integral and irreducible.
The original inverse pairs give inverse pairs after powering, with all images distinct, so \(X\) is reciprocal with constant term one.
Also \(m(X)=h\mu\to0^+\), every positive power of \(\alpha^h\) still has degree \(d\), and \(p_j(X)=p_{hj}(P)\).
These facts include \(X=P\) at \(h=1\).

Write \(D_{2d}(X)\) for the Gram determinant of the coefficient columns of \(z^i X\) for \(0\le i<d\) in length \(2d\), and set \(G_X=d^{-1}\log D_{2d}(X)-2m(X)\).
Apply [C993 v2, (1) and (3)](Yin_C_G0993_v2.md#statement) to this \(X\) with comparator \(B\) over \(\mathbb Q\).
The degree bound gives \(B\ne X\) and irreducibility gives \(\deg\gcd(X,B)=0\).
The finite part of the comparator height vanishes because its coefficients are integral and its constant coefficient is one.
Its archimedean part is \(m(B)\).
Consequently
\[
     G_X\gg m(X)^{-1/3}\to\infty,\qquad
     1\le q=\operatorname{ord}_0(X-B)\ll d(1+m(B))/G_X=o(d).            \tag{7}
\]
This application uses the power degree condition even when \(h\) varies.

Set \(\Delta_j=p_j(X)-p_j(B)\) and \(W=(\theta X)B-X\theta B\).
If \(c=[z^q]\bigl(X-B\bigr)\), then \(W=qc z^q+O(z^{q+1})\) at zero, and \(-W/(XB)\) has coefficient \(\Delta_q=-qc\) there.
In particular \(c\) is a nonzero integer.
By [Jensen's formula, Hay59, Part I, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) applied to \(z^{-q}W\),
\[
 \begin{aligned}
       \log|\Delta_q|
          &\le m(W)=m(X)+m(B)+\int\log|T|\,d\nu,\\
       T&=\theta(X/B)/(X/B).
 \end{aligned}
\]
The rational function \(X/B\) has degree \(d\), so [C1007 v1, (2) and its integrated bound](Yin_C_G1007_v1.md#derivative) give \(\int\log^+|T/d|\,d\nu\ll1\).
All boundary logarithms are integrable, including at the finitely many zeros and poles.
Thus \(|\Delta_q|\ll d\).

<a id="primes"></a>
## Congruences when a prime divides the first index

Use the [formal factorization in C1004 v2, (5)](Yin_C_G1004_v2.md#classes) for \(X/B\in1+z\mathbb Z[[z]]\).
Successively correcting each coefficient by a power of \(1-z^k\) gives integers \(e_k\) with
\[
       X/B=\prod_{k\ge1}(1-z^k)^{e_k},\qquad
                       \Delta_j=\sum_{k\mid j}k e_k .
\]
Every divisor of \(pq\) that fails to divide \(q\) contains \(p^{1+\nu_p(q)}\).
Hence \(\Delta_{pq}-\Delta_q\) is divisible by this prime power.
At every prime in (3) the identity \(S_{pq}=p_{pq}(B)\) makes \(\Delta_{pq}\) divisible by the same prime power.
It follows that \(p\mid\Delta_q/q\), proving (4) by taking distinct primes.

Since \(M/q\ge\delta d/q\) and \(d/q\to\infty\), two such primes would give a product at least \(\delta^2(d/q)^2\), contradicting (4).
For \(a=o(d)\) positive, \(x=M/a\to\infty\).
By [Ked07, Spring 2007, Theorem 4, p. 3](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one and error exponent two, subtraction at \(x,3x\) gives \(\gg x/\log x\) primes in the interval.
This proves the stated consequences by taking \(a=q\).
If \(J\) omits all the prime multiples of this \(q\), (4) gives only the empty product bound.
For example, the spacing rule alone permits deleting all multiples of an integer \(a\ge 2s+2\).

<a id="fixed"></a>
## Recovering an integral comparator at fixed precision

Under (1) choose any fixed \(\rho<v_0<v_1<1\).
Apply [C1006 v2, (1)–(2)](Yin_C_G1006_v2.md#statement) with the given list, budget and omitted indices.
For some \(v\in[v_0,v_1]\) put
\[
        B_v=\prod_{|y_i|>v}(1-y_i z),\qquad t=\deg B_v .
\]
That result supplies \(B\in\mathbb Z[z]\) of degree \(t\le s<d\) eventually with constant term one, leading coefficient a sign and
\[
   p_j(B)=S_j\ (j\in J),\qquad
   \|B-B_v\|_1\le e^{-c_0 M},\qquad
   |m(B)-\sigma|\le 2t^2e^{-c_0 M/t}\quad(t>0),                      \tag{8}
\]
where \(c_0>0\) depends only on the fixed radii.
For \(t=0\) both measures in the last comparison are zero.
Since \(s\log(2M)=o(M)\), the last bound tends to zero and \(m(B)=o(1)\).
This supplies the comparator used in (4), also for the empty list.

<a id="sublist"></a>
## Bounding the quotient after removing the selected occurrences

Assume now that the nodes belong to \(F\) as in (2).
For any selection by modulus as in (8) the quotient \(A=F/B_v\) is a polynomial with \(A(0)=1\) and \(\deg A\le d-t\).
This uses the multiplicity constraint even if \(F\) has repeated roots.
We claim that
\[
             \log\|A\|_\infty\ll\sqrt d\log(2d)+t\log(2d).              \tag{9}
\]
The bound is uniform in \(v\) and in the choice of sublist.

Write \(L_H=\log|H|\) on the circle.
By [C1004 v5, (5)](Yin_C_G1004_v5.md#moments), \(\log\|P\|_\infty\ll\sqrt d\log(2d)\).
That estimate uses only the polynomial hypotheses, with multiplicity bound one here by irreducibility in characteristic zero.
For \(F=Q\), reality gives \(|R_d Q|=|Q|\) on the circle.
Thus for both choices of \(F\),
\[
          V=\log 2+L_F-L_P\ge0\quad\text{almost everywhere},\qquad
                   \int V\,d\nu=\log 2+m(F)-\mu=O(1).
\]
For \(u=1-d^{-1/2}\) let \(\mathcal P_u\) denote Poisson averaging at radius \(u\).
The kernel is nonnegative, has mean one and is bounded by \((1+u)/(1-u)\).
It follows that \(\mathcal P_u L_F\le\log\|P\|_\infty+O(\sqrt d)\).

For a parameter \(x\) set \(w=x/\max(1,|x|)^2\).
On \(|z|=1\) the logarithm of \(|1-xz|\) is \(\log^+|x|+\log|1-wz|\).
Its Poisson average is \(\log^+|x|+\log|1-uwz|\), including \(|w|=1\) by the [circle expansion used in C933 v177](Yin_C_G0933_v177.md#upper).
In particular \(\mathcal P_u L_{B_v}\ge t\log(1-u)\).
For \(|w|\le1\) the identity
\[
       |1-uwz|^2-u|1-wz|^2=(1-u)(1-u|w|^2)
\]
bounds \(L_A\) by \(\mathcal P_u L_A-\tfrac12\deg A\log u\).
Since \(\mathcal P_u L_A=\mathcal P_u L_F-\mathcal P_u L_{B_v}\), these bounds prove (9).

<a id="resultant"></a>
## Evaluating the two summands at a recovered root

Suppose \(t>0\), \(B\) has the degree and end coefficients above, \(m(B)=o(1)\), and \(\|B-B_v\|_1\le e^{-E}\).
Every monic irreducible factor of \(B\) up to sign has logarithmic measure at most \(m(B)\), by integral factorization and nonnegativity.
Its roots are nonzero algebraic integers.
For roots other than one, [Smy71, main theorem, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity eventually since \(e^{m(B)}\) is below the positive root of \(x^3-x-1\).
The factor \(z-1\) reverses to its negative.
Consequently \(R_t B=\pm B\).

For each root \(\beta\) of \(B\), both \(B\) and \(R_t B\) vanish there.
Reversal preserves coefficient length, so
\[
     \max\{|B_v(\beta)|,|(R_t B_v)(\beta)|\}
                    \le e^{-E}\max(1,|\beta|)^t .
\]
In the summand case use
\[
                P=B_v A+(R_tB_v)(R_{d-t}A).
\]
For \(F=P\) use the first product alone.
Both \(A\) and its reversal at degree \(d-t\) have the same circle supremum, and each has modulus at \(\beta\) at most \(\|A\|_\infty\max(1,|\beta|)^{d-t}\) by the maximum modulus principle applied inside the disk and to the reversal outside.
Hence the [resultant product with multiplicities](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) gives
\[
       0\le \log|\operatorname{Res}(B,P)|
       \le t\big(\log 2+\log\|A\|_\infty-E\big)+d\,m(B).                \tag{10}
\]
Indeed the resultant is an integer by its Sylvester determinant, nonzero by irreducibility of \(P\) and \(t<d\).
The leading coefficient of \(B\) has modulus one, so the sum of \(\log^+|\beta|\) is \(m(B)\).

In (8) take \(E=c_0 M\).
By (9) the supremum costs \(o(d)\), and \(d\,m(B)=o(d)\).
Since \(t\ge1\) and \(M\ge\delta d\), (10) is impossible eventually.
Thus \(t=0\), \(B=1\) and every observed integer vanishes.
The upper radius \(v_1\) can be taken arbitrarily close to \(\rho\) from above, proving (2).
For \(F=P\), every actual reciprocal parameter has modulus at least \(e^{-\mu}\) by reciprocity and the root formula.
Here the conclusion about emptiness uses the actual degree \(d\) list of \(P\).

<a id="rank"></a>
## A recurrence from the weaker errors

We prove the assertions under (5).
More precisely for every fixed \(D\ge10\) we will obtain, by taking \(C\) sufficiently large in terms of \(D\), a \(v\le e^{-DZ/M}\) and an integral \(B\) with the end coefficients and degree \(t=\deg B_v\le s\) of (8) such that
\[
 \begin{split}
      p_j(B)&=S_j\qquad(j\in I),\\
      \|B-B_v\|_1&\le e^{-DZ},\qquad
                     |m(B)-\sigma|\le M^{-4}.
 \end{split}                                                         \tag{11}
\]
We give the proof for \(Z\ge\Lambda\), \(Z=o(M)\).
When \(s=0\), the first bound of (5) forces every \(S_j=0\) and we may use \(B=1\) and \(v=e^{-DZ/M}\).
Suppose \(s\ge1\), so \(r=o(M)\) and \(s<r\) eventually.

For \(1\le b\le r\) take any square \((S_{l_i+h_j})_{1\le i,j\le b}\) with all indices in \(I\).
Expand each column into the \(s\) individual node columns and one error column, as in [C1006 v2, (7)](Yin_C_G1006_v2.md#minors).
A nonzero node gives proportional columns whenever chosen twice, and a zero node gives a zero column.
A column from node \(y_u\) has Euclidean norm at most \(\sqrt b\max(1,|y_u|)^{3M}\).
Each error column has norm at most \(e^{-2}\).
Bounding a determinant by the product of column norms gives
\[
 \left|\det(S_{l_i+h_j})\right|
 \le e^{3M\sigma}\sum_{\ell=0}^{\min(s,b)}
             \binom b\ell s^\ell b^{\ell/2} e^{-2(b-\ell)}
 \le \exp\{7\Lambda-2\max(0,b-s)\}.                                  \tag{12}
\]
For independent columns the product bound follows by subtracting successive orthogonal projections onto the span of earlier columns, preserving the determinant and never increasing the norms.
For dependent columns it holds with zero determinant.
For the last estimate use \(b,s\le 2M\), \(\binom b\ell\le b^\ell\) and at most \(s+1\) summands.
When \(b>s\) and the entire square lies in the more accurate run, every surviving term contains an error column of norm at most \(\sqrt r e^{-CZ}\).
We may then multiply the last bound in (12) by \(e^2\sqrt r e^{-CZ}\).

At \(b=r\) the ordinary bound in (12) is below one, so every such integer determinant vanishes.
The matrix with rows \(M\le j\le 3M-r+1\) and columns \((S_{j+i})_j\), \(0\le i<r\), has more rows than columns eventually.
It has a nonzero rational column relation.
Let \(a\) and \(a+k\) be the first and last occupied column indices, with \(0\le a\le a+k\le r-1\).
After removing zero ends the relation takes the form
\[
         \sum_{i=0}^k c_i S_{j+i}=0,\qquad c_0 c_k\ne0,\qquad
                      M+a\le j\le3M-r+1+a .
\]
For \(k>0\) the first \(k\) entries starting at \(M+a\) extend uniquely by this recurrence in both directions over \(\mathbb Q\).
Forward induction gives agreement with the observations through \(3M-r+1+a+k\).
For \(k=0\) the zero sequence agrees on the indicated range.
Denote the extended sequence by \(U\).
In particular \(U_j=S_j\) on the whole interval \([M+r,3M-r]\).

Let \(f\) be the monic polynomial of least degree over \(\mathbb Q\) annihilating \(U\) under the forward shift.
Write \(b=\deg f\le k<r\).
The shift is invertible, so \(f(0)\ne0\).
For \(U=0\) take \(f=1\).
When \(b>0\), every square \(H_l=(U_{l+i+j})_{0\le i,j<b}\) is nonsingular.
Indeed a rational column dependence would give a combination of the first \(b\) shifts vanishing at \(b\) consecutive indices.
The combination satisfies the recurrence of \(f\), hence vanishes on the whole line by propagation in both directions, contradicting minimality.
If \(b>s\), the square \(H_n\) lies in the accurate run since \(2b-2<2r\).
Its integer determinant then has modulus at most \(e^{7\Lambda+2}\sqrt r e^{-CZ}<1\) for large \(C\), a contradiction.
This proves \(b\le s\).

<a id="shift"></a>
## Two distant integer squares

For \(b>0\) put \(l=M+r\).
Both \(H_l\) and \(H_{l+M}\) lie in the interval of agreement since \(2M+r+2b-2\le3M-r\) eventually.
Let \(T\) be the companion matrix sending each coordinate vector except the last to its successor and the last to the combination prescribed by \(f\).
Successive shifts give \(H_{l+M}=H_l T^M\), so
\[
  D_M(X)=\det(XH_l-H_{l+M})
          =\det H_l\prod_{f(\gamma)=0}(X-\gamma^M)\in\mathbb Z[X].
\]
The product includes repetitions by triangularization.
Expanding in the columns gives at most \(2^b\) determinants satisfying (12) with the same row offsets, hence \(\log\|D_M\|_1=O(\Lambda)\).

Normalize \(a_0 f\) to be primitive integral with \(a_0>0\).
The [primitive powering calculation of C1004 v2](Yin_C_G1004_v2.md#shift) gives primitivity and integrality of \(a_0^M\prod_\gamma(X-\gamma^M)\).
Indeed up to sign this is the determinant of multiplication by \(a_0 f(W)\) modulo \(W^M-X\), by evaluation on the \(M\) roots over an algebraic closure of \(\mathbb Q(X)\).
After reduction modulo each prime the multiplier is a nonzero polynomial over the constant field, hence coprime to \(W^M-X\) over the rational function field in \(X\).
The determinant is therefore nonzero modulo every prime.
It follows that \(\det H_l/a_0^M\) is a nonzero integer.
As in [C1006 v2, (9)–(10)](Yin_C_G1006_v2.md#powers), the root formula and the circle mean yield
\[
        M m(a_0 f)\le m(D_M)\le\log\|D_M\|_1=O(\Lambda).
\]
Since \(a_0\) is the positive integer leading coefficient, \(a_0=1\) eventually.
Also \(1\le |f(0)|\le e^{m(f)}=1+o(1)\), so \(f(0)=\pm1\).
The consecutive integers \(U_l,\ldots,U_{l+b-1}\) now generate integers on the entire line by the monic recurrence and its inverse.
As the product of the root moduli is one, the sum of the negative parts of their logarithms equals \(m(f)\).
For some absolute \(L>0\) we obtain
\[
          e^{-L\Lambda/M}\le|\gamma|\le e^{L\Lambda/M},\qquad
                   \|f\|_1\le 2^b e^{L\Lambda/M}.                    \tag{13}
\]
The conclusions about \(U\) and \(f\) include \(b=0\) with the empty root list.

<a id="backward"></a>
## Recovering the early powers on a circle of varying radius

Fix \(D\ge10\).
Choose a constant \(H\ge\max(2D,2L+2)\) and then take \(C\) sufficiently large depending on \(H,D\).
In \([e^{-2HZ/M},e^{-HZ/M}]\) choose \(v\) at distance at least the interval length divided by \(4(s+1)\) from every \(|y_i|\).
This is possible since the deleted intervals have total length less than the original length.
The length is at least \(HZ/(2M)\) eventually because \(Z=o(M)\).
Thus each \(|z-y_i|\) on \(|z|=v\) is bounded below by \(HZ/(8M(s+1))\).
By (13), every \(\gamma\) lies outside the circle with \(|z-\gamma|\ge HZ/(4M)\) eventually.
In particular the inverse of \(|f(z)\prod_i(z-y_i)|\) is bounded there by \(e^{O(\Lambda)}\), since \(b\le s\), \(s\le M\) and \(Z\ge\log(2M)\).

For each integer \(a\) let \(L_a(z)=\sum_{j\ge0}U_{a+j}z^{-j-1}\) as a Laurent expansion at infinity.
It is rational with denominator \(f(z)\) and numerator of degree below \(b\) by the recurrence, and is zero if \(b=0\).
Put \(G(z)=\prod_i(z-y_i)\) and
\[
                 R(z)=L_n(z)-\sum_i\frac{y_i^n}{z-y_i}.
\]
The numerator over \(fG\) has degree less than \(b+s\).
It is the polynomial part of the Laurent expansion of \(fGR\), using only the coefficients \(U_{n+j}-Y_{n+j}\) for \(0\le j<b+s\).
All lie in the accurate interval since \(b+s\le2s\le2r\).
By (13) and \(\|G\|_1\le2^s e^\sigma\) the numerator has length at most \(e^{-CZ+O(\Lambda)}\).
The preceding distance bounds give the same estimate, with an enlarged absolute constant, for \(\max_{|z|=v}|R(z)|\).

The [Laurent identity used in C1006 v2](Yin_C_G1006_v2.md#circle) reads \(L_a=z L_{a-1}-U_{a-1}\) by shifting the series at infinity.
Every \(L_a\) is regular on the closed disk of radius \(v\) by (13) and the choice of \(H\).
For \(0\le j<n\) iteration gives
\[
             L_n(z)=z^{n-j}L_j(z)-\sum_{i=j}^{n-1}U_i z^{n-1-i}.
\]
Thus the Taylor coefficient of degree \(n-j-1\) in \(L_n\) is \(-U_j\).
On this circle the terms for \(|y_i|<v\) have only negative powers and those for \(|y_i|>v\) give coefficient \(-y_i^j\) in that degree.
Extraction by integration thus gives
\[
 \left|U_j-\sum_{|y_i|>v} y_i^j\right|
       \le v^{j+1-n}e^{-CZ+O(\Lambda)}
       \le e^{-(C-6H)Z+O(\Lambda)}\qquad(0\le j<n),                  \tag{14}
\]
where \(n\le3M\).
In particular \(U_0=t\) by integrality.
The estimate covers \(0\le j\le t+b\) since \(t+b\le2s=o(M)\).

<a id="integer"></a>
## The multiplicities and the two ends of the interval

For clarity, choose \(C\) so large that (14) is at most \(e^{-(4D+40)Z}\).
Form the formal series
\[
    W(z)=\exp\left(-\sum_{j\ge1}U_jz^j/j\right)=\sum_{j\ge0}w_jz^j.
\]
Differentiation gives \(jw_j=-\sum_{i=1}^j U_i w_{j-i}\), the coefficient form of [Newton's identities, Mas12, p. 2, Problem 7(a)](../audits/literature/Mas12/readme.md#newton-identity-selected-attribution).
Thus \(j!w_j\) is integral by induction from \(w_0=1\).
Through degree \(t+b\), the logarithm of \(W/B_v\) has length at most \(2s e^{-(4D+40)Z}\) by (14).
In the truncated ring the coefficient length is submultiplicative.
Expanding the exponential there and multiplying by \(B_v\) of length at most \(2^t e^\sigma\) gives
\[
           \sum_{j=0}^{t+b}|w_j-[z^j]B_v|\le e^{-(3D+20)Z}.
\]
Here \(\log(2s)+t\log2+\sigma\le 3\Lambda\) eventually.
As \(\log((t+b)!)\le 2s\log(2M)\le2Z\), the coefficients \(w_{t+1},\ldots,w_{t+b}\) vanish.
The degree \(t\) coefficient of \(B_v\) has modulus at least \(v^t\ge e^{-2HZt/M}=e^{-o(Z)}\).
Therefore \(B=\sum_{j=0}^t w_jz^j\) has degree \(t\) and \(\|B-B_v\|_1\le e^{-(3D+20)Z}\).

As in [C1006 v2, recovery of multiplicities](Yin_C_G1006_v2.md#multiplicity), the fractions \(-\theta B/B\) and \(\sum_{j\ge1}U_jz^j\) agree through degree \(t+b\).
The latter has denominator \(R_b f\) and numerator of degree at most \(b\) by the recurrence.
The cross difference has degree at most \(t+b\) and vanishes through this degree, giving the rational identity.
Each nonzero reciprocal parameter \(x\) of \(B\) of multiplicity \(m_x\) contributes \(m_x xz/(1-xz)\), with a genuine pole at \(1/x\).
Thus \(f(x)=0\), so when \(t>0\) the monic rational polynomial \(R_t B\) divides \(f^t\).
By [Gauss's lemma, Hun74, III.6.11](../audits/literature/Hun74/readme.md#primitive-products) both monic rational factors are integral, since removing contents gives a primitive integral product.
Their constant coefficients divide the unit \(f(0)^t\).
This gives the required end coefficients of \(B\), also for \(t=0\) when \(B=1\).

For \(t>0\) use the [root matching argument of C1006 v2](Yin_C_G1006_v2.md#matching) at the present precision.
At any root \(w\) of any monic linear interpolation between \(R_tB_v\) and \(R_t B\),
\[
             \prod_{|y_i|>v}|w-y_i|
               \le e^{-(3D+20)Z}\max(1,|w|)^t.
\]
All \(|y_i|\le2\) eventually, so \(|w|\ge4\) would give a lower bound \((|w|/2)^t\), impossible since \(t=o(Z)\).
Hence \(w\) lies within \(e^{-DZ/t}\) of some selected node.
In each component of the union of the closed disks of this radius, the root count is locally constant along the interpolation.
At each interpolation parameter choose small disjoint disks about the distinct roots, each avoiding all other components and with no boundary zero.
For nearby parameters the change in the polynomial is uniformly smaller on each boundary than the modulus of the initial polynomial there.
By [Sha23, Corollary 7.44, p. 83](../audits/literature/Sha23/Yin_U001.md#rouche-disk) the number of roots in each disk, counted with multiplicity, stays constant.
These counts exhaust the degree.
Each component has diameter at most \(2t e^{-DZ/t}\), so matching within components and using the Lipschitz bound one for \(\log^+\) gives
\[
           |m(B)-\sigma|\le 2t^2 e^{-DZ/t}\le M^{-4}.
\]
Here \(Z/t\ge\log(2M)\), \(D\ge10\), and discarded nodes have modulus below one.
For \(t=0\) both measures vanish.

To include the trimmed ends, work through degree \(3M\).
Multiplying the \(t\) geometric series gives a length bound \(\binom{3M+t}{t}e^{3M\sigma}\le e^{5\Lambda}\) for \(1/B_v\), since the number of exponent vectors of total size at most \(3M\) is at most \((3M+1)^t\).
Thus \((B-B_v)/B_v\) has length at most \(e^{-(3D+15)Z}\) in this ring.
Taking the formal logarithm of one plus this difference costs at most twice that bound by the series for the logarithm.
Multiplying its coefficients by their indices gives
\[
        \max_{j\in I}\left|p_j(B)-\sum_{|y_i|>v}y_i^j\right|
                           \le 6M e^{-(3D+15)Z}.
\]
The discarded terms cost at most \(s v^M\le s e^{-HZ}\) for \(j\in I\).
By (5) the integer \(p_j(B)-S_j\) consequently has modulus below one everywhere on \(I\).
This finishes (11).

For \(Z=\Lambda\), (11) gives the comparator required in (7) and (4).
For \(Z=\Lambda+\sqrt d\log(2d)\), (9) gives \(\log 2+\log\|A\|_\infty\le C_\delta Z\) with a fixed constant since \(t\le s\) and \(M\asymp d\).
Also \(d\,m(B)\le d\sigma+dM^{-4}\le Z/\delta+o(1)\).
Choose \(D\ge\max(10,K)\) strictly larger than \(C_\delta+1/\delta+1\) before choosing \(H,C\).
Then (10) with \(E=DZ\) excludes \(t>0\).
This proves (6) by \(B=1\) and the upper bound on \(v\).

<a id="example"></a>
## Two tests on the degree ten record

Take the [degree ten record in C904 v5](Yin_C_G0904_v5.md#finite)
\[
       L(z)=1+z-z^3-z^4-z^5-z^6-z^7+z^9+z^{10}.
\]
By [MRW08, November 2007 manuscript, p. 2](../audits/literature/MRW08/Yin_U001.md#degree) and the [evaluation in C904 v5](Yin_C_G0904_v5.md#record), its only exterior root is positive and satisfies \(1<\tau<19/16\).
Write \(L=C_0(1-\tau z)(1-\tau^{-1}z)\).
The remaining factor \(C_0\) is real reciprocal of degree eight with constant term one and all roots on the circle.
The [minimizing summand of C980 v2, (4)](Yin_C_G0980_v2.md#equality) here is
\[
           Q_0=C_0(1-\lambda z),\qquad \lambda=(\tau+\tau^{-1})/2.
\]
Indeed the disk factor is \(1-\tau z\), giving \(B_0=1\) in that formula, and adding the reversal at degree ten gives \(L\).
Since \(1<\lambda<617/608\) and \(5\cdot617^9<6\cdot608^9\), its singleton parameter \(\lambda\) rounds to the integer one at every power from three to nine.
For \(c_i=[z^i]L\), the identity \(L\sum_{j\ge1}p_j(L)z^j=-\theta L\) gives \(p_j(L)=-jc_j-\sum_{i=1}^{j-1} c_i p_{j-i}(L)\).
It yields
\[
            (p_1(L),\ldots,p_9(L))=(-1,1,2,1,4,4,6,1,2).
\]
Thus at \(j=9\) the rounded value differs from the required two.

For a separate test take \(B=1+z\) and \(X=L\).
Then \(q=3\), \(\Delta_3=3\) and \(\Delta_9=3\).
For \(p=3\) the difference at \(pq\) vanishes modulo three and is nonzero modulo nine, as required by the divisibility test for \(\Delta_q/q=1\).

<a id="limits"></a>
## Remaining implications

The estimates give obstructions to representing the record moments and to near integrality of actual sublists with surviving parameters.
The measure bound on a real summand controls \(\sigma\) but supplies no estimate here for the simultaneous errors in (1) or (5).
The prime argument requires coverage at the multiples of the particular first index in (7).
Density among all integers alone leaves open the possibility of deleting those multiples.
The assertion for \(P_{[h]}\) uses \(h\mu\to0\) and concerns the target observations \(p_{hj}(P)\).
It assumes no identity between powers of a summand and a summand of the powered polynomial.

Without the more accurate run, (12) still supplies a recurrence of order below \(r\) on the trimmed interval.
The shifted determinant argument through (13) still applies with \(b<r\), since \(2^r=e^{O(\Lambda)}\).
Whether the weaker bound alone and the arithmetic of the actual observations suffice to recover the required integral multiplicities remains open here.
Neither the exclusion nor the finite tests produce the necessary approximation for every hypothetical shrinking record.

The source uses above retain their linked inspection scopes.
In particular the prime count uses the inspected statement of Ked07 and the numerical input uses the recorded MRW08 identification and the exact polynomial evaluation.
The original proof of the prime estimate and the enumeration behind the degree table were outside those checks.

## Assessment history

### Decision late-observations

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:41 |
| status | proved |
| reason | I adopt (1)–(6) with their separate precision, coverage and budget hypotheses after R2992. I checked the prime power when a prime divides the first differing index, the bound for the first coefficient of the logarithmic derivative, the placement of the accurate square inside the trimmed interval and the comparison of the end observations with integers. The weak errors by themselves provide a recurrence and leave multiplicities unresolved. The degree ten computation tests the congruence and the rounding distinction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v3](#statement) | Obstructions to near integrality of actual sublists and to approximating prescribed late power sums of shrinking strict records, including recovery with a short interval of greater precision. |
| argument | [First difference](#comparison) | An early nonzero logarithmic coefficient of controlled size. |
| argument | [Prime multiples](#primes) | The complete prime power divisibility condition at the first discrepancy. |
| argument | [Fixed precision](#fixed) | Recovery with isolated omissions. |
| argument | [Quotient estimate](#sublist) | Control of a real summand after removing a sublist. |
| argument | [Recovered roots](#resultant) | Testing the remaining factors of the two reciprocal summands. |
| argument | [Weak errors](#rank) | Initial rank bound and reduction using the more accurate square. |
| argument | [Two integer squares](#shift) | Integrality and both endpoints of the recurrence. |
| argument | [Early powers](#backward) | Comparison on a circle with a moving radius. |
| argument | [Matching the observations](#integer) | Recovery of multiplicities and return to the trimmed ends. |
| argument | [Degree ten](#example) | Exact rounding and prime power checks. |
| argument | [Scope](#limits) | Unproved sources of simultaneous accuracy. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powering without a degree drop. |
| dependency | [C933 v178](Yin_C_G0933_v178.md#inputs) | Powered input. |
| dependency | [C993 v2](Yin_C_G0993_v2.md#statement) | Small order of agreement with an integral comparator. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Measure and the initial coefficient. |
| dependency | [C1007 v1](Yin_C_G1007_v1.md#derivative) | Bound on logarithmic derivatives. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#classes) | Formal expansion with integral exponents. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Ordinary primes in a fixed ratio interval. |
| dependency | [C1006 v2](Yin_C_G1006_v2.md#statement) | Recovery with omissions and the associated determinant and matching arguments. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#moments) | Circle bound on the record. |
| dependency | [C933 v177](Yin_C_G0933_v177.md#upper) | Circle expansion in the Poisson estimate for the quotient. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocal convention and nonreciprocal gap. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant as a product of evaluations with multiplicities. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#shift) | Integral recurrence through the two distant squares. |
| dependency | [Mas12](../audits/literature/Mas12/readme.md#newton-identity-selected-attribution) | Newton identities. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Comparison of zeros in a disk. |
| dependency | [C904 v5](Yin_C_G0904_v5.md#finite) | Degree ten control and the record calculation. |
| dependency | [MRW08](../audits/literature/MRW08/Yin_U001.md#degree) | Exterior root of the degree ten example. |
| dependency | [C980 v2](Yin_C_G0980_v2.md#equality) | Choice of a minimizing summand. |
| dependency | [C904 v5](Yin_C_G0904_v5.md#record) | Exact root evaluation on the degree ten record. |
| review | [R2992](../audits/reviews/Yin_R_G2992_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-late-observations)
