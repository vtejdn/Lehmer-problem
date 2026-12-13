---
author: Yin
---

# Joint Taylor divisibility and the capacity cost of integral radicals

On 2026-12-12 UTC the research delegate for Yin developed this project deduction for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The starting points were the coordinating agent's proposed dyadic powers and the [joint evaluation question in S9](../strategies/Yin_S_G0009.md#joint-evaluation-question).
The [earlier Boolean differences](../ledger/Yin_L_G0455_v1.md#joint-evaluation-test) identify some column factors.
Here the proposed upper bound counts the entire common divisor of maximal minors on a specified longer window.
The argument uses the candidate [local estimate in C858 v5](Yin_C_G0858_v5.md#local).
The analytic comparison below retains the same Taylor rows and the same normalization.
These are candidate proofs with no inherited review of the new statements.

<a id="joint"></a>
## The joint Taylor map

Fix an integer \(b\ge2\) and a squarefree \(S\in\mathbb Z[x]\) of degree \(n\ge1\) with leading and constant coefficients in \(\{1,-1\}\).
Write \(\alpha_1,\ldots,\alpha_n\) for its roots and \(D=|\operatorname{disc} S|\).
Let \(E/\mathbb Q\) be a finite Galois extension containing the roots and all the coefficient data below, with ring of integers \(\mathcal O_E\).
Suppose \(K\ge2\) series \(g_i\in1+x\mathcal O_E[[x]]\) satisfy
\[
 b g_i'/g_i=\sum_{\ell=1}^n\frac{c_{i\ell}}{x-\alpha_\ell},
 \qquad c_{i\ell}\in\mathbb Z .
 \tag{1}
\]
For every \(i\ne j\) assume \(b\nmid c_{i\ell}-c_{j\ell}\) on at least \(n_*\ge1\) distinct sites \(\ell\).
Use \(R\) series
\[
 f_u=\sum_{i\in I_u}\lambda_{ui}g_i\in\mathbb Z[[x]],
 \quad 1\le u\le R\le K ,
\]
where the nonempty supports \(I_u\) are disjoint, \(\lambda_{ui}\in\mathcal O_E\), and at each finite place each support has at least one unit coefficient.
In particular these hypotheses hold for disjoint complete Galois orbit sums with one copy of each term and coefficient one, if Galois acts by permuting the \(g_i\).
Invariance and integrality then give rational integers coefficient by coefficient.
The unit condition concerns the coefficients in the expansion, even when the constant term of the orbit sum is divisible by a prime.

For \(N\ge1\) let
\[
 L_N=KN+\binom K2(n-1),\qquad
 T_N=\Big([x^t]\big(x^j f_u\big)\Big)_{
          0\le t<L_N,\ 1\le u\le R,\ 0\le j<N}.
 \tag{2}
\]
There are \(RN\) columns.
The matrix has full column rank, and the positive gcd \(G_N\) of all its maximal minors satisfies
\[
 \begin{split}
 \limsup_N\frac{v_p(G_N)}{(RN)^2}
     &\le \frac{\binom{K+1}{3}}{R}\frac{2v_p(D)}{n_*^2},\\
 \limsup_N\frac{\log G_N}{(RN)^2}
     &\le \frac{\binom{K+1}{3}}{R}
            \left(\frac{2\log D}{n_*^2}+\frac b{n_*}\right).
 \end{split}                                                       \tag{3}
\]
All Taylor limits in this file hold with the algebraic data and the number of columns per shift fixed.
In particular the second bound includes primes varying with \(N\).
It does not bound the full divisibility of a single chosen minor from above.

<a id="wronskian"></a>
## Differential elimination with all column costs

Fix a rational prime \(p\) and a place of \(E\) above it, extending \(v_p\) with \(v_p(p)=1\).
Use the minimum coefficient valuation \(v_G\) on polynomials and its extension to rational functions.
Write \(\partial=bS\,d/dx\).
By (1),
\[
 \partial(Qg_i)=g_i\left(bS Q'+Q\sum_\ell c_{i\ell}S/(x-\alpha_\ell)\right).
\]
The polynomial operator in parentheses preserves local integrality and increases degree by at most \(n-1\).
The roots of \(S\) are units at the chosen place.

Take \(1\le m\le N\) and the \(Rm\) columns of shifts \(0,\ldots,m-1\).
Suppose a primitive combination over \(\mathbb Z_p\) vanishes modulo \(p^s\) in the first \(L_m\) rows, \(s\ge1\).
Write the series as \(\sum_u B_u f_u\) with \(\deg B_u<m\).
On expanding in the \(g_i\) the coefficients are the polynomials \(\lambda_{ui}B_u\).
Disjointness prevents cancellation at this stage, and the unit condition gives at least one primitive polynomial because some \(B_u\) is primitive.
Discard zero polynomials and renumber the remaining terms \(1,\ldots,k\) with \(k\le K\).
Factor out their respective contents over the local ring, giving
\[
                   \sum_{i=1}^k z_i Q_i g_i,
 \qquad \deg Q_i<m,\quad v_G(Q_i)=0,\quad
 v_p(z_i)\ge0,\quad \min_i v_p(z_i)=0.
\]
The factored scalars remain in the relation.

For an ordered subtuple \(J\) of size \(l\) write
\[
 W_J=\det(\partial^a(Q_i g_i))_{0\le a<l,\ i\in J}
        =P_J\prod_{i\in J}g_i,\qquad
 d_l=l(m-1)+\binom l2(n-1).
\]
Use \(W_\varnothing=P_\varnothing=1\).
The row bounds above give integral polynomials \(P_J\) of degree at most \(d_l\) when nonzero.
In the full determinant replace a column whose \(z_i\) is a unit by the displayed relation and its derivatives.
This multiplies the determinant by that unit.
One application of \(\partial\) loses at most one known Taylor coefficient and preserves divisibility by \(p^s\) in the remaining prefix.
The determinant therefore vanishes modulo \(p^s\) in all degrees below \(L_m-k+1\).
Division by the series units \(\prod_i g_i\) preserves the vanishing.
Since \(d_k<L_m-k+1\), this proves \(v_G(P_{1,\ldots,k})\ge s\), provided nonvanishing, which we next verify.

### A product identity

For \(i<j\) let \(J=(1,\ldots,i-1)\) and write
\[
 C_{ij}=\frac{\partial(W_{J,j}/W_{J,i})}{W_{J,j}/W_{J,i}}.
\]
The two-column determinant identity in our order is
\[
 W_{J,i,j}W_J
   =W_{J,i}\partial W_{J,j}-W_{J,j}\partial W_{J,i}
   =W_{J,i}W_{J,j} C_{ij}.                                    \tag{4}
\]
For the classical Wronskian construction see Yu. Yu. Berest and A. P. Veselov, [*Huygens' principle and integrability*, Russian Math. Surveys 49:6 (1994), p. 38, (3.48)–(3.50)](https://www.mathnet.ru/eng/rm1247).
The public English text was consulted for the construction, with the [column-order qualification in the independent review](../audits/reviews/Yin_R_G1499_v1.md#finding).
The order used here agrees for ordinary differentiation with Satoru Odake, [arXiv:2003.00219v2, (1) on p. 2 and (5) on p. 4](https://azusa.shinshu-u.ac.jp/~odake/paper/2003.00219v2.pdf#page=2).
We fix the sign directly for the present derivation with the following argument.
Apply column elimination to the two last columns to kill their entries in the first \(|J|\) rows, using \(W_J\ne0\).
Their entries in the next row are \(W_{J,i}/W_J,W_{J,j}/W_J\).
In the final row they are \((\partial W_{J,i})/W_J,(\partial W_{J,j})/W_J\), since differentiating a determinant of consecutive derivative rows leaves only the last-row derivative.
Expanding the resulting two-by-two determinant proves (4).

Inductively start with the nonzero \(W_i=Q_i g_i\).
When the two size-\(i\) determinants in (4) are nonzero, \(C_{ij}\) equals
\[
 S\left[b\left(\frac{P_{J,j}'}{P_{J,j}}-\frac{P_{J,i}'}{P_{J,i}}\right)
        -\sum_\ell\frac{c_{i\ell}-c_{j\ell}}{x-\alpha_\ell}\right].
 \tag{5}
\]
The expression in brackets is rational.
At a site where \(c_{i\ell}\not\equiv c_{j\ell}\pmod b\) its residue is nonzero, since the first term has residue in \(b\mathbb Z\).
Thus (4) gives nonvanishing for the next size, for every allowed final column.
Dividing (4) by \(W_J W_{J,i}\) and telescoping as \(i\) runs from one to \(j-1\) gives
\[
 \frac{W_{1,\ldots,j}}{W_{1,\ldots,j-1}}
          =Q_jg_j\prod_{i<j}C_{ij},\qquad
 P_{1,\ldots,k}=\prod_{j=1}^k Q_j\prod_{i<j\le k} C_{ij}.          \tag{6}
\]
The second equality is in the rational function field.
The primitive polynomial factors have Gauss valuation zero.
A single surviving column already makes a positive precision impossible.

<a id="sum"></a>
### Summation over the full matrix

Let \(C=\max_{i,j,\ell}|c_{i\ell}-c_{j\ell}|\ge1\), \(D_p=v_p(D)\), and let \(\delta_{\max,p}\) be the largest \(v_p(S'(\alpha_\ell))\).
Apply [C858 v5, (4)](Yin_C_G0858_v5.md#local) to (5).
The two polynomials have total degree at most \(2d_i\), and one may use any \(n_*\) sites of that pair with distinct residues modulo \(b\).
All separation radii are computed with the full \(S\), even for a site set of smaller cardinality.
Consequently
\[
 s\le B_p(m):=\sum_{i=1}^{K-1}(K-i)
 \begin{cases}
 \delta_{\max,p}+4d_i D_p/n_*^2+\log_p(C+2bd_i),&D_p>0,\\
 \lfloor\log_p(C+2bd_i/n_*)\rfloor,&D_p=0 .
 \end{cases}                                                       \tag{7}
\]
Indeed (6) adds the local bounds, and the displayed nonnegative terms allow enlargement from \(k\) to \(K\).
The good-prime floor uses an ordinary integer residue, even if the field used for the columns is ramified.
A kernel over \(\mathbb Q_p\) would give unbounded precision for a primitive vector.
This proves full rank with the stated rows.

Let the \(RN\) Smith valuations of the rational integer matrix \(T_N\) be in nondecreasing order.
The one of index \(Rm\) is at most \(B_p(m)\).
As in [C858 v5, the Smith comparison](Yin_C_G0858_v5.md#smith), intersect the last \(RN-Rm+1\) input directions with the subspace on these \(Rm\) columns and take a primitive vector there.
Restriction of its output to the first \(L_m\le L_N\) rows cannot lower its precision.
Thus the sum of all the valuations is at most \(R\sum_{m=1}^N B_p(m)\).
This is an estimate on the actual integer matrix, with no division by a Galois orbit size or assumption of independent local choices of the original columns.

For fixed data,
\[
 \sum_{i=1}^{K-1}(K-i)i=\binom{K+1}3,\qquad
 \sum_{m=1}^N d_i=iN^2/2+O_{K,n}(N).
\]
For each bad prime the constant and logarithmic terms in (7) sum to \(o(N^2)\).
This proves the first inequality of (3) and supplies the total \(2\log D\) term after summing over the finite bad set.
For all other primes, at each \(i,m\) the logarithmically weighted floor contributes at most \(\psi(C+2bd_i/n_*)\).
Use \(\psi(y)=y+o(y)\) as \(y\to\infty\), the modulus-one case of [Ked07, Theorem 4, p. 3](../literature/pdf/Ked07.pdf#page=3) at the [checked statement scope](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz).
Summation gives \(R\binom{K+1}3 bN^2/n_*+o(N^2)\) as an upper bound for these primes, which proves (3).
No prime number theorem uniform in the input is needed for this order of limits.

<a id="powers"></a>
## Application to powers of one radical

Take \(f\) from [C858 v5, (3)](Yin_C_G0858_v5.md#scalar), including a coprime ratio with squarefree numerator and denominator, and suppose every residue of \(bf'/f\) is coprime to \(b\).
For \(1,f,\ldots,f^{b-1}\), take \(R=K=b\), \(n_*=n\).
The residues of \(f^i\) are \(i\) times those of \(f\), so every distinct pair differs at every site modulo \(b\).
The series are integral with constant one, and each occupies its own support.
Formula (3) and the Vandermonde inequality in [C858 v5, (2)](Yin_C_G0858_v5.md#scalar) give
\[
 \limsup_N\frac{\log G_N}{(bN)^2}
 \le \frac{b^2-1}{6}
      \left(\frac{2\log D}{n^2}+\frac b n\right)
 \ll \frac{b^2}{n}\big(\log(2n)+m(S)+b\big).
 \tag{8}
\]
The full rectangular Taylor map has \(bN+\binom b2(n-1)\) rows.

For the [dyadic constructions](Yin_C_G0858_v4.md#construction), \(P\) has degree \(d\), unit endpoints, positive measure \(\mu\), and all powers preserve degree.
Write \(U_t=\prod_\alpha(1-\alpha^{2^t}x)\), \(b=2^j\) with \(j\ge1\), \(J=t_1\ge j\), \(t_1<\cdots<t_b\), and \(T>J\).
For \(f=(\prod_i U_{t_i})^{1/b}\) or this series divided by \(U_J\), take \(S=\prod_i U_{t_i}\), so \(n=bd\), \(m(S)=\mu\sum_i2^{t_i}\).
The residues are one except that division changes those on the first level to \(1-b\).
For \(f=(U_T/U_J)^{1/b}\) take \(S=U_TU_J\), so \(n=2d\), \(m(S)=(2^T+2^J)\mu\), with residues \(+1,-1\).
Multiplication of this last germ by \(U_J\) changes the latter residue to \(b-1\).
All satisfy the coprimality condition on residues.
The distinct full levels supply squarefreeness, and the congruence modulo \(2b\) supplies integrality at every prime as in C858 v4.
The arithmetic parameter in (8) uses the measure of the whole branch polynomial \(S\) even for a signed quotient.

<a id="orbits"></a>
## The orbit sums in S9

Use the unnormalized radicals of [L445](../ledger/Yin_L_G0445_v1.md#rotated-radicals) and [L455, (B1)–(B4)](../ledger/Yin_L_G0455_v1.md#joint-evaluation-test).
Let \(P\) be an irreducible monic reciprocal noncyclotomic polynomial of degree \(d\) with constant term one and all powers preserving degree.
For an odd prime \(q\) and a primitive \(q\)-th root \(\zeta\), put
\[
 F_j(x)=\sqrt{U_1(\zeta^j x)U_2(\zeta^j x)},\qquad
 g_I=\prod_{j\in I}F_j,\qquad
 S(x)=\prod_{j\in\mathbb F_q}U_1(\zeta^j x)U_2(\zeta^j x).
\]
Here \(I\) runs through all subsets of \(\mathbb F_q\), including the empty set, and every root has constant coefficient one.
The normalization before rotation is the case \(b=2\) of [C858 v4](Yin_C_G0858_v4.md#construction), hence the rotated Taylor coefficients are algebraic integers in \(\mathbb Q(\zeta)\).
Galois sends \(I\) to \(aI\), where \(a\in\mathbb F_q^\times\) acts by multiplication.
Choose a finite Galois splitting field also containing \(\zeta\).
Its action on the series factors through this permutation action.
For each orbit \(\mathcal O\) take the **sum over distinct subsets** in \(\mathcal O\), with coefficient one, and no division by a stabilizer or orbit order.
This gives disjoint supports with a unit in every position and a rational integer Taylor expansion.

All \(2dq\) branch points are distinct.
Within a level a collision gives a root-of-unity quotient of original conjugates, which would collapse some positive power unless the conjugates were identical.
The latter case forces identical rotations.
Across levels one can raise a collision to the \(q\)-th power and compare the disjoint full orbits with exponents \(2q\) and \(4q\), whose measures differ.
The polynomial \(S\) is integral by Galois invariance with constant term one, and its leading coefficient is one since the rotation factors multiply to \(\zeta^{2d\sum_j j}=1\).
It has \(n=2dq\), \(m(S)=6q\mu\).
For \(b=2\) the residues of \(2g_I'/g_I\) are the indicators of membership of the associated rotation in \(I\).
A differing rotation supplies \(2d\) differing sites.
Thus \(K=2^q\), \(n_*=2d\), and \(R\) is the number of orbits, with \(R\ge2^q/(q-1)\).
Distinct masks genuinely give distinct germs by these residues.

For \(q=3\) the six sums in the order of L455 are
\[
 1,\quad F_0,\quad F_1+F_2,\quad F_1F_2,\quad
 F_0(F_1+F_2),\quad F_0F_1F_2 .
\]
They have \(K=8,\ R=6,\ n=6d,\ n_*=2d\).
In particular, for \(6N\) columns and exactly \(8N+28(6d-1)\) rows,
\[
 \limsup_N\frac{\log G_N}{(6N)^2}
 \le 14\left(\frac{\log D}{2d^2}+\frac1d\right)
 \ll \frac{\log(2d)+\mu}{d}.
 \tag{9}
\]
Here \(\log D\le6d\log(6d)+2(6d-1)18\mu\).
This concerns the original unweighted sums, without adjoining polynomial multiples from a different module.
It gives no comparable bound for the gcd after deleting the last \(2N+28(6d-1)\) rows.
The normalized radicals \(\sqrt{U_2/U_1}\) and their rotations also meet the hypotheses separately, with residues \(-1,+1\) on their two levels.
Their orbit sums form a different evaluation map.

<a id="contour"></a>
## Complex estimates for the same minors

Assume \(2\le R\le K\), \(f_1=1\), and let \(\mathcal K\) be a compact set of positive logarithmic capacity such that every \(f_u(1/z)\) extends as a single-valued holomorphic function throughout the unbounded component of \(\mathbb C\setminus\mathcal K\).
Use the branch at infinity specified by the Taylor series.
Use capacity equal to transfinite diameter, as in [Dim19, arXiv:1912.12545v1, §3, pp. 12–13](../literature/pdf/Dim19.pdf#page=12) and the [C855 v2 capacity interface](Yin_C_G0855_v2.md#sources-and-proof-interfaces).
The normalization was checked in the local original.
For \(M_{\mathcal K}=\max(1,\max_{z\in\mathcal K}|z|)\) one has
\[
 \begin{split}
 \limsup_N\frac{\log G_N}{(RN)^2}
 &\le \limsup_N\frac{\log\max_{\mathcal I}
                   |\det (T_N)_{\mathcal I}|}{(RN)^2}\\
 &\le\frac{R-1}{2R}\log\operatorname{cap}\mathcal K
    +\frac{2(K-R)(K-1)}{R^2}\log(2(1+M_{\mathcal K})).
 \end{split}                                                       \tag{10}
\]
The maximum is over all sets \(\mathcal I\) of \(RN\) rows of (2).
The last summand is an explicit upper estimate for the row displacement, with no assertion of sharpness.
For \(K=R\) it vanishes.
The first inequality uses the full column rank and divisibility of these very minors.

### Row selection and integration

Every nonzero minor must contain rows \(0,\ldots,N-1\), since the columns for \(f_1\) are the corresponding coordinate vectors.
Expand along those columns and reverse the \(N\) columns within each remaining group.
With \(m=(R-1)N\), the remaining entries are
\[
 [x^{e_i+j+1}] f_u,\qquad
 0\le e_1<\cdots<e_m<L_N-N,\quad 0\le j<N,\quad 2\le u\le R .
\]
Here a retained original row is \(N+e_i\).
This accounts for the shift by one in the Hankel convention.

Use a finite oriented polygonal boundary \(\Gamma\) enclosing the filled compact set, contained in the continuation domain and with winding one on the filled set.
One may use the boundary of a finite union of small closed grid squares meeting the filled set, with internal edges canceled, as justified below.
Cauchy's formula gives each entry as \((2\pi i)^{-1}\int_\Gamma z^{e_i+j}f_u(1/z)\,dz\).
By column multilinearity the determinant is the integral with a variable \(z_l\) for each column, with factor \(\det(z_l^{e_i})_{i,l=1}^m\) and the \(R-1\) groups of monomial factors \(z_l^j f_u(1/z_l)\).
Within each group permute its integration variables and average.
The first determinant picks up the permutation sign, so the group monomials become its Vandermonde divided by \(N!\).
Explicitly let \(J_u\) be the consecutive block of \(N\) column indices for \(u\) after reversal, and put \(V_J(z)=\prod_{l<k,\ l,k\in J}(z_k-z_l)\).
With the sign from expansion and reversal the formula is
\[
 \det (T_N)_{\mathcal I}
 =\frac{\pm1}{(2\pi i)^m(N!)^{R-1}}
   \int_{\Gamma^m}\det(z_l^{e_i})_{i,l=1}^m
       \prod_{u=2}^R\left(V_{J_u}(z)\prod_{l\in J_u}f_u(1/z_l)\right)
       \prod_{l=1}^m dz_l .
\]

Let \(M=\max(1,\sup_\Gamma |z|)\), \(H=L_N-N\) and \(E_N=L_N-RN=H-m\).
To bound the first determinant replace each monomial \(X^{e_i}\) by its remainder modulo \(V(X)=\prod_l(X-z_l)\).
The determinant factors as the ordinary size-\(m\) Vandermonde times the determinant of the remainder coefficients in degrees below \(m\).
Every row with \(e_i<m\) is a coordinate row, leaving at most \(E_N\) other rows.
For \(m\le e<H\) the quotient in the division is
\[
 \sum_{j=0}^{e-m} h_j X^{e-m-j},\qquad
 \prod_l(1-z_l t)^{-1}=\sum_{j\ge0} h_j t^j .
\]
This follows by expansion at infinity.
The coefficient length of \(V\) is at most \((1+M)^m\), and \(|h_j|\le\binom{m+j-1}{j}M^j\).
Consequently every remainder has coefficient length at most
\(1+H(1+M)^m 2^H M^{H-m}\le(1+H)[2(1+M)]^{2H}\).
Hadamard bounds the extra determinant factor by the \(E_N\)-th power of that last expression.

Let \(\delta_l(\Gamma)\) be the maximum size-\(l\) absolute Vandermonde raised to \(2/(l(l-1))\), with the size-one factor interpreted as one.
The remaining Vandermonde bounds are
\[
 \delta_m(\Gamma)^{m(m-1)/2}
 \ \delta_N(\Gamma)^{(R-1)N(N-1)/2}.
\]
Length, the factor \(1/(2\pi)\), and suprema of the finitely many functions on \(\Gamma\) cost at most an exponential in \(m\) for this fixed contour.
The factorial divisors may be discarded.
Taking logarithms, dividing by \((RN)^2\) and letting \(N\to\infty\) gives the coefficients in (10), since
\[
 \frac{(R-1)^2+(R-1)}{2R^2}=\frac{R-1}{2R},
 \qquad
 \frac{E_N H}{(RN)^2}\longrightarrow\frac{(K-R)(K-1)}{R^2}.
\]
The bound holds uniformly over the row choices at each \(N\).

### Passing to a compact cut

Let \(H_0\) be the complement of the unbounded component of \(\mathbb C\setminus\mathcal K\).
It has the same capacity and maximum modulus as \(\mathcal K\).
For capacity, maximize the Vandermonde one coordinate at a time, moving points of bounded complementary components to their boundaries by the maximum-modulus principle.
This gives the same finite transfinite diameters.
For maximum modulus use the polynomial \(z\).
The unions \(H_l\) of closed squares of mesh \(2^{-l}\) meeting \(H_0\) for \(l\ge1\) decrease to \(H_0\) as \(l\) increases.
Every point of \(H_0\) is interior to each union, including grid vertices.
Cancel common edges in the positively oriented boundaries of the squares to get \(\Gamma_l\subset H_l\setminus H_0\).
The remaining chains have winding one in the interior and zero outside the union, with the interior value extending across canceled edges.
They give the Cauchy formula above by deformation from a large circle in the region outside the union.
A vertex where boundary arcs meet does not affect the integral, since the finite edge chain decomposes into closed polygonal walks.
For a fixed number of points, compactness of maximizing tuples gives convergence of the finite transfinite diameters of \(H_l\) to those of \(H_0\).
Taking the infimum over that number and using monotonicity gives \(\operatorname{cap}H_l\downarrow\operatorname{cap}H_0\), as in [C855 v6, (AC3)–(AC4)](Yin_C_G0855_v6.md#argument).
Also \(\max_{H_l}|z|\to\max_{H_0}|z|\).
Use the estimate on each fixed contour with \(\operatorname{cap}\Gamma_l\le\operatorname{cap}H_l\), then let \(l\to\infty\).
This proves (10).

For just \(1,f\), the columns after expansion above give exactly \(H_{N+n-1,N}(f)\) on its selected rows when \(K=R=2\).
Every one of its maximal minors occurs this way by adjoining the first \(N\) rows.
Thus the scalar normalization by \(N^2\) in [C858 v5](Yin_C_G0858_v5.md#scalar) gives coefficient one on \(\log\operatorname{cap}\mathcal K\), since (10) divides instead by \(4N^2\).
For the six orbit sums in (9) the coefficients in (10) are \(5/12\) and \(7/9\), respectively.
A choice restricted to the first \(6N\) rows would remove this displacement estimate but would also change the arithmetic question.

<a id="salem"></a>
## Capacity on shrinking Salem inputs

Suppose \(P\) is the degree-\(d\) minimum of a Salem number \(\lambda=e^\mu\), so its conjugates consist of \(\lambda,\lambda^{-1}\) and \(d-2\) points of modulus one.
Every power preserves degree.
Indeed a collision of powered conjugates can be transported by a field automorphism of the splitting field so that one is the power of \(\lambda\).
The other conjugate would also have modulus greater than one.
The positive powers of \(\lambda\) also have different expanding roots at distinct levels.
This verifies the input used in both applications.

For a single germ from the dyadic application let \(l\) denote the number of distinct levels, \(l=b\) for the product and \(l=2\) for the ratio.
Let \(t_{\max}\) be the largest level, \(u=2^{t_{\max}}\mu\), and assume the sum of the measures of the distinct levels is at most one.
Write \(\mathcal K\) for any compact set allowing the stated single-valued holomorphic continuation of this germ at infinity.
Along any such inputs with \(\mu\to0^+\),
\[
 \log\operatorname{cap}\mathcal K
                 \gg \frac{u^2}{1+\log(1/u)} .                     \tag{11}
\]
The bound is eventual and uniform in the chosen levels and cuts, including the polynomial and rational normalizations specified above.
A common cut for all powers includes the germ itself.
For the six unnormalized sums at \(q=3\) the same lower bound applies with \(u=4\mu\) once \(6\mu\le1\), because \(F_0\) is one of those six functions.
This last application uses the two **unrotated** levels only for the geometric lower bound.
The arithmetic estimate (9) still uses all six rotated levels counted with their distinct rotation labels.

### Branch points and paths

The exterior branch points are the \(n_0=ld\) bases \(\alpha^{2^t}\) at the specified levels, the zeros of the monic reversal of the branch polynomial.
They are distinct and constitute the complete zero set of an integer polynomial of total measure at most one.
Each has order prime to \(b\) in the rational \(b\)-th power of the exterior germ.
The additional order at zero, if present, is a multiple of \(b\), since the net degrees are \(bd\) or zero for the product and its normalization, and zero or \(bd\) for the ratio and its multiple by \(U_J\).
Every branch point lies in the filled set \(H_0\), since a single-valued holomorphic function has integral orders.

Denote the square unions from the contour argument by \(H_v\), using \(v\) for the mesh index to distinguish it from the level count.
No component of \(H_v\) can contain just one branch point.
In fact these finitely many compact components have positive pairwise distances.
Surround one component by the boundary chain of a sufficiently fine union of smaller closed squares meeting that component, disjoint from the other components.
The chain misses \(H_0\) and has winding number one about the selected component and zero about the others.
Choose its boundary away from zero as well, by a small shift of this auxiliary grid if needed.
On this chain the change of argument of the rational \(b\)-th power is a multiple of \(2\pi b\) because the germ is single valued there and does not vanish there.
The argument principle would instead give a nonzero order modulo \(b\) if there were exactly one branch point inside.
This proves the assertion even for a cut with holes or isolated points.
Each component of a finite union of closed squares is path connected, by chains of intersecting squares.
We can therefore use paths within \(H_v\) from each branch point to a different one.
The estimates below are independent of \(v\).

### The neutral points

For a probability measure \(\sigma\) use energy \(I(\sigma)=\iint\log(1/|z-w|)\,d\sigma(z)d\sigma(w)\) and write \(I(\sigma,\tau)\) for mutual energy.
For a finite-energy probability measure on \(H_v\), \(\log\operatorname{cap}H_v\ge-I(\sigma)\), by taking the expected logarithm of the Vandermonde of independent samples and passing to transfinite diameter.
We use the trial-measure construction of [C855 v4, (DC5)–(DC14)](Yin_C_G0855_v4.md#disconnected-cut-capacity), with the following checks for a varying number of levels.

Let \(z_i\) run over the \(n_0\) points and \(\epsilon_i\) be the distance to the nearest other one.
The separation estimate is
\[
 \sum_i\log^+(1/\epsilon_i)\le26n_0\log n_0+52n_0 m(S_0),
 \tag{12}
\]
where \(S_0\) is their monic polynomial.
Indeed assign to each point one nearest neighbor.
At most six points can choose the same neighbor, since two incoming segments make angle at least \(\pi/3\) by the distance condition at the farther endpoint.
The underlying graph has degree at most seven and its edges of length less than one can be greedily partitioned into at most thirteen matchings.
An edge occurs at most twice in the directed count.
For a matching divide each matched Vandermonde row difference by the corresponding root difference, leaving the other row unchanged.
The divided row for \(z_i,z_j\) has norm at most \(n_0^{3/2}\max(1,|z_i|,|z_j|)^{n_0-1}\), by the geometric sum for each divided monomial.
The remaining rows have the usual bound \(\sqrt{n_0}\max(1,|z_i|)^{n_0-1}\).
Hadamard and the original nonzero integer discriminant bound the sum of inverse-distance logarithms in a matching by \(n_0\log n_0+2n_0 m(S_0)\), proving (12).

Stop a path from \(z_i\) at its first distance \(r_i=\min(u,\epsilon_i)/(8n_0)\) from \(z_i\).
Projection onto the line joining the endpoints covers an interval of length \(r_i\).
Lift its arcsine probability by the first time each projected value is reached, a Borel choice since the values reached up to each time form a compact interval.
Projection is distance decreasing, so the lifted probability \(\sigma_i\) has energy at most \(\log(4/r_i)\).
The interval energy follows by parametrizing by \(r_i(1+\cos\theta)/2\) and integrating the logarithm of the cosine difference, as in [C855 v4, capacity and arithmetic interfaces](Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces).
For \(i\ne j\) the sum of the displacements is at most \(|z_i-z_j|/(4n_0)\), so
\[
 I(\sigma_i,\sigma_j)\le\log(1/|z_i-z_j|)+1/(2n_0).
\]

There are \(m_0=l(d-2)\) neutral points and \(2l\) off the circle.
Let \(\nu_0\) be the average of the \(\sigma_i\) over neutral points.
The ordered sum over distinct points of \(\log(1/|z_i-z_j|)\) is \(-\log|\operatorname{disc}S_0|\le0\).
Removing all pairs involving an off-circle point raises the upper bound by at most \(4ln_0\log(2e)\), since \(u\le1\).
The local self-energies sum to at most
\(m_0\log(32n_0/u)+\sum_i\log^+(1/\epsilon_i)\).
Divide by \(m_0^2\), use (12), \(m_0\ge n_0/2\), and the decrease of \((\log x)/x\) for \(x\ge4\).
This gives an absolute constant \(C_1\) such that
\[
 I(\nu_0)\le \varepsilon=C_1\frac{\log d+\log(1/u)+1}{d}.
 \tag{13}
\]

### The expanding point and uniformity

The largest point is \(e^u\) and all other moduli are at most \(e^{u/2}\), since distinct levels differ by at least a factor two in their exponents.
The gap is at least \(u/2\).
A path stopped at radius \(u/8\) about \(e^u\) supplies a probability \(\nu_1\) with
\[
 I(\nu_1)\le L=\log(32/u),\qquad
       e^{3u/4}\le |z|\le e+1\quad(z\in\operatorname{supp}\nu_1).
\]
Here \(e^u-e^{3u/4}\ge u/4\).

For each such \(z\) test the empirical measure of the \(n_0\) points against
\[
 \phi_z(w)=\min(1,\max(0,e+1-|w|))\log\max(u/4,|z-w|).
\]
The test is supported in the disk of radius \(e+1\), is bounded by \(O(1+\log(1/u))\), and has Lipschitz constant \(O(1/u)\).
For the Lipschitz bound one can compare inside the support using the truncated logarithm and then use the vanishing at its boundary.
On the unit circle the cutoff is one and no truncation occurs.
The circle mean is \(\log |z|\) by the logarithmic series.

Use [Pri11, arXiv:1307.5734v1, Theorem 3.1, (3.2), p. 7](../literature/pdf/Pri11.pdf#page=7), checked in the local original and [Pri11-U001](../audits/literature/Pri11/Yin_U001.md#pri11-u001).
For a simple-root integer polynomial of degree \(n_0\ge55\), a real test of Lipschitz constant \(A\) supported in radius \(R_0\) has empirical error at most \(A(2R_0+1)\sqrt{\max(\log n_0,m(S_0))/n_0}\) from normalized arclength.
Here \(m(S_0)\le1\).
Removing the off-circle fraction \(2/d\) and renormalizing costs \(O((1+\log(1/u))/d)\).
At a neutral point the actual logarithm equals the test there, and moving to the local path changes it by \(O(1/n_0)\) since \(|z|-1\ge3u/4\).
Averaging over \(\nu_1\) gives
\[
 I(\nu_0,\nu_1)
 \le -3u/4+O\left(\frac1u\sqrt{\frac{\log d}{d}}
                     +\frac{1+\log(1/u)}d\right).
 \tag{14}
\]

A shrinking Salem sequence has \(d\to\infty\), since bounded degree and bounded roots allow only finitely many integer coefficient lists.
For \(d\ge55\) the numerical Dobrowolski consequence used in [C147 v5](Yin_C_G0147_v5.md#reuse-and-source-scope) gives
\[
 \mu\ge \frac1{2400}\left(\frac{\log\log d}{\log d}\right)^3 .
\]
This follows by taking logarithms in [Smy08, arXiv:math/0701397v2, §4.2, (11), printed p. 326, PDF p. 5](../literature/pdf/Smy08.pdf#page=5) for the original nontorsion algebraic integer.
Only the numerical statement in the survey was used, without its accompanying resultant explanation.
The Pri11 and Smy08 statements were checked locally at the preceding scopes, without independent audits of their source proofs.

Since \(u\ge\mu\), the error in (14) is \(o(u)\) and \(\varepsilon(L+3)=o(u^2)\), uniformly over all permitted levels.
Eventually \(I(\nu_0,\nu_1)\le-u/2\).
Use \(\nu=(1-t)\nu_0+t\nu_1\) with \(t=u/(2(L+u))\).
Then
\[
 I(\nu)\le\varepsilon-u t+(L+u)t^2
          =\varepsilon-\frac{u^2}{4(L+u)} .
\]
It follows that \(\log\operatorname{cap}H_v\ge u^2/(8(L+u))\) eventually, independently of \(v\).
Pass to \(\mathcal K\) by the decreasing-square argument above.
This proves (11), including positivity of the capacity used in (10).

<a id="comparison"></a>
## What the comparison excludes

For the dyadic constructions with \(m(S)\le1\), one has \(b\mu\le1\), \(n\ge2d\) and \(b\ll(\log d)^3\) eventually.
Also \(n\le bd\).
Therefore the right side of (8) is \(O((\log d)^9/d)\), uniformly over the choices after the fixed-input Taylor limit.
It is \(o(u^2/(1+\log(1/u)))\) on the hypothetical sequence by the same numerical lower bound.
For the six sums the arithmetic coefficient in (9) is \(O(\log(2d)/d)\), again of smaller order than the lower bound (11) for their common cut.
In both cases \((R-1)/(2R)\ge1/4\) and the displacement term in (10) is nonnegative.

Thus the entire common logarithmic divisibility, divided by the squared column count, is too small to contradict the ordinary absolute Vandermonde capacity envelope (10) on these shrinking Salem inputs.
For the scalar Hankel matrix use the matching row identification following (10).
The lower bound (11) is a lower bound for the capacity occurring in that envelope.
It supplies no lower bound for the absolute values of the minors.
The gcd controls the arithmetic common to all row choices, and a selected square minor can have additional divisibility as described in [C858 v5, (7)](Yin_C_G0858_v5.md#residual).
Any use of such an additional factor requires a nonzero determinant and an analytic estimate on exactly its rows with the same normalization.
The proof leaves open those selected factors, smaller analytic bounds using cancellation, other evaluation maps and the unrestricted gap.
It constructs no shrinking Salem sequence.

## Assessment history

### Decision joint-taylor-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:10 |
| status | proved |
| reason | Differentiating a simultaneous relation bounds every required elementary divisor on the specified row set. On the shrinking Salem test the common divisibility does not cover the capacity estimate for the same evaluation map. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint map](#joint) | Branch separation, distinct support, actual row count and common divisibility. Joint powers of one radical. Six series and the exact rank and window used in the comparison. Arithmetic and analytic costs, with the separate selected-minor question left open. |
| argument | [Elimination](#wronskian) | Primitive columns, product identity, nonzero residues and all degree costs. |
| argument | [Summation](#sum) | Smith directions and simultaneous prime weights. |
| argument | [Powers](#powers) | Verification of the power specialization. |
| argument | [Orbit sums](#orbits) | Verification on the six specified series. |
| argument | [Contour](#contour) | The same minors, row selection and compact cuts. |
| argument | [Salem inputs](#salem) | Trial measures, discrepancy and growth uniformity. |
| argument | [Comparison](#comparison) | Comparison of costs at the same row count. |
| dependency | [Integral levels](Yin_C_G0858_v4.md#construction) | Roots, disjoint orbits and full measure. |
| dependency | [Local bound](Yin_C_G0858_v5.md#local) | Arbitrary local polynomials on the differing sites, including bad reduction. |
| dependency | [Rotations](../ledger/Yin_L_G0445_v1.md#rotated-radicals) | Germ conventions. |
| dependency | [Joint evaluation](../ledger/Yin_L_G0455_v1.md#joint-evaluation-test) | The original six orbit sums. |
| dependency | [Capacity](Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter convention. |
| dependency | [Trial measures](Yin_C_G0855_v4.md#disconnected-cut-capacity) | The construction at the neutral and expanding branches. |
| dependency | [Compact cuts](Yin_C_G0855_v6.md#argument) | Approximation by nested finite unions. |
| dependency | [Discrepancy](../audits/literature/Pri11/Yin_U001.md#pri11-u001) | The actual polynomial and real Lipschitz tests. |
| dependency | [Numerical lower bound](Yin_C_G0147_v5.md#reuse-and-source-scope) | Degree-dependent measure bound only. |
| review | [Independent review](../audits/reviews/Yin_R_G1499_v1.md#finding) | Whole proof. The source-order qualification and Odake attribution were added. The direct calculation fixes the sign independently of the unverified order in the 1994 scan. |

## Current assessment

[Selected decision](#decision-joint-taylor-obstruction)
