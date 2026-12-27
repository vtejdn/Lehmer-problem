---
author: Yin
---

# Discriminants on cyclic covers over varying number fields

<a id="origin"></a>
## Source and purpose

On 2026-12-27 UTC I developed this argument for Sheng Yin as a delegated proof developer for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [joint G0002](../tasks/Yin_T_G0002_v1.md#contract) in [S19](../strategies/Yin_S_G0019.md#route) and [S1](../strategies/Yin_S_G0001.md#entropy-gap-route).
The two suggestions from the parallel strategy work were to average the determinant losses on two ranges of covers at one infinite place and to retain the height of the ambient polynomial in the losses.
Together they allow the field to vary without a degree bound and the logarithmic height to grow sublinearly in the logarithm of the size.

The argument adapts Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, ND26, [Hexagon 2612.05226v1](../audits/literature/ND26/readme.md#edition), [§4, printed and PDF pp. 20–31](../literature/pdf/ND26--hexagon-v1.pdf#page=20).
[Theorem 4.1 on p. 21](../audits/literature/ND26/Yin_U003.md#nd26-u003-statement) fixes the field and assumes bounded height.
We derive replacements for (4.9), (4.11) and (4.13) and track their use through (4.24) and the final sum over covers.

<a id="statement"></a>
## Degree of a squarefree divisor

Use natural logarithms and the [absolute values of ND26, pp. 5 and 21](../audits/literature/ND26/Yin_U003.md#nd26-u003-statement).
For a place \(v\) of a number field \(K\) above the rational place \(p\), take the extension of the usual absolute value, with \(|p|_v=p^{-1}\) for finite \(p\) and ordinary modulus at infinity.
Put \(n_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]\), taking \(\mathbb Q_\infty=\mathbb R\).
Write \(\|P\|_v\) for the maximum coefficient modulus and \(A_v(P)\) for that maximum at finite places and the sum of coefficient moduli at infinity.
For nonzero \(G\) and squarefree \(H\in K[T]\) of degree \(d\ge1\) set
\[
 h_1(G)=\sum_v n_v\log A_v(G),\qquad
 D_K(H)=\sum_{v\nmid\infty} n_v
     \log\frac{\|H\|_v^{2d-2}}{|\operatorname{disc} H|_v}.
\]
Both quantities are invariant under nonzero scalar multiplication by the product formula and discriminant homogeneity, respectively.
The weights over each place sum to the original weight in any finite extension.
In particular \(\sum_{v\mid\infty}n_v=1\).
We use \(h(\alpha)=\sum_v n_v\log\max(1,|\alpha|_v)\) in any field containing \(\alpha\), with that field's weights.

Fix \(0<\sigma<1\).
In each member of a sequence choose a number field \(K\), positive integers \(B,L\) and nonzero polynomials
\[
 G_0\mid G=\sum_j c_j x^{r_j}y^{s_j}\quad\text{in }K[x,y],
 \qquad \deg_x G\le L,\qquad 1\le n=\deg_yG_0\le m=\deg_yG .
\]
Use distinct exponent pairs with \(c_j\ne0\) and require that neither \(x\) nor \(y\) divide \(G_0\).
Put
\[
 N=nB,\qquad \delta=\sigma/1000,\qquad Q=\lfloor N^\delta\rfloor,
 \qquad B=qB_q+a_q,\quad 0\le a_q<q\quad(1\le q\le Q).
\]
Assume \(N\to\infty\), \(1\le L\le BN^{-\sigma}\) and, for every integer \(1\le q\le Q\),
\[
 G_0(x,x^{a_q}z^q)\ \text{is irreducible in } K[x^{\pm1},z^{\pm1}].
\]
Let \(H\mid G_0(T,T^B)\) in \(K[T]\) be any squarefree divisor of degree \(d\ge1\) with \(H(0)\ne0\).
Then
\[
 h_1(G)=o(\log N),\qquad D_K(H)\ge (1-o(1))d\log N
 \quad\Longrightarrow\quad d/N\longrightarrow 1 .
\]
This includes \(n=1\), reducible \(H\) and unbounded \(m\), with no separate height bound on \(G_0\).

More precisely, write \(R=1+h_1(G)\) and \(\Delta=dR+(d\log N-D_K(H))_+\), where \(t_+=\max(t,0)\).
For all sufficiently large \(N\) depending only on \(\sigma\), the algebraic, cover and size hypotheses give
\[
  1-\frac{10^{12}\Delta}{d\log Q}\ \le\ \frac dN\ \le\ 1+\frac LN .
  \tag{1}
\]
The two asymptotic height and discriminant assumptions enter the conclusion through \(\Delta=o(d\log N)\).
All estimates below are uniform in the field, its places, the polynomials and the cover index within the stated ranges.

<a id="local"></a>
## Evaluation determinants and field normalization

We use the [truncations of §4.1, p. 22](../audits/literature/ND26/Yin_U003.md#nd26-u003-local).
Since \(\deg_x G_0\le L<B\), the exponents \(r+Bs\) separate the terms of each polynomial, so both specializations are nonzero and \(d\le N+L\).
For a degree \(D\) polynomial \(P\) put
\[
 R_l(P,T)=\sum_{j\ge D-l}([T^j]P)T^{j-D+l},\qquad 0\le l<D .
\]
At a nonzero root of \(P\) this equals the negative of the complementary sum with strictly negative exponents.

For clarity, when \(H\) is irreducible with root \(\alpha\) and \(F=K(\alpha)\), the comparison (4.4) reads
\[
 D_K(H)\ \ge\ \frac{\log\mathrm N_{K/\mathbb Q}\mathfrak d_{F/K}}{[K:\mathbb Q]}
 =d\big(\log\operatorname{rd}(F)-\log\operatorname{rd}(K)\big),
 \qquad \operatorname{rd}(F)=|\operatorname{Disc} F|^{1/[F:\mathbb Q]} .
 \tag{2}
\]
Indeed at a finite \(v\) scale \(H\) to \(H_v\) of Gauss norm one.
The elements \(1,R_1(H_v,\alpha),\ldots,R_{d-1}(H_v,\alpha)\) are integral in every component of \(F\otimes_K K_v\) by using the polynomial expression on the closed unit disc and the inverse expression outside it.
Their change of basis determinant from the powers of \(\alpha\) is the leading coefficient of \(H_v\) to the power \(d-1\).
Their trace discriminant is therefore \(\operatorname{disc}H_v\) by the Vandermonde formula, including the empty product for \(d=1\).
Containment in the maximal order makes this a multiple of its discriminant by an integral square.
Now \(|\operatorname{disc}H_v|_v=|\operatorname{disc}H|_v/\|H\|_v^{2d-2}\), and the weighted negative logarithm of a uniformizer equals \(\log\#k_v/[K:\mathbb Q]\) for residue field \(k_v\).
Summation gives the inequality and the field discriminant tower formula gives the equality.
We use the polynomial discriminant directly for general \(H\).

Let \(V\) be a nonsingular \(d\)-row evaluation matrix on all \(d\) distinct roots \(\alpha_i\) of \(H\), with one column per root.
Suppose each row admits expressions in \(K[T]\) and \(K[T^{-1}]\) on these roots, both with coefficient bounds \(A_v=A_v(G)\) in the corresponding local norms \(A_v(\cdot)\).
Then its entries at infinity have modulus at most \(A_v\) by choosing the expression according to the root modulus.
The square of its determinant belongs to \(K\) since Galois acts by permuting columns.
At a finite place extend the absolute value to a splitting field and divide each row by a coefficient of \(G\) of maximal modulus.
Expand along the columns with \(|\alpha_i|_v\le1\), using the polynomial expression on these and the inverse expression on the others.
In each group the minors are integral polynomial multiples of the Vandermonde in the corresponding arguments by alternation.
Inversion divides the difference modulus by the two root moduli and each normalized cross difference equals one.
The ultrametric inequality and multiplicativity of the Gauss norm give
\[
 \frac{|\det V|_v}{A_v^d}
 \le\prod_{i<j}\frac{|\alpha_i-\alpha_j|_v}
      {\max(1,|\alpha_i|_v)\max(1,|\alpha_j|_v)}
 =\frac{|\operatorname{disc} H|_v^{1/2}}{\|H\|_v^{d-1}} .
\]
Here multiplicativity follows by reducing primitive factors modulo the maximal ideal.
The product formula for \((\det V)^2\) now gives
\[
 2\sum_{v\mid\infty}n_v\log\frac{|\det V|_v}{A_v^d}
 \ge D_K(H)-2dh_1(G).
 \tag{3}
\]

Take \(P=G(T,T^B)\).
The rows \(R_l(P,T)\) for \(0\le l<d\) satisfy these bounds and are independent by their successive degrees on \(d\) distinct roots.
Hadamard's inequality in (3) gives \(D_K(H)\le d\log d+2dh_1(G)\).
The height \(h_1(G)\) is nonnegative by comparison with any one coefficient and the product formula.
If \(d>N\) or \(\Delta\ge d\log N\), the lower bound in (1) is immediate.
If \(d<N^{1-\delta}\), we have \(2\Delta\ge d\log(N/d)\ge d\log Q\), which also suffices.
Henceforth
\[
 N^{1-\delta}\le d\le N,\qquad 1\le R\le\Delta/d\le\log N,
 \qquad E=N^{1-30\delta},\qquad E\log N=o(d).
 \tag{4}
\]

<a id="rows"></a>
## Independent rows over the ground field

For \(1\le q\le Q\) take \(a=a_q\) and use the [rows of §4.2, p. 23](../audits/literature/ND26/Yin_U003.md#nd26-u003-rows).
Set
\[
 F_\lambda(x,y)=\sum_{s_j\ge m-\lambda}c_jx^{r_j}y^{s_j-m+\lambda},
 \qquad h_q=\left\lfloor\frac d{nq}\right\rfloor-4(L+q+1).
\]
Use \(x^l z^b F_\lambda\) for \(0\le l<h_q\), \(0\le b<q\), \(0\le\lambda<n\) at \((x,y,z)=(\alpha_i,\alpha_i^B,\alpha_i^{B_q})\).
Since \(B\ge N^{1000\delta}\), \(L/B\le N^{-1000\delta}\) and \(d/(nq)\ge BN^{-2\delta}\), we have \(h_q\sim d/(nq)>0\).
The complementary expression for \(F_\lambda\) is the negative sum over \(s_j<m-\lambda\) because \(y^{\lambda-m}G=0\) there.
In the first expression the powers of \(\alpha_i\) are nonnegative and in the second they are at most
\[
  l+bB_q+L-B\le h_q-1+L-B_q-a<0
\]
since \(\lfloor d/(nq)\rfloor\le B_q\).
Both expressions meet the bounds for (3).

Dependence can be tested over \(K\) by taking remainders modulo \(H\), since evaluation after extending scalars to a splitting field identifies the quotient with a product of \(d\) copies of that field.
Suppose a nontrivial \(K\)-linear combination \(J(x,y,z)\) vanishes in all columns.
After \(y=x^az^q\) its largest participating degree \(q\lambda+b\) in \(z\) comes from a unique pair.
Its coefficient is \(x^{a\lambda}\) times the leading \(y\)-coefficient of \(G\) times a nonzero combination of the \(x^l\).
Thus the substituted combination is nonzero of degree less than \(nq\).
The cover polynomial has degree \(nq\) and nonzero constant coefficient in \(z\), so Laurent irreducibility gives irreducibility over \(K(x)\) by localization.
In its function field \(J\) is nonzero and \(K(x,y)\) has degree \(n\) over \(K(x)\) by the cover of order one.
The relative extension adjoining \(z\) therefore has degree \(q\).

Take the product of \(J(x,y,z)\) over \(z^q=x^{-a}y\) and multiply by \(x^{a(q-1)}\).
Before substitution the product over the \(q\) rotations of \(z\) contains only powers \(z^{qj}\) with \(0\le j\le q-1\) by invariance and degree.
It has coefficients over \(K\) by symmetry.
This gives a polynomial \(J_0(x,y)\) representing a nonzero multiple of the relative norm with
\[
 \deg_x J_0\le q(h_q-1+L)+a(q-1),\qquad \deg_y J_0\le q(n-1)+q-1.
\]
Thus \(\operatorname{Res}_y(J_0,G_0)\ne0\) and its degree in \(x\) is at most
\[
 nq(h_q-1+2L)+na(q-1)-L
 \le d-nq(2L+4q+5)+na(q-1)-L<d .
\]
At every \(\alpha_i\) the product includes \(z=\alpha_i^{B_q}\), so both polynomials vanish at \(y=\alpha_i^B\) there.
This would give \(d\) distinct zeros of the resultant.
The contradiction proves independence.

Complete the rows over \(K\) with a subset of the truncation basis to get a nonsingular \(V_q\) for all embeddings at once.
The number of supplementary rows is
\[
 d-nqh_q\ll nq(L+q+1)\ll N^{1-998\delta}=o(E).
\]

<a id="place"></a>
## A common infinite place

For \(v\mid\infty\) define
\[
 D_{q,v}=d\log N-2\log\frac{|\det V_q|_v}{A_v^d}.
\]
Hadamard and \(d\le N\) give \(D_{q,v}\ge0\), and (3) gives
\[
 \sum_{v\mid\infty} n_v D_{q,v}
 \le d\log N-D_K(H)+2dh_1(G)\le 2\Delta .
 \tag{5}
\]
To replace the individual bound of [§4.3, p. 24](../literature/pdf/ND26--hexagon-v1.pdf#page=24), include two further kinds of quantities in the average.

Omit the roots \(\alpha\) of \(H\) with \(G(\alpha,Y)\equiv0\).
There are at most \(L\) of them since they are zeros of any one nonzero coefficient of \(G\) viewed as a polynomial in \(Y\) over \(K[x]\).
The others form whole \(K\)-orbits.
For each such root the projective height of the coefficient vector of \(G(\alpha,Y)\) is at most \(Lh(\alpha)+h_1(G)\) by local evaluation.
At a place of \(K(\alpha)\) write \(C\) for the maximum coefficient modulus and \(c\) for the actual leading coefficient after evaluation.
The polynomial has root \(\alpha^B\), so its degree is positive and the local root bound is \(C/|c|\) at finite places and \(1+C/|c|\) at infinity, by the ultrametric inequality and the geometric sum respectively.
Taking positive logarithms and using the product formula for \(c\) gives
\[
 (B-L)h(\alpha)\le h_1(G)+\log 2,\qquad h(\alpha)\le 2R/B
\]
for large \(N\), including degree drops.
For each infinite \(v\) take one embedding into \(\mathbb C\) representing \(v\), and write \(\sum_\alpha'\) for the sum on the remaining roots in this embedding.
For a \(K\)-orbit of size \(r\), the \(r\) extensions of the embedding to \(K(\alpha)\) count its conjugates once each.
For that orbit \(\mathcal O_v\) and the weights \(n_w\) of \(K(\alpha)\) we have
\[
 \frac{n_v}{r}\sum_{\beta\in\mathcal O_v}|\log|\beta||
 =\sum_{w\mid v}n_w|\log|\alpha|_w|.
\]
Indeed the local degree counts the extensions above a real embedding, and above a complex embedding each complex place gives one extension of the chosen embedding.
The sum over all places of \(K(\alpha)\) is \(2h(\alpha)\) by the product formula.
Consequently
\[
 \sum_{v\mid\infty} n_v \sum_\alpha' |\log|\alpha|_v|
 \le 4dR/B .
 \tag{6}
\]

Let \(C_+(x),C_-(x)\) be the highest and lowest nonzero coefficient polynomials of \(G\) in \(y\), and \(c_\pm\) their first nonzero coefficients in increasing powers of \(x\).
These choices are independent of the embedding.
Each \(\log(A_v/|c_\pm|_v)\) is nonnegative with weighted sum over all places equal to \(h_1(G)\).
Put \(Q_0=\lfloor Q^{1/4}\rfloor\).
By (5), (6) and the coefficient sums the weighted mean over infinite places of
\[
 \frac{\sum_{q\le Q}D_{q,v}}{Q\Delta}
 +\frac{\sum_{q\le Q_0}D_{q,v}}{Q_0\Delta}
 +\frac{B}{dR}\sum_\alpha'|\log|\alpha|_v|
 +\frac1R\sum_{\pm}\log\frac{A_v}{|c_\pm|_v}
\]
is at most \(2+2+4+2=10\).
Choose one place where this whole expression is at most ten and keep its embedding for every cover.
Write \(D_q=D_{q,v}\), \(\Delta_q=dR+D_q\).
Nonnegativity yields
\[
 \sum_{q\le U}\Delta_q\le 11U\Delta\quad(U=Q,Q_0),\qquad
 \max_{q\le Q}\Delta_q\le 11Q\Delta\le 11N^{1+\delta}\log N .
 \tag{7}
\]
For the complex estimates divide \(G\), its coefficients \(c_j\), \(C_\pm\), \(c_\pm\), the functions \(F_\lambda\) and all entries of every \(V_q\) by the original \(A_v\), retaining their symbols.
The coefficient sum of \(G\) is now one, the entries of \(V_q\) have modulus at most one, and
\[
 2\log|\det V_q|=d\log N-D_q,\qquad
 \sum_\alpha'|\log|\alpha||\le10dR/B,\qquad
 -\log|c_+|-\log|c_-|\le10R .
 \tag{8}
\]
Only \(c_+\) and \(c_-\) need lower bounds.
All algebraic choices preceding this complex normalization remain fixed.

<a id="grid"></a>
## Index sets independent of the covers

Follow [§4.4, pp. 24–26](../audits/literature/ND26/Yin_U003.md#nd26-u003-index) with \(x=e^{\mathrm i t}\) and
\[
 w=N^{-40\delta}/L,\qquad u=wN^{-80\delta},\qquad \eta=wN^{-120\delta}.
\]
Partition \([0,2\pi]\) into intervals \(I\) of lengths in \([w,2w]\).
The midpoint discs of radius \(8w\) map injectively under \(t\mapsto x\) individually and their images have bounded overlap by the spacing of the centers modulo \(2\pi\).

On the disc for \(I\) we can choose \(n-b_I\) nonvanishing holomorphic roots of \(G_0(e^{\mathrm i t},y)\) with pairwise distinct values throughout the disc, with \(\sum_I b_I=O(nL)\).
Indeed the case \(q=1\) and the absence of coordinate factors give coprime coefficients in \(K[x]\) and separability over \(K(x)\).
Thus \(S(x)=\operatorname{Res}_y(G_0,\partial_y G_0)\ne0\) has degree at most \((2n-1)L\).
At \(x_0\) the fibre \(f=G_0(x_0,y)\) is nonzero by coprimality.
Write \(b=n-\deg f\) and \(g=\deg\gcd(f,f')\).
The specialized Sylvester map sends polynomials of degrees at most \(n-2,n-1\) to combinations of \(f,f'\) divisible by the gcd and of degree at most \(2n-2-b\).
Its rank is at most \(2n-1-b-g\), also for constant \(f\), with the space of negative degree bound taken to be zero.
Constant row operations therefore give \(\operatorname{ord}_{x_0} S\ge b+g\).

From a regular base point in each disc follow the germs along paths to the zeros of \(S(x)G_0(x,0)\), chosen so the corresponding small loops generate the fundamental group of the punctured disc.
The homogenized roots vary continuously as a multiset in the projective line since the coefficient vector never vanishes.
Mark the germs tending to infinity, a multiple finite root or zero along each such path.
At most \(b+2g+\mathbf1_{f(0)=0}\) are marked per path since a multiplicity \(a\ge2\) costs \(a\le2(a-1)\) germs.
Every unmarked germ arrives at a simple nonzero finite root, extends locally by the implicit function theorem and is fixed by all the generators.
It therefore extends as a single-valued holomorphic nonvanishing branch throughout the disc, with distinct survivors taking distinct values.
Summing the losses using bounded overlap and \(\deg_x G_0(x,0)\le L\) proves the stated count.

For each survivor \(y_i(t)\) let \(A_{I,i}\) be the supremum of \(|\log|y_i||\) on the concentric disc of radius \(4w\).
Since \(\log|y_i|\) is harmonic, the submean inequality bounds \(A_{I,i}\) by \(O(w^{-2})\) times the integral of \(|\log|y_i||\) on the larger disc.
For almost every \(t\) with \(|\operatorname{Im}t|<8w\), the branches lie among the nonzero roots of \(G(e^{\mathrm i t},Y)\).
After removing the initial power of \(Y\) the coefficient sum is at most \(e^{8Lw}\).
Jensen's formula for this polynomial and its reversal bounds the sum of absolute logarithms of all nonzero root moduli with multiplicities by
\[
 16Lw-\log|C_+(e^{\mathrm i t})|-\log|C_-(e^{\mathrm i t})|.
\]
For each sign the horizontal period mean of \(\log|C_\pm|\) is at least \(\log|c_\pm|-8Lw\), by removing the initial \(x\)-power and applying Jensen at zero.
By (8) the strip integral over one period is \(O(Rw)\).
Bounded overlap gives
\[
 \sum_{I,i} A_{I,i}\ll R/w .
 \tag{9}
\]
Discarding those with \(A_{I,i}>N^{40\delta}\) therefore costs \(O(RL)\) branches in total.

Subdivide each interval into patches of lengths in \([u,2u]\) and assign distinct labels in \(\{1,\ldots,n\}\) to the remaining branches on each patch, independently across patches and once for all \(q\).
Choose \(g_i=\log y_i\) with imaginary part in \([-\pi,\pi]\) at the patch midpoint.
On the \(2u\)-neighbourhood of the patch the interior gradient bound for the harmonic real part and integration give
\[
 |g_i'|\ll N^{40\delta}/w,\qquad
 |\operatorname{Im}g_i|\le\pi+1,\qquad |g_i|\ll N^{40\delta},
\]
since \(uN^{40\delta}/w=o(1)\).
Use representatives \(0\le k<B\) and \(t_k=2\pi k/B\).
For a label present at \(t_k\) at distance at least \(4\eta\) from the patch ends, solve
\[
 \mathrm i Bt=g_i(t)+2\pi\mathrm i k,\qquad \alpha=e^{\mathrm i t}.
 \tag{10}
\]
The map \(t\mapsto t_k+g_i(t)/(\mathrm i B)\) contracts the closed disc of radius \(C_1N^{40\delta}/B\) about \(t_k\) into itself for a fixed sufficiently large \(C_1\).
Indeed \(N^{40\delta}/(B\eta)\le N^{-800\delta}\) and \(N^{40\delta}/(Bw)\le N^{-920\delta}\).
The resulting roots of \(G_0(T,T^B)\) are distinct since real parts stay inside the corresponding patches in \((0,2\pi)\), distinct labels there give distinct values and (10) recovers \(k\) on one branch.

Missing labels, trimmed patch ends and subsequent exclusion of the exceptional vertical fibres cost in total
\[
 O\big((nL+RL)(Bw+1)+(n/u)(B\eta+1)+L\big)
 =O(N^{1-40\delta}\log N)=o(E)
\]
by (4), \(Lw=\eta/u=N^{-40\delta}\) and \(1/(Bu)\le N^{-880\delta}\).
We have indexed \(N-o(E)\) distinct roots in a polynomial of degree at most \(N+L\).
Thus all but \(o(E)\) roots of \(H\) occur since \(L=o(E)\).
Keep just the pairs giving roots of \(H\), and let \(I_i\) be their indices on label \(i\), \(d_i=|I_i|\).
These sets remain fixed.
For \(\theta_\alpha=\operatorname{Re}t\) and \(\rho_\alpha=|\log|\alpha||\), (10) and (8) give
\[
 |\theta_\alpha-t_k|\le(\pi+1)/B,\qquad
 \sum_{\alpha\ \mathrm{indexed}}\rho_\alpha\le10dR/B .
 \tag{11}
\]

<a id="approx"></a>
## Approximation on the patches

We give the two uses of [Lemma 4.2, pp. 26–27 and 30](../audits/literature/ND26/Yin_U003.md#nd26-u003-approximation).
Put \(P_*=\lceil LN^{300\delta}\rceil\), \(s=\lceil N^{70\delta}\rceil\) and \(A=N^{60\delta}\).
Given a function on each patch holomorphic and bounded by two on its \(\eta\)-neighbourhood, there is one Laurent polynomial \(p\) supported in \([-P_*,P_*]\) with circle supremum at most three.
Its value \(p(e^{\mathrm i t})\) approximates the corresponding function with error at most \(e^{-A}\) when \(\operatorname{Re}t\) is in that patch at distance at least \(3\eta\) from the ends and \(|\operatorname{Im}t|\le C_1N^{40\delta}/B\).

Indeed convolve the periodic indicator of distances at least \(3\eta/2\) from the endpoints with \(s+2\) probability boxes of radius \(\eta/(4(s+2))\).
The cutoff vanishes within \(\eta\) of each cut and equals one beyond \(2\eta\).
Differentiating separate boxes through order \(j\le s\) costs at most \((Cs/\eta)^j\) in the supremum bound by total variation and leaves two boxes for continuity.
Multiplication by the given functions gives a periodic \(C^s\) function with \(s\)th derivative bounded by \(C(Cs/\eta)^s\) by Cauchy's estimate at radius \(\eta/2\) and the product rule, with absolute constants \(C\).
Integration by parts \(s\) times bounds the real uniform tail after Fourier truncation at \(P_*\) by
\[
 CP_*\left(\frac{Cs}{\eta P_*}\right)^s\le e^{-3A}
\]
since \(P_*\eta/s\gg N^{70\delta}\) and \(P_*\le B\le N\).
Take the truncation as \(p\), so its circle bound follows.

At such a real point \(t_0\) put \(t=t_0+z/P_*\) and denote the approximation error by \(D(z)\).
It is holomorphic near \(|z|\le1\) since \(1/P_*<\eta\), and \(|D|\le 2+3\exp(1)\) there by the maximum principle for \(X^{P_*}p(X^{\pm1})\).
On the real diameter the cutoff is one and \(|D|\le e^{-3A}\).
In the upper half-disc \(U(z)=2\operatorname{Im}z+\operatorname{Re}(z^2)\) is harmonic, nonnegative on the diameter and at least one on the semicircle.
Subharmonic comparison gives
\[
 \log|D(z)|\le-3A+(3A+\log(2+3\exp(1)))U(z).
\]
Reflect the barrier for the lower half-disc.
Taking \(t_0=\operatorname{Re}t\) gives \(|z|\le C_1P_*N^{40\delta}/B=o(1)\), proving the complex bound.

<a id="minor"></a>
## A nonzero approximation minor on every cover

Fix \(q\) and assign the column indexed by \((i,k)\) to the sheet \((i,h)\), where \(h=k\bmod q\) in \(\{0,\ldots,q-1\}\) uses the fixed representative \(0\le k<B\).
Write \(\mathrm e(t)=\exp(2\pi\mathrm i t)\).
By (10),
\[
 \alpha^{B_q}=\mathrm e(h/q)\exp((g_i(t)-\mathrm i a_qt)/q).
\]
Apply the approximation just proved to the functions
\[
 f_{b\lambda i}(t)=
 \exp\big(b(g_i(t)-\mathrm i a_qt)/q\big)F_\lambda(e^{\mathrm i t},y_i(t)),
\]
using zero where the label is absent.
The powers of \(|y_i|\) are at least \(b/q\) when \(|y_i|\le1\) and at most \(-1+b/q\) in the complementary expression when \(|y_i|>1\).
The remaining bound is \(\exp((L+q)\eta)\le2\) by normalization.
Thus on indexed columns the nonsupplementary entries are approximated by
\[
 \alpha^l\mathrm e(bh/q)p_{b\lambda i}(\alpha)
 \tag{12}
\]
with error at most \(e^{-A/2}\), since (10) puts \(t\) in the required region and \(|\alpha|^l\le\exp(O(N^{40\delta}))\).
The approximations have modulus at most two.

In \(V_q\) first prescribe deletion of the supplementary rows and choose the matching columns, then prescribe deletion of the remaining unindexed columns and choose the matching rows.
Laplace expansion for \(r\) prescribed deletions has at most \(d^r\) terms and each removed minor has modulus at most \(d^{r/2}\) by Hadamard.
The total logarithmic loss for the chosen complementary minors is \(O(E\log N)=o(d)\).
Thus the exact determinant remaining has log modulus at least \((d\log N-D_q)/2-o(d)\) by (8).

Expand by multilinearity in the columns using (12) plus its error.
The total modulus of terms with more than \(E\) error columns is at most \(\exp(O(d\log N)-EA/2)\) by Hadamard including the factor \(2^d\).
Even for the largest individual loss in (7) we have
\[
 d\log N+D_q=O(N^{1+\delta}\log N)=o(EA),\qquad EA=N^{1+30\delta}.
\]
Thus these terms account for at most half the modulus of the exact determinant for large \(N\).
Choose a largest term among the at most \(2^d\) remaining and expand along its error columns, costing another \(O(E\log N)\) in the logarithm after selection.
This leaves a square submatrix \(V'\) of (12) alone whose order \(d'\) and determinant satisfy
\[
 d'\ge d-2E,\qquad
 \log|\det V'|^2\ge d\log N-D_q-3d ,
 \tag{13}
\]
since \(2d\log 2+o(d)\le3d\).
In particular this minor has full rank even if its numerical lower bound is small.

<a id="gram"></a>
## Gram determinants and the counts per label

Put \(M=B/q\), \(m_q=h_q+2P_*\).
Then \(nqP_*\ll N^{1-699\delta}\), so \(nqm_q=d+o(E)\) and \(m_q\sim d/(nq)\).
Since \(d/(nq)\le M\), we have \(m_q\le2M\) eventually.
Use the [factorization on pp. 27–28](../audits/literature/ND26/Yin_U003.md#nd26-u003-gram) by forming \(W\) with the \(d'\) retained columns and rows \((i,h,l')\) for \(-P_*\le l'<h_q+P_*\).
Each column contains \(\alpha^{l'}\) on its own sheet and zero elsewhere.
Write \(V'=UW\), where a retained row \((l,b,\lambda)\) of \(U\) has entry \(\mathrm e(bh/q)[X^j]p_{b\lambda i}\) at \((i,h,l+j)\) for \(|j|\le P_*\) and zero otherwise.
By circle Parseval each squared row norm is at most \(9nq\).
Cauchy–Binet and Cauchy–Schwarz on the minors, followed by Hadamard, give
\[
 |\det V'|^2\le\det(UU^*)\det(W^*W)\le(9nq)^{d'}\det(W^*W).
\]
Since \(N=nB\), (13) gives
\[
 \log\det(W^*W)\ge d'\log M-D_q-6d .
\]
Full column rank forces at most \(m_q\) columns on each sheet.
Shifting the exponents by \(P_*\) multiplies the columns by \(\alpha^{P_*}\), changing this logarithm by at most \(2P_*\sum\rho_\alpha\le20P_*dR/B=o(d)\).

On a shifted block \(W_0\) missing \(r\) columns, add \(r\) unit points maximizing the modulus of the resulting square Vandermonde determinant \(\det V_{i,h}\).
Its squared modulus averaged over independent uniform points equals \(r!\det(W_0^*W_0)\).
Expansion along the new columns gives alternants with disjoint Fourier supports for different row sets and squared norm \(r!\) for each, and Cauchy–Binet sums the old squared minors.
This includes an empty block with empty Gram determinant one.
The maximum is positive.
As a polynomial of degree less than \(m_q\) in one added point, the determinant attains its circle maximum there and vanishes at every other addition on the sheet.
Reversal and the maximum principle bound its supremum on \(|z|\le1+1/m_q\) by \(\exp(1)\) times that maximum.
Cauchy's derivative estimate therefore gives angular separation at least \(1/(\exp(1)m_q)\) among additions on the sheet.

There are at most \(2E\) omitted original columns and at most \(3E\) added ones since \(nqm_q-d'\le3E\).
The shifted Gram determinant factors over the sheets, so the average bound and \(3E\log M=o(d)\) give
\[
 \sum_{i,h}\log|\det V_{i,h}|^2\ge nqm_q\log M-D_q-8d .
 \tag{14}
\]
If \(r_i\) original columns remain on label \(i\), then \(r_i\le d_i\) and \(r_i\le qm_q\).
Consequently
\[
 \sum_i|d_i-d/n|
 \le\sum_i(d_i-r_i)+\sum_i(qm_q-r_i)+|nqm_q-d|
 \le 6E .
 \tag{15}
\]
The retained columns and additions may depend on \(q\).
Equation (15) concerns the original counts and uses only the rank and cardinalities.

<a id="energy"></a>
## Weighted sums on the completed sheets

Use the [logarithmic kernel of §4.6, pp. 28–29](../audits/literature/ND26/Yin_U003.md#nd26-u003-energy).
On each completed sheet set \(\rho_\alpha=0\) for the additions and use their actual arguments.
Put
\[
 u_\alpha=\exp(-\rho_\alpha),\qquad
 Z_{i,h,j}=\sum_{\alpha\text{ on }(i,h)}u_\alpha^{|j|}e^{\mathrm i j\theta_\alpha},
 \qquad s_0=\exp(-1/M).
\]
On a single sheet absolute convergence of the logarithm series gives
\[
 \sum_{j\ge1}\frac{s_0^{2j}|Z_{i,h,j}|^2}{j}
 =-\sum_{\alpha,\beta}\log|1-s_0^2u_\alpha u_\beta e^{\mathrm i(\theta_\alpha-\theta_\beta)}| .
\]
The diagonal costs at most \(m_q\log M\) as \(1-e^{-2/M}\ge 1/M\) for \(M\ge2\).
For \(z=u_\alpha u_\beta e^{\mathrm i(\theta_\alpha-\theta_\beta)}\),
\[
 |1-s_0^2z|^2-s_0^2|1-z|^2=(1-s_0^2)(1-s_0^2|z|^2)\ge0,\qquad
 \frac{|\alpha-\beta|}{\max(1,|\alpha|)\max(1,|\beta|)}\le |1-z|.
\]
For the second inequality the difference of the squared right and left sides is zero on opposite sides of the unit circle and \((1-u_\alpha^2)(1-u_\beta^2)\) on the same side.
Thus the ordered off-diagonal terms over all sheets cost at most
\[
 -\sum_{i,h}\log|\det V_{i,h}|^2
 +nqm_q^2/M+2m_q\sum_\alpha\rho_\alpha .
\]
The last two terms are at most \(4d+40dR\) by (11), \(nqm_q\le2d\) and \(m_q\le2M\le2B\).
After (14) cancels the diagonal main term the total is at most \(60\Delta_q\).
Using \(s_0^{2j}\ge e^{-6}\) up to \(3M\) and conjugating gives
\[
 \sum_{i,h}\sum_{1\le |j|\le3M}\frac{|Z_{i,h,j}|^2}{|j|}
 \le 5\cdot10^4\Delta_q .
 \tag{16}
\]

<a id="return"></a>
## Returning to the grid

On each sheet replace each retained original point in \(Z\) by \(\mathrm e(k/B)\), keeping the additions fixed, and denote the resulting sums by \(Z'\).
The grid points on a sheet are spaced by \(2\pi/M\) or more in the linear order since the chosen representatives have a fixed residue modulo \(q\).
An arc across the cut at zero can use two pieces of that order.
Enlarging any arc of length \(1/M\) by \((\pi+1)/B\) at both ends leaves length at most \(10/M\), hence at most four grid points by the spacing on those pieces.
This also bounds the occupancy of the displaced angles and the overlap of their circular paths from the grid.
The added points have spacing at least \(1/(2\exp(1)M)\).
Thus an occupancy bound of sixteen on arcs of length \(1/M\) suffices for each of these sets, including the omitted grid points.

For such angles and any trigonometric polynomial \(f(t)=\sum_{|j|\le3M}a_j e^{\mathrm i jt}\),
\[
 \sum_\theta |f(\theta)|^2
 \le 16\left(M\int_0^{2\pi}|f|^2+2\int_0^{2\pi}|ff'|\right)
 \le 10^3 M\sum_j|a_j|^2 .
 \tag{17}
\]
Indeed average on a centered arc of length \(1/M\) and integrate the absolute derivative of \(|f|^2\) there, then use bounded overlap, Parseval and \(\|f'\|_2\le3M\|f\|_2\).

Now take the ordinary polynomial \(f(z)=\sum_{1\le j\le3M}a_jz^j\).
Join each retained grid point to \(e^{\mathrm i\theta_\alpha}\) on the circle and then radially to \(u_\alpha e^{\mathrm i\theta_\alpha}\).
The total lengths \(L_{i,h}\) on the sheets satisfy \(\sum L_{i,h}\le15dR/B\) by (11) and \(1-u_\alpha\le\rho_\alpha\).
On one sheet the integrals of \(|f'|^2\) along the circular parts sum to at most \(16\cdot2\pi\sum j^2|a_j|^2\) by the overlap bound.
Extend each radial integral to \(0\le r\le1\) and apply (17) to \(f'(re^{\mathrm i t})\) before integrating in \(r\).
This gives at most \(10^3 M\sum j^2|a_j|^2/(2j-1)\) on these parts.
Cauchy–Schwarz along all paths on that sheet yields
\[
 \left|\sum_j a_j(Z_{i,h,j}-Z'_{i,h,j})\right|^2
 \le 2\cdot10^3 L_{i,h} M\sum_j j|a_j|^2 .
\]
Choose \(a_j=\overline{Z_{i,h,j}-Z'_{i,h,j}}/j\) and sum the resulting bounds over sheets and both signs.
The squared errors with weights \(1/|j|\) sum to at most \(6\cdot10^4 dR\) since \(M\le B\).
Together with (16) this gives
\[
 \sum_{i,h}\sum_{1\le |j|\le3M}\frac{|Z'_{i,h,j}|^2}{|j|}
 \le 3\cdot10^5\Delta_q .
 \tag{18}
\]

<a id="round"></a>
## Rational and integer frequencies

For integer \(j,\ell\) and \(0\le b<q\) use the [transforms of §4.7, pp. 29–30](../audits/literature/ND26/Yin_U003.md#nd26-u003-frequencies)
\[
 S_i(\ell)=\sum_{k\in I_i}\mathrm e(\ell k/B),\qquad
 T_{i,b,j}=\sum_{k\in I_i}\mathrm e(bk/q+jk/B),\qquad
 T'_{i,b,j}=\sum_{h=0}^{q-1}\mathrm e(bh/q)Z'_{i,h,j}.
\]
The sums \(S_i\) are the same for all \(q\), while \(T,T'\) are defined for the chosen \(q\).
Orthogonality in \(h\) multiplies the squared norm by \(q\), so (18) gives
\[
 \sum_{i,b}\sum_{1\le |j|\le3M}\frac{|T'_{i,b,j}|^2}{q|j|}
 \le3\cdot10^5\Delta_q,\qquad
 T'_{i,b,0}=0\quad(1\le b<q).
 \tag{19}
\]
The vanishing follows from the equal completed counts \(m_q\).
Before this transform the difference between the two systems consists on each sheet of omitted grid points and added points with opposite signs.
For \(r\) points of either set the adjoint of (17) on weights of modulus one gives squared Fourier norm at most \(10^3Mr\) over \(|j|\le3M\).
Adding the two bounds with a factor two, using the count \(5E\) and transforming gives
\[
 \sum_{i,b}\sum_{|j|\le3M}|T_{i,b,j}-T'_{i,b,j}|^2\le10^4BE .
 \tag{20}
\]

The phase correcting \(bB/q+j\) to \(bB_q+j\) is \(e^{-\mathrm i ba_qt_k/q}\).
Use the patch approximation on \(e^{-\mathrm i ba_qt/q}\), bounded by \(e^{q\eta}\le2\) on the prescribed neighbourhoods, taking exactly one for \(b=0\).
With the resulting Laurent coefficients \(c_{b,l}\), put
\[
 (\mathcal P_b X)_j=\sum_{|l|\le P_*} c_{b,l}X_{j+l}.
\]
For \(k\in I_i\) the grid angles \(t_k\) have distance at least \(4\eta\) from the cuts.
Summing the approximation over \(I_i\) gives
\[
 S_i(bB_q+j)=(\mathcal P_b T_{i,b,\cdot})_j+O(Be^{-A}).
\]
The plus shift uses the multiplier \(\sum_l c_{b,l} e^{-\mathrm i lt}\), of supremum at most three, so the operator norm on \(\ell^2(\mathbb Z)\) is at most three.
For \(|j|\le M\) first truncate the inputs at \(3M\) in absolute value since \(P_*=o(M)\).
By (20) and the exponentially small errors on \(O(nqM)=O(N)\) outputs,
\[
 \sum_{i,b}\sum_{|j|\le M}
 |S_i(bB_q+j)-(\mathcal P_b T'_{i,b,\cdot})_j|^2
 \le2\cdot10^5 BE .
 \tag{21}
\]

Let \(J_*=BN^{-6\delta}\).
On \(J_*\le j\le M/2\), weighting (21) by \(1/(qj)\) costs at most \(2\cdot10^5 N^{6\delta}E=o(d)\).
For the main term split this output range into dyadic intervals \([J,2J)\) starting at \(J_*\), truncating the last interval.
Each uses only inputs \(j'\in[J/2,3J]\) since \(P_*=o(J_*)\).
On each interval the operator norm squared costs nine and \(1/(qJ)\le3/(qj')\).
The enlarged intervals have overlap at most four and lie in \((0,3M]\).
By (19), including a factor two for adding the error, we get the replacement for (4.24),
\[
 \sum_{i,b}\sum_{J_*\le j\le B/(2q)}
 \frac{|S_i(bB_q+j)|^2}{qj}
 \le 10^8\Delta_q .
 \tag{22}
\]

<a id="sum"></a>
## The two sums over covers

For \(1\le\ell<B\) with \(\|q\ell/B\|_{\mathbb R/\mathbb Z}\le1/Q\), where the norm denotes distance to the nearest integer, take that integer as \(b\) and put \(j=\ell-bB_q\).
If the nearest integer is \(q\), use \(b=0,\ j=\ell-B\).
Then \(0\le b<q\), \(\ell=bB_q+j\bmod B\), and \(|j|\le B/(qQ)+q\).
Distinct \(\ell\) give distinct pairs for this \(q\).
Since \(q+P_*=o(B/(qQ))\) uniformly, only inputs \(|j'|\le2B/(qQ)\) enter (21) at these outputs.
The zero input of \(T'\) vanishes for \(b\ne0\) by (19).
For \(b=0\) the operator is the identity and \(j\ne0\), so we can set the zero input to zero in that case as well.
Truncating to these nonzero inputs, using \(q|j'|\le2B/Q\) in (19) and the norm bound in (21), gives
\[
 \sum_i\sum_{\substack{1\le\ell<B\\ \|q\ell/B\|_{\mathbb R/\mathbb Z}\le1/Q}}
 |S_i(\ell)|^2
 \le 2\cdot10^7(BE+B\Delta_q/Q).
\]
Here the coefficient of \(B\Delta_q/Q\) needs at most \(2\cdot9\cdot2\cdot3\cdot10^5\).
For the union of these frequency sets over \(q\le Q_0\), the second range of (7) bounds the total by
\[
 2\cdot10^7\big(BEQ^{1/4}+11 B\Delta/Q^{3/4}\big)
 =o(dB/\log N)
 \tag{23}
\]
by (4) and \(\log Q\sim\delta\log N\).

For every remaining \(\ell\), put the \(Q+1\) fractional parts of \(j\ell/B\) for \(0\le j\le Q\) into \(Q\) equal intervals.
Subtracting a pair in one interval and reducing gives coprime \(b_0,q_0\) with
\[
 Q^{1/4}<q_0\le Q,\qquad
 |\ell/B-b_0/q_0|\le1/(q_0Q).
\]
A reduced denominator at most \(Q_0\) would have put \(\ell\) in the preceding union.
In each full block of \(q_0\) consecutive indices \(q\le Q\), the residues \(v=qb_0\bmod q_0\) run through all classes.
For \(4\le v\le q_0/4\) the error at most \(1/q_0\) in \(q\ell/B\) cannot cross an integer.
Set \(b=\lfloor q\ell/B\rfloor\) and \(j=\ell-bB_q\), so \(0\le b<q\) and
\[
 \frac{B(v-1)}{qq_0}\le
 j=\frac Bq\{q\ell/B\}+\frac{ba_q}{q}
 \le\frac{B(v+1)}{qq_0}+q .
\]
Here braces denote fractional part.
Since \(j\ge3B/Q^2\ge J_*\) and \(q^2q_0\le Q^3=o(B)\), we have \(j\le B/(2q)\) and \(1/(qj)\ge q_0/(2Bv)\) eventually.
These terms occur in (22).
The sum of \(1/v\) over the indicated range is at least \((\log q_0)/2\) for large \(N\).
At least \(Q/(2q_0)\) full blocks therefore give weight at least \(Q\log Q/(32B)\) to each remaining \(\ell\).
Each triple \((q,b,j)\) specifies just one frequency modulo \(B\), and the \(S_i\) use the same \(I_i\) for every \(q\).
Summing (22) and using the first range of (7) bounds the total squared sum on these frequencies by
\[
 \frac{32B}{Q\log Q}\,10^8\sum_{q\le Q}\Delta_q
 \le 32\cdot11\cdot10^8\frac{B\Delta}{\log Q}.
\]

Restoring (23) and applying finite Parseval with the zero term removed yields
\[
 \sum_i d_i(B-d_i)
 =\sum_i\sum_{\ell=1}^{B-1}|S_i(\ell)|^2
 \le 4\cdot10^{10}\frac{B\Delta}{\log Q}.
\]
The function \(t(B-t)\) is \(B\)-Lipschitz on \([0,B]\), which contains \(d_i\) and \(d/n\).
By (15) the left side differs from \(dB(1-d/N)\) by at most \(6BE\).
Since \(E\log N=o(d)\) and \(d\le\Delta\), this proves (1).
Under the two asymptotic assumptions, \(\Delta/(d\log Q)\to0\) because \(\log Q\sim\delta\log N\), and \(L/N\le N^{-\sigma}\to0\).
Thus \(d/N\to1\).

<a id="scope"></a>
## Application and limitations

For an application with plane polynomials \(J,J_0\) the size in (1) is \(N_4=B\deg_y J_0\).
If \(N_4\asymp X\to\infty\), \(1\le L\le BX^{-\epsilon}\) and all the required covers are irreducible through \(X^\epsilon\) for fixed \(0<\epsilon<1\), one may take \(\sigma=\epsilon/2\).
Indeed \(N_4^{\epsilon/2}\le X^\epsilon\) eventually, so both the \(L\) constraint and the cover range follow with the same \(B\).
If also \(h_1(J)=o(\log X)\) and \(D_K(H)\ge(1-o(1))d\log X\), the two asymptotic hypotheses follow since \(\log N_4=\log X+O(1)\).
With the other hypotheses in the [degree statement](#statement), this excludes \(d\le(N_4+L)/2\) along any such sequence.

The discriminant lower bound is an input.
In (2) the term \(d\log\operatorname{rd}(K)\) must be retained for varying fields.
The [asymmetric estimate](../audits/literature/ND26/Yin_U001.md#nd26-u001), [ramification argument](../audits/literature/ND26/Yin_U002.md#nd26-u002-statement) and [C940 v1 on the closed-disc step](Yin_C_G0940_v1.md#application) concern the separate arithmetic problem.
The [plane construction](../audits/literature/ND26/Yin_U004.md#nd26-u004-plane) and [application in §7](../audits/literature/ND26/Yin_U005.md#nd26-u005-plane) require their own hypotheses.
Establishing the simultaneous irreducibilities and extending the specialization theorem in §7 uniformly are separate problems.

The alternating vertices in [ND26, p. 21](../audits/literature/ND26/Yin_U003.md#nd26-u003-statement) illustrate the need for the cover hypothesis.
For even \(B\), taking \(G=G_0=y-1\), \(K=\mathbb Q\), \(L=1\) and \(H=T^{B/2}-1\) gives \(D_K(H)=d\log d\) by multiplying the derivatives at the roots, with \(d=N/2\).
The order-two cover is \(z^2-1\) and fails the required irreducibility.

## Assessment history

### Decision varying-fields-on-covers

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:42 |
| status | proved |
| reason | I accept (1) and the limiting implication after R2353. The weighted average selects one infinite place for both ranges of covers. The approximation and completion costs are uniform in that choice, and summing the errors on each of the two ranges retains the required logarithmic gain. The estimate still needs the discriminant lower bound on the same divisor and every indicated cover irreducibility. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C944 v2](#statement) | Quantitative and asymptotic degree recovery on cyclic covers over varying fields. |
| argument | [Normalization](#local) | Local determinant bounds, the relative discriminant and the immediate cases. |
| argument | [Independent rows](#rows) | A basis on each cover and the relative norm argument. |
| argument | [A common place](#place) | The two cover averages, radial costs and leading coefficients. |
| argument | [Branches](#grid) | Root labels and paths shared by all covers. |
| argument | [Approximation](#approx) | Fourier expansions on the selected pieces. |
| argument | [Minor](#minor) | Uniform selection of columns for each cover. |
| argument | [Completion](#gram) | Gram estimates, separated additions and counts per label. |
| argument | [Energy](#energy) | Logarithmic energy on each completed sheet. |
| argument | [Grid](#return) | The displacement error for the same selected place. |
| argument | [Frequencies](#round) | The correction for nonzero residue and the rational frequency estimate. |
| argument | [Both ranges](#sum) | Small denominators, harmonic weight, index count and the numerical constant. |
| argument | [Application](#scope) | Remaining hypotheses in the arithmetic use. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-statement) | Normalization of the discriminant and comparison with the fixed-field statement. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-local) | Local truncations and the field discriminant. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-rows) | The relative norm calculation on a cover. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-index) | The common indexing of the selected branches. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-approximation) | Approximation and nonzero minors. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-gram) | The Gram and separation estimates. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-energy) | From logarithmic energy to the grid. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-frequencies) | The two ranges of denominators. |
| support | [ND26 U002](../audits/literature/ND26/Yin_U002.md#nd26-u002-statement) | The original ramification hypothesis in one application. |
| support | [ND26 U004](../audits/literature/ND26/Yin_U004.md#nd26-u004-plane) | The simultaneous covers required for a specialization. |
| support | [ND26 U005](../audits/literature/ND26/Yin_U005.md#nd26-u005-plane) | The source plane construction. |
| review | [R2353](../audits/reviews/Yin_R_G2353_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-varying-fields-on-covers)
