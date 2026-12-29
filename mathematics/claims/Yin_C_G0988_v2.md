---
author: Yin
---

# The rows retained in rounding a quotient and the height of the pair

<a id="origin"></a>
## Two restrictions on the choice of a mass

On 29 December 2026 UTC I continued [the study of shifts in S64](../strategies/Yin_S_G0064.md#sections) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [quadratic lower bound for arbitrary masses](Yin_C_G0988_v1.md#statement) tests every short list of rows.
In the [presentation used for the sections](Yin_C_G0986_v31.md#rows), the list is determined by the two polynomials and the scale of the estimate is determined by their height.
Here I compare the ranks of initial segments of the matrix with the masses of the corresponding rows.
I also test whether a bounded analytic polynomial can reproduce the lower bound and how much height the construction uses.

<a id="statement"></a>
## The two estimates for a list of rows

Take nonzero \(G,P\in\mathbb Z[z]\) with nonconstant quotient and at least one nonzero constant coefficient, removing a common monomial first if necessary.
Use a real matrix \(M\) of determinant one and put
\[
        \binom{L_1}{L_2}=M\binom{G}{P},
        \qquad H=\int\log\max(|L_1|,|L_2|)\,d\nu
\]
for probability arclength \(\nu\) and natural logarithms.
Use [nonnegativity of the height](Yin_C_G0147_v293.md#upper), [the analytic denominator](Yin_C_G0147_v199.md#separation) and [the adapted basis](Yin_C_G0147_v293.md#digits).
Thus \(H\ge0\), the outer function \(O\) has boundary modulus \(\max(|L_1|,|L_2|)\) and \(O(0)=e^H\), and the mass
\[
            w(j)=\sum_{i=1}^2 |[z^j](L_i/O)|^2
\]
vanishes at negative integers and has total at most two.

For finite nonempty \(S\subset\mathbb Z_{\ge0}\), take the coefficient matrix with columns \(z^s G,z^s P\) for \(s\in S\).
In increasing order of the exponent retain each row increasing the rank over the preceding rows, and write \(I(S)\) for their indices.
This is the [selection in the integer rounding argument](Yin_C_G0147_v293.md#rows), since an invertible change on each pair of columns leaves the selection unchanged.
We have \(S\subseteq I(S)\) by the nonzero constant coefficient and \(|I(S)|\le2|S|\).
For \(D\ge2\) and \(I\subseteq\mathbb Z\) set
\[
         v_x=w(x-S)=\sum_{s\in S}w(x-s),
         \qquad \mathcal L_D(S,I)=\sum_{x\in I\setminus S}\log(1+Dv_x).
\]
The [rounding argument in C147 v310](Yin_C_G0147_v310.md#rounding) uses a bound \(\mathcal L_D(S,I(S))\ll |S|\) at \(D\) equal to a sufficiently large absolute multiple of \(e^{4H}\).
The constant in the bound must allow that choice of multiple.
The stronger test asks for the bound for all \(|I|\le2|S|\).

* [Intervals](#intervals) give \(\mathcal L_D(S,I(S))\ll |S|\) with \(\log |S|\ll D\) if the first \(2K\) rows have nearly full rank for sufficiently many separated lengths \(K\).
  The [determinant estimate](#determinant) limits the number of such lengths in terms of \(H\).
* [A small support](#support) restricts the possible retained rows even for an infinite analytic coefficient list.
  If \(O\) is constant and \(D\ge e^{4H}\), the stronger test holds with \(S\) in a translated integer box of cost \(O(D\log(2D))\).
* [A family of integral pairs](#example) with \(O\) constant and \(H\asymp_C D^2\) forces \(\log |S|\gg_C D^2\) for the stronger test with any prescribed constant \(C>0\).
  For the retained rows at this same \(D\), one shift suffices.

<a id="intervals"></a>
## The first \(2K\) rows for \(K\) consecutive shifts

For an integer \(K\ge1\) set \(S_K=\{0,\ldots,K-1\}\) and write \(K+m_K\) for the rank of the first \(2K\) rows, indexed from zero.
With \(v_x\) computed for this interval, put
\[
    b_K=\frac1K\sum_{x=K}^{2K-1}v_x
        =\sum_{y\ge0} w(y)\max(0,\min(y/K,2-y/K)).
\]
The second formula counts the shifts \(s\in S_K\) with \(K\le s+y<2K\).
For any increasing sequence \(\mathcal K\) of positive integers with successive ratios at least two,
\[
      \sum_{K\in\mathcal K} b_K\le 6,\qquad
      \frac{\mathcal L_D(S_K,I(S_K))}{K}
           \le D b_K+\left(1-\frac{m_K}{K}\right)\log(1+2D).          \tag{1}
\]
Indeed for \(y>0\) at most one \(K\) lies in \((y/2,y)\), and the terms \(y/K\) for \(K\ge y\) sum to at most two.
For the second bound use \(\log(1+t)\le t\) through row \(2K-1\).
At most \(K-m_K\) later rows can increase rank, each with \(v_x\le2\).

In particular, suppose at least \(\alpha D\) of these lengths have \(\log(2K)\le A D\) and
\[
                K-m_K\le B K/\log(1+2D)
\]
for positive constants \(\alpha,A,B\).
One of them gives a bound \(6/\alpha+B\) on the left of the second inequality in (1), with a single generator and radius \(K\).
This includes the case of full rank at each of those lengths.

<a id="determinant"></a>
## The converse restriction from integer minors

For \(m=m_K>0\) we have
\[
       b_K\ \ge\ \frac{m}{K}
                      \left(\frac{3 e^{-4H}}{32}\right)^{K/m}.
                                                                         \tag{2}
\]
For \(m=K\) we have the stronger \(b_K\ge e^{-4H}/2\).
Consequently at most \(12e^{4H}\) lengths in any sequence as in (1) have full rank.
Even the number with \(K-m_K\le K/(2(1+H))\) is \(O(e^{4H})\), since then \(m/K\ge1/2\) and \(K/m\le1+1/(1+2H)\).
This limits the number of lengths available for averaging in (1) at the scale of the rounding argument.

For the proof use the [integer basis in C147 v293, (6)](Yin_C_G0147_v293.md#digits).
It gives \(A_i=c_i(L_1,L_2)^{\mathsf T}\), a unimodular integral change of the original pair, with \(l_i=\|c_i\|_2\) satisfying
\[
                   l_1 l_2\le2/\sqrt3,\qquad l_i\ge e^{-H}/\sqrt2 .
\]
In the matrix of the \(K\) shifts of each \(A_i\), keep the \(r=K+m\) selected rows through \(2K-1\) and choose \(r\) columns making a nonzero minor.
Its absolute value is at least one.
Divide every shifted polynomial by \(O\).
Each selected row is now \(e^{-H}\) times its former value plus a combination of earlier selected rows, since every earlier row lies in their span.
Thus the new minor has absolute value at least \(e^{-rH}\).
Next divide each column of type \(i\) by \(l_i\).
The product of these divisors over the chosen columns is at most \((2/\sqrt3)^K(\sqrt2 e^H)^{K-m}\), by removing \(K-m\) columns from the full list.

The squared norm of row \(x\) after both divisions is at most \(2v_x\) by Cauchy–Schwarz on the two coefficients in each \(c_i\).
All first \(K\) rows were selected and have squared norm at most four.
Writing \(J=I(S_K)\cap[K,2K)\), Hadamard's inequality gives
\[
  \frac{e^{-2rH}}{(4/3)^K(2e^{2H})^{K-m}}
                  \le 4^K 2^m\prod_{x\in J} v_x .
\]
The product is therefore at least \((3e^{-4H}/32)^K\), and the arithmetic and geometric mean inequality gives (2).
For full rank, pass directly from the original pair to \(L_1,L_2\) on all \(2K\) columns with determinant one.
After division by \(O\) the squared norms are \(v_x\), so \(e^{-4KH}\le 2^K\prod_{K\le x<2K} v_x\), as claimed.

<a id="support"></a>
## How the polynomial support limits the retained rows

Write \(\Lambda=\operatorname{supp}G\cup\operatorname{supp}P\).
If \(\Lambda\) lies in a translate of
\[
       B(g,R)=\{g\cdot u:u\in\mathbb Z^n,\ \|u\|_\infty\le R\}
\]
with \(g\in\mathbb Z^n\) and positive integers \(n,R\), there is an \(S\) satisfying
\[
   \mathcal L_D(S,I(S))\ll |S|,\qquad
   S\subseteq c+B(g,R'),\qquad R'\ll R n\log(1+2D)                     \tag{3}
\]
for some integer \(c\).
If \(w\) is supported on \(\Lambda\), this bound holds for every \(I\).
The constants are absolute.

Indeed \(0\in\Lambda\) implies \(\Lambda\subseteq B(g,2R)\) by taking differences.
Put \(B_j=B(g,2jR)\) and \(k=\lceil n\log(1+2D)\rceil\).
Two translates of an integer interval of radius \(2kR\) cover one of radius \(4kR\).
Thus \(|B_{2k}|\le 2^n|B_k|\) even with repeated representations, as in the [box argument of C147 v203](Yin_C_G0147_v203.md#shifts).
For some \(k\le j<2k\) we have \(|B_{j+1}|\le 2^{n/k}|B_j|\).
Translate \(B_j\) to a set \(S\) of nonnegative integers.
Since \(I(S)\subseteq S+\Lambda\), at most \((2^{n/k}-1)|S|\ll |S|/\log(1+2D)\) retained rows are outside \(S\).
If \(w\) is supported on \(\Lambda\), every row outside \(S+\Lambda\) also has \(v_x=0\).
Using \(\log(1+Dv_x)\le\log(1+2D)\) proves (3).

In particular, let \(O\) be constant.
Then \(O=e^H\) and \(w\) is supported on \(\Lambda\).
Every nonzero coefficient vector \(u_j=[z^j](L_1,L_2)^{\mathsf T}\) has an independent partner \(u_k\), by nonconstancy of \(G/P\).
Their determinant is a nonzero integer since \(\det M=1\).
As \(\sum_j\|u_j\|_2^2\le2e^{2H}\), we have \(\|u_j\|_2\ge e^{-H}/\sqrt2\) on \(\Lambda\), whence \(|\Lambda|\le4 e^{4H}\).
Take the elements of \(\Lambda\) as generators with radius one.
For \(D\ge e^{4H}\), (3) then gives \(n\log(2nR')\ll D\log(2D)\) for the test over all row sets.

<a id="example"></a>
## A bounded polynomial when the scale is independent of the height

Fix \(C>0\).
For every sufficiently large \(D\) there is an integral pair \(G,P\) with \(M\) the identity, \(P\) a positive constant, \(O=P\), \(G(0)=0\), \([z]G=1\) and \(H\asymp_C D^2\) such that
\[
 \begin{split}
   \mathcal L_D(S,I)\le C|S|\ \text{for all } |I|\le2|S|
        &\quad\Longrightarrow\quad \log |S|\gg_C D^2 ,\\
   \mathcal L_D(\{0\},I(\{0\}))&=o(1).
 \end{split}                                                          \tag{4}
\]
The first assertion concerns every nonempty finite \(S\subseteq\mathbb Z_{\ge0}\).
The estimate in (3) shows why the first assertion gives no such obstruction at the scale \(D\asymp e^{4H}\) used in rounding.

<a id="signs"></a>
### A polynomial with prescribed lower bounds for its coefficients

Let \(p\) be the probability in [C988 v1, (1)](Yin_C_G0988_v1.md#statement) for a large parameter \(Q\).
Choose an integer \(q\ge\max\operatorname{supp}p\) with \(\log q\asymp Q^2\), possible by the support bound.
Set \(b_j=\sqrt{(p(j)+\mathbf1_{\{j=0\}})/2}\) for \(0\le j\le q\), so \(\sum b_j^2=1\).
We give the finite cosine calculation using [Nazarov's maximization over signs](../audits/literature/Naz97/readme.md#signs).
Choose signs \(\sigma_j\in\{-1,1\}\) maximizing \(\int\Phi(X)\,d\nu\) for
\[
          X(\theta)=\sum_{j=0}^q \sigma_j b_j\cos(j\theta),
          \qquad \Phi(r)=\sqrt{1+r^2}-1 .
\]
We have \(\int X^2\,d\nu\le1\), so \(\{|X|>2\}\) has measure at most \(1/4\).
When the \(j\)-th sign is reversed, on \(\{|X|\le2\}\) the segment between the two values lies in \([-4,4]\), where \(\Phi''\ge17^{-3/2}\).
Everywhere else use convexity.
Taylor's inequality and maximality give, for \(b_j>0\),
\[
 \sigma_j\int \Phi'(X)\cos(j\theta)\,d\nu
        \ge b_j\,17^{-3/2}\int_{|X|\le2}\cos^2(j\theta)\,d\nu
        \ge b_j/(4\cdot17^{3/2}).
\]
Indeed the first-order increment is \(-2\sigma_j b_j\Phi'(X)\cos(j\theta)\), and the full integral of the squared cosine is at least \(1/2\).

The function \(f=\Phi'(X)\) is real and even with \(|f|\le1\).
Convolve it with the [Fejér kernel](../audits/literature/Tao10/Yin_U001.md#fejer-rate) \(K_{2q}=(2q)^{-1}|\sum_{j=0}^{2q-1}e^{ij\theta}|^2\).
Expansion gives integral one and multiplier \((1-|j|/(2q))_+\).
Put \(L=2q+1\) and take the real polynomial \(F_0\) with circle values \(\tfrac12 z^L(K_{2q}*f)\).
Its support lies in \([2,4q]\), its maximum modulus on the circle is at most \(1/2\), and
\[
                    |[z^{L+j}]F_0|\ge b_j/(16\cdot17^{3/2})
                    \qquad (0\le j\le q).
\]

<a id="integral"></a>
### Clearing denominators and selecting the actual rows

Take \(P=16L\).
Round every coefficient of \(P F_0\) away from zero to the next integer in absolute value, keeping integers unchanged, and add \(z\) to get \(G\).
For \(F=G/P\) this changes \(F_0\) by at most \(4q/P\) uniformly on the circle, so \(\max |F|\le1\).
Thus \(O=P\), \(H=\log P\asymp Q^2\) and for an absolute \(c_0>0\),
\[
       w(x)=\mathbf1_{\{x=0\}}+|[z^x]F|^2
          \ge c_0\left(p(x-L)+\mathbf1_{\{x=L\}}\right).
\]

If \(\log |S|\le cQ^2\), the constants in [C988 v1, (1)](Yin_C_G0988_v1.md#statement) give more than \(\epsilon |S|\) exterior points \(x\) with \(p(x-S)\ge1/(2Q)\).
Let \(A=\{y\notin S:w(y-S)\ge c_0/(2Q)\}\).
Every such \(x\) has \(x+L\in A\) or \(x\in(S-L)\setminus S\).
The latter set has size at most \(|A|\) since \((S+L)\setminus S\subseteq A\).
Hence \(|A|>\epsilon |S|/2\).
Choose \(J>0\) with \((\epsilon/2)\log(1+J)>C\), and set \(Q=c_0D/(2J)\).
Taking up to \(2|S|\) points of \(A\) proves the first assertion in (4).
For \(S=\{0\}\) the two retained rows are exactly \(0,1\) by the constant term of \(P\) and the coefficient of \(z\) in \(G\).
Thus the retained cost is \(\log(1+D/P^2)=o(1)\), proving the second assertion.

## Assessment history

### Decision rows

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:11 |
| status | proved |
| reason | I accept the rank bounds and the separation between the two row tests at the stated scales. The independent reviewer checked the current analytic denominator argument directly. I do not rely on reconstructing the file hashed in R1473. The example uses much larger height than a matching obstruction for the rounding argument would allow. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | Comparison of arbitrary lists with the lists in the two presentations. |
| statement | [Statement](#statement) | Integral pairs, real matrix, height, analytic mass, prefix ranks, both tests and all three conclusions. |
| argument | [Intervals](#intervals) | Triangular weights, separated lengths, (1) and the conditional averaging bound. |
| argument | [Determinant](#determinant) | Minor, normalization, (2), full rank and both counting bounds. |
| argument | [Support](#support) | Projected boxes, retained rows, mass support, constant denominator and cost in (3). |
| argument | [Example](#example) | Quantifiers, height scale and both assertions of (4). |
| argument | [Signs](#signs) | Maximization, real coefficients, lower bounds, frequency range and uniform norm. |
| argument | [Integral pair](#integral) | Rounding, exterior count, choice of parameters and actual pivots. |
| dependency | [Arbitrary masses](Yin_C_G0988_v1.md#statement) | Real parameter, common finite probability, support size and uniform lower bound (1). |
| dependency | [Walk](Yin_C_G0988_v1.md#walk) | Finite time, injectivity, atom bounds and tails. |
| dependency | [Energy](Yin_C_G0988_v1.md#energy) | Differentiation, symmetry and bounds (4)–(5). |
| dependency | [Boundary](Yin_C_G0988_v1.md#boundary) | Clipping, time tails, persistence and exterior count. |
| dependency | [Probability](Yin_C_G0988_v1.md#mass) | Both boundary cases, truncation, translation and normalization. |
| support | [Sections](Yin_C_G0986_v31.md#rows) | Separate applications of the presentation to two pairs. |
| dependency | [Height](Yin_C_G0147_v293.md#upper) | Nonconstant quotient, determinant one and nonnegative height. |
| dependency | [Analytic denominator](Yin_C_G0147_v199.md#separation) | Real Poisson construction, value at zero and energy before integer separation. |
| dependency | [Adapted basis](Yin_C_G0147_v293.md#digits) | Unimodularity, length bounds in (6) and analytic mass. |
| support | [Row selection](Yin_C_G0147_v293.md#rows) | Rank selection, second moments and entropy cost. |
| support | [Shift estimate](Yin_C_G0147_v310.md#shifts) | Scope of (2) in the entropy comparison. |
| support | [Rounding](Yin_C_G0147_v310.md#rounding) | Exact logarithmic scale, uniform constants and the choice of digit size. |
| dependency | [Box comparison](Yin_C_G0147_v203.md#shifts) | Two translates per coordinate before projection. |
| support | [Nazarov edition](../audits/literature/Naz97/readme.md#edition) | Identity and limits of the English manuscript used. |
| dependency | [Nazarov signs](../audits/literature/Naz97/readme.md#signs) | Maximization and Taylor sign on pages 6–7. |
| dependency | [Fejér kernel](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Kernel and multiplier in the proof of Proposition 9. |
| support | [R2752](../audits/reviews/Yin_R_G2752_v1.md#finding) | Prior coverage of the lower bound and finite probability in v1. |
| support | [R2523](../audits/reviews/Yin_R_G2523_v1.md#finding) | Prior coverage of the height, basis, analytic denominator and row selection. |
| support | [R2554](../audits/reviews/Yin_R_G2554_v1.md#finding) | Prior coverage of the shift estimate and entropy comparison. |
| review | [R2754](../audits/reviews/Yin_R_G2754_v1.md#finding) | Independent verification of the rank estimates, support bounds, analytic construction and the precise range of the example. |

## Current assessment

[Selected decision](#decision-rows)
