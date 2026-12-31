---
author: Yin
---

# Separation by integer-valued polynomials on the coefficients of a monic trace polynomial

<a id="origin"></a>
## The question of nonvanishing

I developed this argument on 31 December 2026 UTC as Sheng Yin's strategy delegate and then as the proof developer under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [question in S74](../strategies/Yin_S_G0074.md#mechanism) asks for a small integer-valued polynomial that is nonzero at the coefficients of a given reciprocal input.
Even an exponentially small binomial polynomial can vanish on every integer in the relevant trace interval.
Here a sum of squares over a grid forces nonvanishing simultaneously on a set specified by a lower bound for the total measure.
The resulting best rate explains which lower bound the method still needs on strict records.

<a id="statement"></a>
## The best rate and the degrees needed for separation

**Definition.**
For an integer \(g\ge1\) and \(c=(c_1,\ldots,c_g)\in\mathbb R^g\) put
\[
 F_c(Y)=Y^g+\sum_{j=1}^g c_jY^{g-j},\qquad
 P_c(z)=z^g F_c(z+z^{-1}),\qquad
 K_g=\{c\in\mathbb R^g:\text{every root of }F_c\text{ belongs to }[-2,2]\}.
\]
We use the [reciprocal lift and Chebyshev normalization of C345 v952](Yin_C_G0345_v952.md#statement) and the [total logarithmic measure of Smy08, §§1–4](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Thus \(m(a\prod_i(z-\alpha_i))=\log|a|+\sum_i\log\max(1,|\alpha_i|)\) for \(a\ne0\), with natural logarithms and all multiplicities.
Write \(\mu(c)=m(P_c)\).
We allow repeated roots, including coincidences within inverse pairs and coincidences after powering.

Let \(\mathcal I_g=\{H\in\mathbb Q[c_1,\ldots,c_g]:H(\mathbb Z^g)\subseteq\mathbb Z\}\).
Write \(\|H\|_{K_g}=\sup_{u\in K_g}|H(u)|\) and use ordinary total degree in the coefficient variables unless a weight is specified.

**Separation rate.**
For every \(c\in\mathbb Z^g\) with \(\mu(c)>0\),
\[
 \sup_{\substack{H\in\mathcal I_g,\ \deg H>0\\ H(c)\ne0}}
            \frac{-\log\|H\|_{K_g}}{\deg H}=\mu(c).                    \tag{1}
\]
Every individual rate in (1) is strictly less than \(\mu(c)\).
For \(0<\delta<1\), \(g\ge1\) and \(\tau>0\) there is one \(H\in\mathcal I_g\) of positive degree \(L\) such that
\[
 \|H\|_{K_g}\le e^{-(1-\delta)\tau L},\qquad
 H(c)\ge1\quad\text{for all }c\in\mathbb Z^g\text{ with }\mu(c)\ge\tau .
                                                                         \tag{2}
\]
For \(0<\tau\le1\) we can take
\[
                 L\le C_\delta\,\frac{g}{\tau}\exp(C_\delta g)          \tag{3}
\]
with a constant depending only on \(\delta\).
Every nonzero polynomial with integer coefficients has norm at least one on \(K_g\).

**Degree bounds for all tests.**
Let \(0\ne H\in\mathcal I_g\) have \(\|H\|_{K_g}<1\).
Give \(c_j\) weight \(j\), let \(q\) be the largest weight of a monomial of \(H\), and take any monomial \(c^\alpha\) of weight \(q\) with nonzero coefficient and minimal ordinary degree among those of weight \(q\).
Then
\[
 \sum_{j=1}^g j\left\lceil\frac{\alpha_j}{4}\right\rceil>g,
 \qquad q>g.                                                            \tag{4}
\]
Writing \(L=\deg H\), we have
\[
 L\ge2,\qquad
 L!\,\|H\|_{K_g}\ge (2L)^{g/(2L)},\qquad
 L>\sqrt{g/2}.                                                         \tag{5}
\]

**Degree bound for the construction in (2).**
For an integer \(n\ge1\) define the monic polynomial and the sum of squares
\[
 P_c^{[n]}(z)=\prod_{i=1}^{2g}(z-\alpha_i^n)
             =\sum_{j=0}^{2g}a_{n,j}(c)z^j,\qquad
 A_n(c)=\sum_{j=0}^{2g}a_{n,j}(c)^2,\qquad B=\binom{4g}{2g},
\]
where \(\alpha_1,\ldots,\alpha_{2g}\) list the roots of \(P_c\).
The construction uses \(H=h(A_n)\) with \(h\in\mathcal I_1\).
For every integer \(n\ge1\),
\[
 \begin{gathered}
 A_n\in\mathbb Z[c_1,\ldots,c_g],\qquad
 \deg A_n=2n,\qquad A_n(K_g)=[2,B],\\
 e^{2n\mu(c)}\le A_n(c)\le Be^{2n\mu(c)}
                          \qquad(c\in\mathbb R^g).
 \end{gathered}                                                         \tag{6}
\]
Consequently every nonzero \(h\in\mathcal I_1\) with \(\|h(A_n)\|_{K_g}<1\) satisfies
\[
                        \deg h(A_n)\ge 2n(B-1).                        \tag{7}
\]
The condition on \(h\) here concerns its values on all of \(\mathbb Z\).

<a id="roots"></a>
## Ordinary degree and the Laurent exponents in each pair

For comparison, [Milne's Theorem 5.36, pp. 99–101](../audits/literature/Mil22/readme.md#symmetric) gives expression in elementary symmetric polynomials over the coefficient ring.
[Shapiro's Theorem 6.33, Corollary 6.34 and Corollary 7.52, pp. 54 and 88](../audits/literature/Sha23/readme.md#polynomials) cover complex factorization and the maximum modulus principle on disks.
The degree and maximum estimates below are proved here.

Write \(F_c(Y)=\prod_{i=1}^g(Y-X_i)\), so \(c_j=(-1)^j e_j(X_1,\ldots,X_g)\) with \(e_j\) the elementary symmetric polynomial.
Set \(X_i=z_i+z_i^{-1}\) for nonzero \(z_i\).
The two roots of \(z^2-X_i z+1\) are \(z_i,z_i^{-1}\).
Write \(\widetilde H\) for the resulting Laurent polynomial.
Its norm on the product of the \(g\) unit circles equals \(\|H\|_{K_g}\), since each \(X_i\) there ranges independently over \([-2,2]\).

For a monomial \(c^\alpha\) the lexicographically largest exponent vector in \(X\) is
\[
          \lambda_i=\sum_{j=i}^g\alpha_j\qquad(1\le i\le g).
\]
Indeed the largest term of \(e_j\) is \(X_1\cdots X_j\).
This gives the same largest vector in the Laurent variables, with coefficient \((-1)^{\sum_j j\alpha_j}\).
The differences \(\lambda_i-\lambda_{i+1}\), with \(\lambda_{g+1}=0\), recover \(\alpha\).
Thus the largest of the leading vectors survives in any nonzero linear combination of distinct monomials.
Its first entry is the ordinary degree \(L\), and every exponent in each variable has absolute value at most \(L\).
In particular \(\widetilde H\ne0\).

Conversely, an integral symmetric polynomial in \(X\) of degree at most \(l\) in each variable is an integral polynomial in the \(c_j\) of ordinary degree at most \(l\).
Its largest exponent vector is weakly decreasing by symmetry.
Subtract the matching multiple of \(c^\alpha\) given by the differences above, using the leading sign.
The separate degree stays at most \(l\) and the largest vector strictly decreases in a finite set.
This proves the assertion by iteration.

The integral of \(|\widetilde H|^2\) against Haar probability on the product of circles equals the sum of squared moduli of its Laurent coefficients by orthogonality.
For \(H\) with integer coefficients those coefficients are integers, so a nonzero \(H\) has norm at least one.
For the larger class \(\mathcal I_g\) the denominators are essential.

Choose \(|z_i|\ge1\) in each inverse pair over an arbitrary \(c\), so that \(\sum_i\log|z_i|=\mu(c)\).
In a single variable \(z_i\), with the others fixed, \(G(w)=w^L\widetilde H(\ldots,w^{-1},\ldots)\) is a polynomial in \(w\).
Apply the maximum modulus principle at \(w=1/z_i\), bounding \(|\widetilde H|\) by \(|z_i|^L\) times the supremum with this variable on the unit circle.
For this polynomial case, a nonconstant \(G\) cannot attain its maximum modulus in the interior of the closed unit disk.
On a small circle centered at such a point the mean of \(|G|^2\) would exceed its central value by the sum of the squared nonconstant Taylor coefficients weighted by the corresponding even powers of the radius.
Repeat the bound in each variable.
This gives
\[
                  |H(c)|\le e^{L\mu(c)}\|H\|_{K_g}.                   \tag{8}
\]
If \(L>0\), \(H(c)\ne0\) and \(\mu(c)>0\), start with a pair having \(|z_i|>1\).
The polynomial in \(w\) for this first step is nonzero and satisfies \(G(w)=w^{2L}G(1/w)\) by inversion symmetry.
A nonzero constant cannot satisfy this identity.
The first maximum modulus bound is therefore strict.
For \(H\in\mathcal I_g\) and integral \(c\) with \(H(c)\ne0\) we have \(|H(c)|\ge1\), giving the strict upper bound in (1).

<a id="powers"></a>
## The coefficient norm after powering

Use \(C_0(Y)=2\), \(C_1(Y)=Y\) and \(C_{j+1}(Y)=YC_j(Y)-C_{j-1}(Y)\) for \(j\ge1\).
The recurrence gives \(C_j(w+w^{-1})=w^j+w^{-j}\) and \(C_j\) is monic integral for \(j\ge1\).
This is the normalization \(2T_j(Y/2)\) of the first-kind Chebyshev identity in [C43 v2, §1, DLMF 18.5.1](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope).
In particular \(C_j\) maps \([-2,2]\) onto itself.
For \(-2\le u\le2\) every root of \(C_j(Y)+u\) is in this interval.
Indeed write any such root as \(w+w^{-1}\), so \(w^j\) solves \(v^2+uv+1=0\) and has modulus one.
This includes the endpoints and allows repeated roots.

For each inverse pair the powered quadratic gives
\[
                  P_c^{[n]}(z)=\prod_{i=1}^g(z^2-C_n(X_i)z+1).
\]
Each coefficient is a symmetric polynomial in the \(X_i\) with integer coefficients and separate degrees at most \(n\), hence has ordinary degree at most \(n\) in \(c\) by the [leading vector calculation](#roots).
The coefficient \(a_{n,2g-1}=-\sum_i C_n(X_i)\) has separate degree exactly \(n\), so its ordinary degree in \(c\) is \(n\).
The homogeneous part of degree \(2n\) in \(A_n\) is a sum of squares of real homogeneous polynomials of degree \(n\), one of which is nonzero.
It cannot vanish identically.
This gives the degree in (6) even if some powers at a particular input coincide.

For the measure estimates we use the elementary coefficient bound and Landau's inequality, recorded for integer polynomials in [MV226, version 1.0 at 25cfec7, §2](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform).
We give the argument for the real coefficient vectors here.
The powered list retains multiplicities, so \(m(P_c^{[n]})=n\mu(c)\).
Every product of a subset of its roots has modulus at most \(e^{n\mu(c)}\).
Expansion gives \(|a_{n,j}(c)|\le\binom{2g}{j}e^{n\mu(c)}\), and \(\sum_j\binom{2g}{j}^2=B\) by taking the middle coefficient in \((1+z)^{4g}\).
For the opposite bound, replace each factor \(z-\beta\) with \(|\beta|>1\) by \(|\beta|(z-1/\overline\beta)\).
This preserves its modulus on the unit circle.
The modified polynomial has leading coefficient \(e^{n\mu(c)}\).
The integral of its squared modulus in circle probability is at least the square of this coefficient by orthogonality.
The original polynomial has real coefficients, so the same integral equals \(A_n(c)\).
This proves the two inequalities in (6).

On \(K_g\) the powered quadratics run through all reciprocal lifts in \(K_g\) by surjectivity of \(C_n\) on the interval.
The leading and constant coefficients are one, so \(A_n\ge2\).
The polynomial \(z^{2g}+1\) realizes equality, since its roots pair by inversion on the circle.
Taking all powered roots equal to one gives \((z-1)^{2g}\) and realizes \(B\).
The continuous image of \([-2,2]^g\) under the elementary symmetric coefficient map is \(K_g\), so \(A_n(K_g)\) is connected.
This completes (6).

Every \(h\) in (7) vanishes at all \(B-1\) integers from \(2\) through \(B\) by integrality and the strict norm bound.
Since \(h\ne0\), its degree is at least \(B-1\).
The leading term in the composition gives \(\deg h(A_n)=2n\deg h\), proving (7).
Here \(B\ge16^g/(4g+1)\) since it is the largest coefficient in \((1+z)^{4g}\).

<a id="binomial"></a>
## Integer values and the size of the coefficients

For integers \(r\ge1\) and \(k\ge0\), a basis over \(\mathbb Z\) of the elements of \(\mathcal I_r\) of degree at most \(k\) is
\[
       B_\beta(x)=\prod_{i=1}^r\binom{x_i}{\beta_i},
       \qquad \beta\in\mathbb Z_{\ge0}^r,\quad |\beta|\le k .
\]
Here \(|\beta|=\sum_i\beta_i\), \(\beta!=\prod_i\beta_i!\), and \(\binom{x}{j}=x(x-1)\cdots(x-j+1)/j!\) with empty product one.
We use the [finite differences in C986 v7, proof of (7)](Yin_C_G0986_v7.md#covering) on the coordinate lattice.
The leading monomial \(x^\beta/\beta!\) gives triangularity by total degree over \(\mathbb Q\).
For a polynomial \(Q\) in this basis the coefficient of \(B_\beta\) is \((\prod_i\Delta_i^{\beta_i})Q(0)\), where \(\Delta_i\) takes the forward difference in coordinate \(i\).
Indeed \(\Delta\binom{x}{j}=\binom{x}{j-1}\) for \(j\ge1\) and a difference kills a constant.
Evaluation at zero after these differences picks out just the indicated coefficient, which is an integer for \(Q\in\mathcal I_r\).
Conversely \(\binom{-b}{j}=(-1)^j\binom{b+j-1}{j}\) for integers \(b\ge1\), so every basis element is integer-valued on the full lattice.
Since \(\beta!\) divides \(k!\) for \(|\beta|\le k\), this also gives
\[
                      k!Q\in\mathbb Z[x_1,\ldots,x_r].                 \tag{9}
\]

For \(k\ge1\), \(R>0\) and \(D=\binom{k+r}{r}\), there exists a nonzero \(Q\in\mathcal I_r\) of degree at most \(k\) with
\[
       \|Q\|_{[-R,R]^r}
       \le 2D\left(\frac{e(r+1)R}{k}\right)^{kr/(r+1)}.                \tag{10}
\]
To see this, multiply the coefficient of each \(x^\beta\) by \(R^{|\beta|}\).
The vectors of scaled coefficients of the \(B_\beta\) generate a full lattice in \(\mathbb R^D\) with covolume
\[
                     V=\prod_{|\beta|\le k}\frac{R^{|\beta|}}{\beta!}.
\]
Adjoining the slack coordinate \(k-|\beta|\) gives all weak compositions of \(k\) into \(r+1\) parts.
By symmetry each coordinate has average \(k/(r+1)\).
For \(a\ge1\), summing \(\log j\) and comparing with the integral of \(\log x\) from \(1\) to \(a\) gives \(\log(a!)\ge a\log a-a\).
Use the same inequality at zero with \(0\log0=0\).
Averaging the convex function \(x\log x-x\) in each of the first \(r\) coordinates gives
\[
           V^{1/D}\le
           \left(\frac{e(r+1)R}{k}\right)^{kr/(r+1)}.
\]

For the strict volume argument see [Fuk19, Spring 2019, §1.3, Theorems 1.3.1–1.3.2, pp. 10–11](../audits/literature/Fuk19/readme.md#edition) and its use in [C147 v227, proof of (8)](Yin_C_G0147_v227.md#lattice).
A cube of side \(2V^{1/D}\) has volume greater than \(V\).
The average number of points of a translated lattice in this cube, over a fundamental parallelepiped with probability measure, is the cube volume divided by \(V\), by tiling.
Two points of one translate in the cube give a nonzero lattice difference of supremum norm at most \(2V^{1/D}\).
For the corresponding \(Q\) each monomial term on the box has absolute value at most this bound.
Summing the \(D\) bounds proves (10).

<a id="grid"></a>
## Forcing a nonzero value by affine substitutions

Fix integers \(M\ge2\), \(r\ge1\) and \(n\ge1\).
Take
\[
 k=M^2-1,\qquad D=\binom{k+r}{r},\qquad R=(M-1)(B+1),\qquad
 E=\{0,\ldots,M-1\}.
\]
Choose one nonzero \(Q\) satisfying (10) with these parameters and put
\[
 h(t)=\sum_{a,b\in E^r} Q(a+bt)^2,\qquad H(c)=h(A_n(c)).
                                                                         \tag{11}
\]
For every integer \(t\), all the coordinates of \(a+bt\) are integers.
Thus \(h\in\mathcal I_1\) and (6) gives \(H\in\mathcal I_g\).

For every integer \(t\ge M\) the set \(S_t=\{a_0+b_0t:a_0,b_0\in E\}\) has \(M^2=k+1\) elements.
Indeed two equal values would give a multiple of \(t\) of absolute value at most \(M-1\) on subtracting their first digits, so both digits agree.
The vectors \(a+bt\) run over the whole Cartesian product \(S_t^r\).
A polynomial of degree at most \(k\) in each coordinate vanishing there is zero.
Fixing the other coordinates in \(S_t\) first forces every coefficient in the first variable to vanish on \(S_t^{r-1}\) by univariate interpolation, and induction gives the assertion.
Total degree at most \(k\) suffices for these separate bounds.
Consequently \(h(t)\ge1\) for every such \(t\), since a nonzero value in (11) is an integer.

Let \(d\) be the largest degree in \(t\) among the nonzero restrictions \(Q(a+bt)\).
There is at least one such restriction by the preceding argument.
The coefficient of \(t^{2d}\) in \(h\) is a sum of squares of the leading coefficients of the restrictions of degree \(d\), hence is positive.
Thus
\[
                       \deg h=2d,\qquad \deg H=4nd\le4nk.               \tag{12}
\]
This accounts for possible vanishing of the highest homogeneous part of \(Q\) on the chosen slopes.

On \(K_g\), (6) puts each coordinate of \(a+bA_n(c)\) in \([-R,R]\).
There are \(M^{2r}\) summands and \(R/k=(B+1)/(M+1)\), so (10) gives
\[
 \|H\|_{K_g}\le M^{2r}(2D)^2
        \left(\frac{e(r+1)(B+1)}{M+1}\right)^{2kr/(r+1)}.              \tag{13}
\]

<a id="uniform"></a>
## Choosing the parameters before the input

Fix \(0<\delta<1\) and choose an integer \(r\ge1\) such that \(1/(r+1)\le\delta/3\).
Next choose \(A\ge1\), depending only on \(\delta\) and this choice of \(r\), so large that
\[
  \frac{\log16+\log(2e(r+1))}{2A}\le\frac{\delta}{3},
  \qquad
  \lfloor e^{2A}\rfloor^2-1\ge\frac{3(3r+1)}{\delta}.
\]
For every \(\tau>0\) put \(n=\lceil Ag/\tau\rceil\) and \(M=\lfloor e^{2n\tau}\rfloor\).
Since \(n\tau\ge Ag\), we have \(M\ge2\) and \(k=M^2-1\ge3(3r+1)/\delta\).
Whenever \(c\in\mathbb Z^g\) and \(\mu(c)\ge\tau\), the integer \(A_n(c)\) is at least \(e^{2n\tau}\) by (6).
The same grid and the same \(Q\) in (11) therefore work for every such \(c\).

Taking logarithms in (13) yields
\[
 \frac{-\log\|H\|_{K_g}}{4nk}
 \ge \frac{r}{r+1}
       \left(\frac{\log(M+1)}{2n}
                   -\frac{\log(e(r+1)(B+1))}{2n}\right)
       -\frac{r\log M+\log(2D)}{2nk}.                                 \tag{14}
\]
The norm is positive because \(h\) is nonzero and \(A_n(K_g)\) is a nondegenerate interval.
The first term inside the parentheses is at least \(\tau\).
Since \(B\le16^g\) and \(n\ge Ag/\tau\), the second is at most \(\delta\tau/3\).
Counting all coordinate choices from \(0\) through \(k\) gives \(D\le(k+1)^r=M^{2r}\).
Using \(\log2\le\log M\le2n\tau\), the last fraction in (14) is at most \((3r+1)\tau/k\le\delta\tau/3\).
The right side of (14) is therefore at least \((1-\delta)\tau\).

In particular \(\|H\|_{K_g}<1\).
Since \(h(t)\ge1\) for integers \(t\ge M\), this excludes \(d=0\) in (12).
Dividing the positive numerator in (14) by \(L=4nd\le4nk\) proves (2).
For \(0<\tau\le1\) we have \(n\le(A+1)g/\tau\) and \(k<e^{4n\tau}\le e^{4(A+1)g}\), proving (3) with \(C_\delta=4(A+1)\).
For \(\tau>1\) the choice of \(n\) and estimate (14) still hold, with \(L\le4\lceil Ag/\tau\rceil\exp(4(Ag+\tau))\).
Taking \(\tau=\mu(c)>0\) in (2) and letting \(\delta\) tend to zero proves the lower bound in (1), including \(\mu(c)>1\).
Together with (8) this proves the exact rate.

<a id="weights"></a>
## Interpolation with repeated factors of the coefficient monomial

Suppose \(0\ne H\in\mathcal I_g\) and \(\|H\|_{K_g}<1\).
Then \(H\) vanishes on \(K_g\cap\mathbb Z^g\), and it cannot be a constant.
Take \(q\) and \(\alpha\) as in (4) and write \(p_\alpha\ne0\) for the coefficient of \(c^\alpha\).
Suppose that \(s_0=\sum_j j\lceil\alpha_j/4\rceil\le g\).
For each \(j\) with \(\alpha_j>0\), split \(\alpha_j\) into \(\lceil\alpha_j/4\rceil\) positive parts of size at most four.
Index all parts by \(i=1,\ldots,m\), calling the part \(b_i\) and its corresponding index \(j_i\).
Thus
\[
 \sum_i j_i=s_0,\qquad
 \sum_{i:j_i=j}b_i=\alpha_j,\qquad
 \sum_i j_i b_i=q,\qquad \sum_i b_i=|\alpha|.
\]
Introduce one indeterminate \(u_i\) for each part and substitute into \(H\) the coefficients \(c_l(u)\) of
\[
     Y^{g-s_0}\prod_{i=1}^m(C_{j_i}(Y)+u_i)
                 =Y^g+\sum_{l=1}^g c_l(u)Y^{g-l}.                     \tag{15}
\]
At every point of \(\{-2,-1,0,1,2\}^m\) this polynomial has integer coefficients and all its roots in the interval by the [Chebyshev calculation](#powers).
Repeated factors satisfy the same condition.
Thus \(H(c(u))\) vanishes on this whole grid.

Give \(u_i\) weight \(j_i\).
In forming \(c_l(u)\), choosing \(u_i\) in a factor of (15) costs \(j_i\) degrees of \(Y\) from the leading term.
All other losses of degree are nonnegative.
Consequently \(c_l(u)\) has weight at most \(l\), and its part of weight \(l\) is
\[
                  \sum_{\substack{I\subseteq\{1,\ldots,m\}\\
                                   \sum_{i\in I}j_i=l}}
                           \prod_{i\in I}u_i .
\]
For \(l\ge1\) this part has no constant term and its linear part is \(\sum_{i:j_i=l}u_i\).

To contribute to \(u^b\) of weight \(q\), a monomial of \(H\) must have weight \(q\) and use only these parts of full weight.
Its ordinary degree is at least \(|\alpha|\) by the choice of \(\alpha\).
Each factor contributes at least one variable, and \(u^b\) has ordinary degree exactly \(|\alpha|\).
Thus only the linear parts can contribute and the counts for each \(j\) force the monomial \(c^\alpha\).
It follows that
\[
            [u^b]H(c(u))=p_\alpha\,
                         \frac{\prod_j\alpha_j!}{\prod_i b_i!}\ne0.
\]
Apply \(\prod_i\Delta_i^{b_i}\) to \(H(c(u))\) at \((-2,\ldots,-2)\).
All values involved lie on the grid because \(b_i\le4\).
The difference kills a monomial with any exponent smaller than \(b_i\) in coordinate \(i\).
A vector of exponents dominating \(b\) with one strict inequality has weight greater than \(q\) and cannot occur.
The difference is therefore \(\prod_i b_i!\) times the displayed nonzero coefficient, contradicting grid vanishing.
This proves the first inequality of (4), and \(q=\sum_j j\alpha_j\ge s_0\) gives the second.

<a id="orbit"></a>
## Counting distinct modes of the Laurent polynomial

Since \(q\le gL\), (4) excludes \(L=1\).
Among the monomials of weight \(q\) choose one with lexicographically largest leading vector \(\lambda\) from the [root expansion](#roots).
It may differ from the monomial used for interpolation.
The coefficient of \(z^\lambda\) survives in \(\widetilde H\), since the other monomials of weight \(q\) have smaller leading vectors and each monomial of lower weight has every Laurent exponent vector of sum of absolute values less than \(q\).
Here \(\sum_i\lambda_i=q\) and \(0\le\lambda_i\le L\), so the number \(s\) of positive entries satisfies \(s>g/L\).

By (9) every nonzero Laurent coefficient of \(\widetilde H\) has absolute value at least \(1/L!\).
Permuting the pairs and inverting any subset of them preserves \(\widetilde H\).
The orbit of \(\lambda\) has at least \(2^s\binom gs\) distinct elements, since we may choose the support and all signs independently even with repeated positive entries.
Orthogonality gives
\[
        L!\,\|H\|_{K_g}\ge\sqrt{2^s\binom gs}
                        \ge (2g/s)^{s/2}.
\]
The second inequality follows by multiplying \((g-i)/(s-i)\ge g/s\) for \(0\le i<s\).
The concave function \(x\log(2g/x)\) takes its minimum on \([g/L,g]\) at an endpoint.
The value at \(g/L\) is at most the value at \(g\) because \(2L\le2^L\) for integers \(L\ge2\).
This gives the norm estimate in (5).
If \(g\ge2L^2\), the right side of that estimate is at least \((2L)^L>L!\), a contradiction.
This proves (5).

<a id="limits"></a>
## The trace interval and the missing estimate on records

For a single linear trace \(T=-c_1\) the range on \(K_g\) is \([-2g,2g]\).
Every \(h\in\mathcal I_1\) with \(\|h(T)\|_{K_g}<1\) vanishes at every integer of that interval.
For example \(h(T)=\binom{T+4g}{8g+1}\) has exponentially small norm.
Indeed for \(x=T+4g\in[j,j+1]\) with \(2g\le j<6g\) integral, the absolute numerator is at most \((j+1)!(8g-j)!\) by bounding the factors on either side of \(x\).
Thus
\[
 \left|\binom{x}{8g+1}\right|\le\binom{8g+1}{j+1}^{-1}
            \le\binom{8g+1}{2g}^{-1}\le4^{-2g}.
\]
The construction (11) forces a nonzero value once \(A_n(c)\ge M\), at the exponential degree cost in (7).
The proof of (7) uses integer values of the outer polynomial throughout the scalar interval at integer arguments.
It leaves open the cost for a rational outer polynomial known to be integer-valued only on \(A_n(\mathbb Z^g)\), and for general polynomials in the coefficients.

For the [family in C1005 v2, (1)](Yin_C_G1005_v2.md#statement) we use the positive uniform lower bound \(c_2\) there and the monic irreducible integral reciprocal form, at the scope of [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding).
Here write \(\kappa\) for that lower bound to distinguish it from the second coordinate of a trace polynomial.
An irreducible reciprocal polynomial of positive measure in this family has no root \(1\) or \(-1\), so inverse pairing gives even degree \(2g\).
Such a polynomial has integral trace coefficients because dividing by \(z^g\) yields an integral linear combination of \(1\) and \(z^j+z^{-j}=C_j(z+z^{-1})\) with coefficient one at \(j=g\).
Taking \(\tau=\min(1,\kappa)\) in (2) separates the family with a uniform rate.
The lower bound on measure supplies the threshold here.
Whether some fixed multiple of \(g\) suffices for general tests at a uniform positive rate along an infinite subsequence of this family remains open in this argument.

For the [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) we use the reduction at the scope of [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
If the unrestricted gap fails, there are monic minimizers of the least positive total logarithmic measure through degree \(2g\), strictly below the minimum through degree \(2g-1\), with measures tending to zero.
Eventually they are irreducible reciprocal units and admit the integral trace representation above.
On any such sequence (8) forces every positive rate with nonzero evaluation to tend to zero.
The lower construction in (2) recovers a prescribed fraction of each positive measure, and a uniform positive rate would still require an independent argument using the record hypotheses.

## Assessment history

### Decision optimal-rate

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:46 |
| status | proved |
| reason | I adopt (1) through (7) at the displayed quantifiers after R3034. I checked the strict maximum argument, the count of distinct affine nodes on the entire indicated integer set and the cost in ordinary degree before taking a supremum. The lower degree bound in (7) uses integer values of the outer polynomial on every integer. The threshold in (2) is prescribed. The equality in (1) does not give a positive rate uniform over shrinking inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v2](#statement) | The optimal separation rate equals the positive measure of the input. One polynomial works for all inputs above any prescribed positive threshold. Composition with one powered sum of squares has a large degree cost. |
| argument | [Inverse pairs](#roots) | Ordinary degree controls the exponents and the upper bound is strict. |
| argument | [Powering](#powers) | Range and degree of the sum of squares. |
| argument | [Integer values](#binomial) | Interpolation and the volume estimate. |
| argument | [Grid of values](#grid) | Nonvanishing of the sum of squares after substitution. |
| argument | [Uniform choice](#uniform) | Parameters independent of the particular input. |
| argument | [Weighted degree](#weights) | Restrictions on leading monomials. |
| argument | [Orbit size](#orbit) | Frequency count and degree lower bounds. |
| argument | [Scope](#limits) | The remaining input requirement. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#statement) | Trace normalization. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [Sha23](../audits/literature/Sha23/readme.md#polynomials) | Complex factorization and maximum modulus. |
| dependency | [C43 v2](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Chebyshev conventions. |
| dependency | [MV226](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform) | Powered coefficients. |
| dependency | [C986 v7](Yin_C_G0986_v7.md#covering) | Finite differences. |
| dependency | [Fuk19](../audits/literature/Fuk19/readme.md#edition) | Strict volume argument. |
| dependency | [C147 v227](Yin_C_G0147_v227.md#lattice) | Earlier use of that argument. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#statement) | Bounded measure calibration. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| support | [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding) | Review scope for the calibration. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Review scope for the reduction. |
| review | [R3034](../audits/reviews/Yin_R_G3034_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-optimal-rate)
