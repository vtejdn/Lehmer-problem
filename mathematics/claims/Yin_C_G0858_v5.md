---
author: Yin
---

# Discriminant bounds for Hankel divisibility of an integral radical

On 2026-12-12 UTC the research delegate for Yin developed this project deduction for the [unrestricted total Mahler measure problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how much arithmetic divisibility survives on the actual Taylor matrices of a single integral radical.
The [dyadic profile](Yin_C_G0858_v4.md#dyadic-profile) requires simple residue roots.
Here the local argument uses the characteristic-zero branch points and allows arbitrary collisions in reduction.
The fixed-prime determinant conclusion uses the candidate [shift-module identity](Yin_C_G0858_v4.md#hankel).
The all-prime bound for rectangular matrices and the boundary estimate below have separate proofs.
These are candidate arguments for Yin, with no inherited review of the new statements.

<a id="scalar"></a>
## Scalar bounds

Let \(b\ge2\) be an integer and \(A,B\in\mathbb Z[x]\) coprime squarefree polynomials with \(A(0)=B(0)=1\) and leading coefficients in \(\{1,-1\}\).
Allow either to be constant.
Assume
\[
 S=AB,\qquad n=\deg S\ge1,\qquad D=|\operatorname{disc}S|,\qquad
 f=(A/B)^{1/b}=\sum_{\ell\ge0}a_\ell x^\ell\in1+x\mathbb Z[[x]] .
\]
For \(n=1\) use the discriminant one.
The [integral root test](Yin_C_G0858_v4.md#root-test) applies to \(A/B\) by integral formal division.
Write
\[
 H_{h,m}=(a_{i+j+1})_{0\le i<h,\ 0\le j<m},\qquad
 \Delta_m=\det H_{m,m}.
\]
For \(m\ge1\) let \(G_m\) be the nonnegative gcd of all \(m\)-row minors of \(H_{m+n-1,m}\).
The column rank is \(m\) and \(G_m>0\).
At a fixed prime \(p\), normalize \(v_p(p)=1\), put \(v_p(0)=+\infty\), and set \(D_p=v_p(D)\).
Then
\[
 \limsup_m\frac{v_p(G_m)}{m^2}\le\frac{2D_p}{n^2},
 \qquad
 \liminf_m\frac{v_p(\Delta_m)}{m^2}\le\frac{2D_p}{n^2}.
 \tag{1}
\]
The bound at all primes together is
\[
 \limsup_m\frac{\log G_m}{m^2}
       \le \frac{2\log D}{n^2}+\frac b n,\qquad
 \log D\le n\log n+2(n-1)(m(A)+m(B)).
 \tag{2}
\]
Here \(m(Q)=\log M(Q)\) is total logarithmic Mahler measure, whereas the unadorned \(m\) indexes the number of columns.
The discriminant inequality is [Mahler's bound, Mah64, Lemma 1 and Theorem 1, pp. 257 and 261](../literature/pdf/Mah64--reprint.pdf#page=6) for \(n\ge2\), with the degree-one case immediate.
It follows from the Vandermonde determinant on the \(n\) distinct roots, bounding each row at \(\alpha\) by \(\sqrt n\max(1,|\alpha|)^{n-1}\).
We take limits with each input fixed.
The leading bounds in (1)–(2) display their dependence on the input.

The same assertions hold with \(S\) any squarefree integer polynomial of degree \(n\ge1\) with these unit endpoints and with \(f\in1+x\mathbb Z[[x]]\) satisfying
\[
 b f'/f=\sum_{i=1}^n\frac{c_i}{x-\alpha_i},\qquad
 c_i\in\mathbb Z\setminus b\mathbb Z,
 \tag{3}
\]
where the \(\alpha_i\) are the roots of \(S\).
Replace \(m(A)+m(B)\) by \(m(S)\) in (2).
For the pair the residues are \(+1\) on \(A\) and \(-1\) on \(B\).
Equation (3) means equality of expansions at zero.
It implies that \(f\) is nonrational over every \(\mathbb Q_p\), since a rational logarithmic derivative has integer orders as residues.
Equivalently one can work in a splitting field at each prime, with \(bS f'/f\) the same polynomial over \(\mathbb Q\) by comparison of its coefficients at zero.
This extension includes the normalized product in [C858 v4, (2)](Yin_C_G0858_v4.md#construction), where the first level has residue \(1-b\) and the other levels have residue one.

<a id="local"></a>
## A local estimate on any set of differing residues

Fix an embedding of the splitting field in a finite extension of \(\mathbb Q_p\) and extend \(v_p\) with the same normalization.
Further finite extensions do not change these valuations.
Let \(v_G\) be minimum coefficient valuation on polynomials, extended by subtraction to rational functions.
Multiplicativity follows by scaling to integral primitive polynomials and multiplying nonzero reductions.
This is the Gauss valuation used in [C147 v97](Yin_C_G0147_v97.md#denominators).
All \(\alpha_i\) are units, and
\[
 \rho_{il}=v_p(\alpha_i-\alpha_l)\ (i\ne l),\qquad
 t_i=\max_{l\ne i}\rho_{il},\qquad
 \delta_i=\sum_{l\ne i}\rho_{il},\qquad
 \sum_i\delta_i=D_p.
\]
Use zero for an empty maximum.

Allow arbitrary integer \(c_i\), including zero.
Let \(I\) be a set of \(u\ge1\) indices with \(b\nmid c_i\) for \(i\in I\), and set \(C=\max_i|c_i|\).
For nonzero polynomials \(U,V\) over the local field with total degree \(a=\deg U+\deg V\), put
\[
 Z=S\left[b\left(\frac{U'}U-\frac{V'}V\right)
                    -\sum_i\frac{c_i}{x-\alpha_i}\right].
\]
Then \(Z\ne0\) and
\[
 \begin{split}
 v_G(Z)&\le\max_i\delta_i+\frac{2aD_p}{u^2}+\log_p(C+ba),\\
 v_G(Z)&\le\left\lfloor\log_p(C+ba/u)\right\rfloor
                                    \quad\text{if }D_p=0 .
 \end{split}                                                     \tag{4}
\]
When \(p\mid b\) and \(p\nmid c_i\) throughout \(I\) one can drop the logarithmic term on the first line.
No separability of a reduction is required on that line.

### Proof on disjoint disks

Scale \(U,V\) separately to have Gauss valuation zero.
Then \(ZUV\) is a polynomial with Gauss valuation \(v_G(Z)\).
For a polynomial \(W=\sum w_k(x-\alpha_i)^k\) put \(w_{i,t}(W)=\min_k(v_p(w_k)+kt)\), \(t\ge0\), and extend to quotients.
For rational \(t\) this is the Gauss valuation after translating by \(\alpha_i\) and scaling by an element of valuation \(t\), adjoining it if necessary.
In particular \(w_{i,t}(W)\ge v_G(W)\) for polynomials.
Write \(w_i=w_{i,t_i}\).

Take rational \(t>t_i\) sufficiently close to \(t_i\) to avoid the finitely many distances to the zeros of \(U,V\).
On the circle of radius \(p^{-t}\) about \(\alpha_i\), put \(y=x-\alpha_i\).
For a linear factor with zero \(\beta\) expand \(1/(y-(\beta-\alpha_i))\) in \((\beta-\alpha_i)/y\) if \(|\beta-\alpha_i|_p<p^{-t}\), and in \(y/(\beta-\alpha_i)\) otherwise.
The coefficient of \(y^{-1}\) is respectively one or zero.
Both geometric expansions converge in the scaled Gauss valuation.
After rescaling the variable to radius one, a Laurent series with coefficients tending to zero at both ends has valuation the minimum coefficient valuation.
This follows from reduction of the finitely many minimal terms, whose nonzero Laurent polynomial also proves multiplicativity.
Thus a nonzero coefficient \(c\) of \(y^j\) bounds the valuation from above by \(v_p(c)+jt\).

Let \(k_i\) count the zeros of \(U\) minus those of \(V\) in this disk, with multiplicities.
The count stabilizes as \(t\downarrow t_i\).
The disks for the different \(i\) are disjoint because each radius is strictly below the distance to every other center.
Therefore \(\sum_{i\in I}|k_i|\le a\).
The coefficient of \(y^{-1}\) in \(Z/S\) is \(bk_i-c_i\), a nonzero integer on \(I\).
In particular \(w_{i,t}(Z/S)\le v_p(bk_i-c_i)-t\).
The simple factor at \(\alpha_i\) contributes \(t\) to \(w_{i,t}(S)\), and every other factor contributes its untruncated distance valuation.
Since \(w_{i,t}(S)=t+\delta_i\), this gives
\[
 \begin{split}
 v_G(Z)&\le w_{i,t}(ZUV)\\
       &\le \delta_i+w_{i,t}(U)+w_{i,t}(V)+v_p(bk_i-c_i).
 \end{split}
\]
Taking the limit uses continuity of the minimum of finitely many affine functions for \(U,V\).
In particular when \(D_p=0\) all \(t_i,\delta_i\) vanish.
Translation by a unit preserves the unit-disk Gauss valuation in both directions.
Choose an index with \(|k_i|\le a/u\) to obtain the second part of (4), even over a ramified extension, because the residue is a rational integer.

### Averaging over the centers

Let \(M\) have indices \(I\), diagonal \(t_i\) and off-diagonal entries \(\rho_{il}\).
Use all roots of \(S\) in defining \(t_i,\delta_i\), including those outside \(I\).
Minimize \(\omega^\top M \omega\) on the probability simplex, with minimum \(E\).
The uniform vector gives \(E\le 2D_p/u^2\), since \(t_i\le\delta_i\).
For a minimizer \(\omega\), variation of mass between positive coordinates gives \((M\omega)_i=E\) on its support, including the singleton case.

For any integral \(\beta\), choose a support index \(i\) maximizing \(\min(t_i,v_p(\beta-\alpha_i))\).
For \(l\ne i\) in the support,
\[
 \rho_{il}\ge\min(v_p(\beta-\alpha_i),v_p(\beta-\alpha_l))
             \ge\min(t_l,v_p(\beta-\alpha_l)).
\]
The diagonal term is bounded by \(t_i\), so
\[
 \sum_{l\in I} \omega_l\min(t_l,v_p(\beta-\alpha_l))\le E.
\]
For a factor \(x-\beta\) with nonintegral \(\beta\), its valuation on every disk equals its unit-disk Gauss valuation.
For an integral root \(\beta\) one has \(w_i(x-\beta)=\min(t_i,v_p(\beta-\alpha_i))\) and \(v_G(x-\beta)=0\).
Factoring any primitive \(W\) now gives \(\sum_{i\in I}\omega_i w_i(W)\le E\deg W\).
Indeed the leading coefficient and all the linear factors together contribute \(v_G(W)=0\) before the increments on the smaller disks.
Average the preceding local inequality and use \(v_p(bk_i-c_i)\le\log_p(C+ba)\).
If \(p\mid b\) and all the selected \(c_i\) are units this last valuation is zero.
This proves (4).

<a id="finite"></a>
## From the differential equation to a finite matrix

Fix \(r\ge0\) and \(h\ge r+n\).
Take a vector \((v_j)_{0\le j\le r}\in\mathbb Z_p^{r+1}\) with a unit coordinate and assume \(H_{h,r+1}v\equiv0\bmod p^s\), \(s\ge1\).
Set
\[
 V(x)=\sum_{j=0}^r v_j x^{r-j},\qquad
 U=[fV]_{\le r},\qquad W=fV-U .
\]
The notation \([\,\cdot\,]_{\le r}\) means Taylor truncation through degree \(r\).
Since \(f(0)=1\), the first unit coefficient of \(V\) stays a unit in \(U\) at the same index.
This argument permits \(V(0)\) divisible by \(p\) or zero.
The Hankel rows give \(W\in p^s\mathbb Z_p[[x]]+x^{h+r+1}\mathbb Z_p[[x]]\).

Put \(T=S\sum_i c_i/(x-\alpha_i)\), an integral polynomial of degree at most \(n-1\).
For the coprime pair \(T=A'B-AB'\).
Since \(bS f'=Tf\), the defect satisfies
\[
 \begin{split}
 P_*&=bS(U'V-UV')-TUV\\
    &=-bS(W'V-WV')+TWV .
 \end{split}                                                      \tag{5}
\]
Thus all coefficients below degree \(h+r\) lie in \(p^s\mathbb Z_p\).
The left side has degree at most \(2r+n-1<h+r\).
It equals \(ZUV\) in (4), so is nonzero and \(s\le v_G(Z)\).
Taking \(u=n\), \(a\le2r\) gives
\[
 s\le L_p(r):=
 \begin{cases}
 \max_i\delta_i+4rD_p/n^2+\log_p(C+2br),&D_p>0,\\
 \lfloor\log_p(C+2br/n)\rfloor,&D_p=0 .
 \end{cases}                                                       \tag{6}
\]
These are nonnegative bounds also for precision zero.
A nonzero kernel vector over \(\mathbb Q_p\) could be scaled to a primitive one with unbounded precision, so the matrix has full column rank.

<a id="smith"></a>
### Summing the Smith valuations

Let \(e_1\le\cdots\le e_m\) be the Smith valuations over \(\mathbb Z_p\) of \(H_{m+n-1,m}\).
For \(r=0,\ldots,m-1\) we have \(e_{r+1}\le L_p(r)\).
In Smith coordinates the span of the last \(m-r\) input directions meets the subspace supported on the first \(r+1\) original coordinates in a nonzero vector over \(\mathbb Q_p\), by dimension.
Scale it to be primitive in original coordinates.
The inverse change of coordinates is integral, so its image is divisible by \(p^{e_{r+1}}\).
Apply (6) to just those columns, with \(h=m+n-1\).
The same argument works for any specified subspace spanned by a subset of columns of a full-column-rank integral matrix.

By expansion of minors under invertible row and column operations in both directions, the ideal generated by the maximal minors is invariant.
On the diagonal matrix its valuation is \(\sum_i e_i\).
Consequently
\[
 v_p(G_m)\le \sum_{r=0}^{m-1} L_p(r)
          \le 2D_p m(m-1)/n^2+O_{S,b,C,p}(m\log(2m)).
\]
This proves the first assertion of (1).

At a single prime let \(r_s(f)\) be the rational approximation rank in [C858 v4, (4)](Yin_C_G0858_v4.md#hankel).
For \(r_s(f)<\infty\) the corresponding rectangular block of a minimizing rational approximation has rank at most \(r_s(f)\) over \(\mathbb Q_p\).
It has integral entries and the same column image modulo \(p^s\) as \(H_{m+n-1,m}\).
The minimum number of generators of this image is the count of Smith exponents below \(s\), hence at most \(r_s(f)\).
Thus \(B_f(m)=\sum_{s\ge1}(m-r_s(f))_+\le v_p(G_m)\).
The liminf identity there, applied to this nonrational \(f\), proves the second assertion of (1).
The rectangular bound alone gives no such upper bound on the determinant of its first \(m\) rows.

For the all-prime assertion sum the fixed-prime estimates only over the finite set \(p\mid D\).
For all remaining primes the second line of (6) gives
\[
 \sum_{p\nmid D} v_p(G_m)\log p
 \le\sum_{r=0}^{m-1}\psi(C+2br/n)
 = (b/n)m^2+o(m^2),
\]
where \(\psi(x)=\sum_{p^k\le x,\ k\ge1}\log p\).
The equality uses \(\psi(x)=x+o(x)\), the modulus-one case of [Ked07, Theorem 4, p. 3](../literature/pdf/Ked07.pdf#page=3), checked in the local Spring 2007 notes and [Ked07-U001](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz).
Only the stated asymptotic is used, at the existing statement-level scope without a source-proof audit.
The sum of the errors is \(o(m^2)\) by bounding each sufficiently late one by an arbitrarily small multiple of its argument.
This proves (2) without supposing that the contributing primes stay fixed.

<a id="residual"></a>
## The last directions of the square matrix

Write \(e'_1\le\cdots\le e'_m\) for the Smith valuations of \(H_{m,m}\), allowing infinity.
For \(1\le i\le m-n+1\) one has \(e'_i\le e_{i+n-1}\).
This is the row-deletion case of the invariant factor divisibility in João Filipe Queiró, [*Axioms for invariant factors*, §3, p. 267](https://www.emis.de/journals/PM/54f3/pm54f302.pdf#page=5).
Indeed the last \(m-i+1\) square Smith input directions meet the kernel of the extra \(n-1\) rows in dimension at least \(m-i-n+2\) over \(\mathbb Q_p\).
If \(e_{i+n-1}<e'_i\), that intersection meets the first \(i+n-1\) rectangular Smith input directions nontrivially.
A primitive vector there has rectangular image of valuation at most \(e_{i+n-1}\) and square image of valuation at least \(e'_i\), impossible since its extra rows vanish.
Thus the product of the first \((m-n+1)_+\) integer invariant factors of the square matrix divides \(G_m\), with empty product one.
Equivalently the gcd of minors of that smaller size divides \(G_m\), by the same determinantal-ideal calculation.

The possible additional contribution to \(\log|\Delta_m|\) for nonzero \(\Delta_m\) is concentrated in at most \(n-1\) remaining invariant factors.
For a primitive square relation modulo \(p^s\), take \(r=m-1,h=m\) in (5).
The shorter window gives
\[
 P_*\equiv x^{2m-1}E(x)\pmod{p^s},\qquad \deg E\le n-2.
 \tag{7}
\]
Indeed \(h+r=2m-1\) and \(\deg P_*\le2m+n-3\).
For \(n=1\) the residual is zero.
The possible nonzero residual is the precise missing step in using (6) for the entire square matrix.
No assertion here bounds these remaining factors at moving primes, or synchronizes the indices of small valuation in (1).

<a id="crossing"></a>
## A scaled first crossing for the boundary logarithm

Return to the coprime squarefree pair in the first statement.
Put \(\eta=m(A)+m(B)>0\), use normalized arclength \(\nu\), and define
\[
 W=\left\|\log|A/B|-\int\log|A/B|\,d\nu\right\|_{L^2(\nu)},
 \qquad L(t)=1+\log\log(3+t).
\]
For \(0<\eta<\eta_0\) with \(\eta_0>0\) absolute,
\[
 \frac Wb L(W/b)^2\gg \eta^{-1/2},
 \qquad
 b^2\ll \eta\,n\log(2n)L(n)^4 .
 \tag{8}
\]
The implicit constants are absolute.
The scale \(b\) comes from integral Euler exponents of the root.
This argument adapts [C909 v7, the first crossing and integer corrections](Yin_C_G0909_v7.md#crossing) to that lattice of exponents.
We give the estimates for the quadratic norm used here.

### Reflection and the first large coordinate

Use the signed list of bases \(\alpha\) of the factors \(1-\alpha x\) of \(A/B\), with signs \(+1\) in \(A\) and \(-1\) in \(B\).
Below, sums over this list are signed.
Put \(\gamma=\alpha\) for \(|\alpha|\le1\) and \(\gamma=1/\bar\alpha\) otherwise.
For \(l\ge1\) let
\[
 c_l=l^{-1}\sum\gamma^l,\quad r_l=l^{-1}\sum(\alpha^l-\gamma^l),\qquad
 (Kv)_l=\sum_{a\mid l}\frac{\mu_{\rm M}(a)}a v_{l/a},\quad
 (Jv)_l=\sum_{a\mid l}\frac1a v_{l/a}.
\]
Here \(\mu_{\rm M}\) is the Möbius function and \(K,J\) are inverse by divisor summation.
Reflection changes each boundary modulus by a constant factor.
The positive Fourier coefficients of the centered logarithm are \(-c_l/2\), by the logarithmic series, also in quadratic mean for circle factors since \(\sum l^{-2}<\infty\).
Thus \(\|c\|_2=\sqrt2 W\).

By [successive Euler cancellation](Yin_C_G0147_v180.md#last), \(f=\prod_{l\ge1}(1-x^l)^{u_l}\) formally with \(u_l\in\mathbb Z\).
Indeed after removal of earlier factors the negative of the next coefficient determines the exponent.
Taking logarithms of \(f^b=A/B\) gives
\[
 e=K(c+r)=b u .
\]
Let \(N\) be the least index with \(|(Kr)_N|\ge b/2\).
To see existence, let \(D_1,D_2\) be the products of \((1-\alpha x)/(1-\gamma x)\) for exterior bases in \(A,B\), respectively.
Then \(R=D_1/D_2\) has \(-\log R=\sum_{l\ge1} r_l x^l\) near zero.
It has an interior zero or pole by \(\eta>0\) and coprimality.
If no crossing occurred, \(r=JKr\) would give \(|r_l|\le (b/2)(1+\log l)\).
Exponentiating the resulting holomorphic logarithm on the disk contradicts that divisor.

Write the nonconstant coefficient lists of \(D_1,D_2,D_1D_2\) as \(a,c',d'\) respectively.
These series have constant term one and boundary moduli \(e^{m(A)},e^{m(B)},e^\eta\), respectively, by the [normalized reflection formula](Yin_C_G0917_v5.md#coefficient).
They are analytic on a neighborhood of the closed disk, hence Parseval gives
\[
 \|a\|_2+\|c'\|_2+\|d'\|_2\ll\sqrt\eta\qquad(\eta\le1).
 \tag{9}
\]

### The uniform matrix estimate

Use the matrix of [C909 v7, (6)](Yin_C_G0909_v7.md#matrix) on positive indices with
\[
 M_{jk}=\mathbf1_{j+k\mid N}\frac{k}{N}\mu_{\rm M}(N/(j+k)),
\]
interpreting the entry as zero unless the divisibility holds.
Its entrywise absolute matrix has bounded Euclidean operator norm independently of \(N\).
For completeness, on \(j\ge k^2/N\) use the weights \(w_i=i^{-1/2}\).
The row sum weighted by \(w_k/w_j\) is at most
\(\sqrt j\,N^{-1}\sum_{a<N/j}\sqrt{N/a}\ll1\).
The column sum weighted by \(w_j/w_k\) is bounded by \(k^{3/2}/N\) times the sum of \(j^{-1/2}\) over contributing \(j\).
When \(j\ge k\) this sum is at most \(\sum_{a\le N/k}\sqrt{2a/N}\ll N/k^{3/2}\).
For \(k^2/N\le j<k\), distinct values \(j=N/a-k\) are separated by at least \(k^2/N\), since \(a\le N/k\).
The \(i\)-th in increasing order is at least \(ik^2/N\) and there are at most \(N/k\), giving the same estimate.
Cauchy–Schwarz with the two reciprocal weight ratios in the bilinear form bounds the norm.

On \(j<k^2/N\) that spacing leaves at most one entry per column.
Restrict to \(K_0\le k<2K_0\), with \(K_0\) dyadic below \(N\).
The column sums are at most \(2K_0/N\), and each row has at most \(N/K_0\) entries so its sum is at most two.
The norm is \(O(\sqrt{K_0/N})\) by the same Cauchy–Schwarz argument with unit weights.
Summing these bounds proves the assertion.

Multiply the identity for \(-xR'/R\) by \(D_1D_2\).
For every \(l\ge1\) it gives
\[
 l r_l+\sum_{j+k=l}d'_j k r_k
      =l(c'_l-a_l)+\sum_{j+k=l}(k-j)a_jc'_k ,
\]
where the convolution indices are positive.
Multiply by \(\mu_{\rm M}(N/l)/N\) and sum over divisors \(l\mid N\).
The left side is \((Kr)_N+\sum_jd'_j(Mr)_j\).
The right side has linear part bounded by \((\sum_{l\ge1} l^{-2})^{1/2}\|c'-a\|_2\) and bilinear part \(O(\|a\|_2\|c'\|_2)\) by the absolute matrix estimate and its transpose.
Consequently
\[
 b/2\le |(Kr)_N|\ll\sqrt\eta(1+\|Mr\|_2)+\eta .
\]
For sufficiently small absolute \(\eta_0\), \(b\ge2\) lets us absorb the terms independent of \(Mr\).
Thus \(\|Mr\|_2\gg b/\sqrt\eta\).
Only the prefix \(l<N\) enters \(Mr\).

### The integral correction and the degree cost

Restrict all divisor operations to this prefix.
Set \(x_*=c/b\), \(X=\|x_*\|_2\) there.
Since \(|(Kr)_l|<b/2\) and \(u_l=e_l/b\) is integral,
\[
 |u_l|\le2|(Kx_*)_l|.
\]
For the support \(I\) of \(u\) of size \(h>0\), the rows of \(K\) indexed by \(I\) and the columns of \(J\) indexed by \(I\) each have operator norm \(O(L(h))\).
Indeed their respective Gram entries in absolute value are bounded by \(\zeta(2)\gcd(v,w)^2/(vw)\), by summing over common divisors or multiples.
The bound used here is the [LR17b-U001 specialization](../audits/literature/LR17b/Yin_U001.md#lr17b-u001) of [Lewko and Radziwiłł, arXiv:1408.2334v1, Theorem 5, p. 5](../literature/pdf/LR17b--arxiv.pdf#page=5), checked locally at statement level.
Apply the full-sum part of the maximal inequality to the distinct positive indices in \(I\) and the mean-zero function \(\{t\}-1/2\) with Fourier coefficients \(-1/(2\pi i j)\) for \(j\ne0\).
The inner product of two such dilates is \(\gcd(v,w)^2/(12vw)\) by orthogonality.
Using absolute values of the test coefficients gives the required Gram bound, enlarging the constant for bounded \(h\).
This use requires no assertion about the largest index.

It follows that \(\sqrt h\le\|u\|_2\ll L(h)X\), so \(h\ll(1+X)^4\) by \(L(h)\ll h^{1/4}\).
Thus \(\|Ju\|_2\ll L(X)^2 X\), also for empty support.
Now \(r/b=Ju-x_*\) on the prefix.
The matrix estimate and \(\|Mr\|_2\gg b/\sqrt\eta\) give the first part of (8), since \(X\le\sqrt2 W/b\).

For the second part apply the [reflected discriminant estimate, C147 v45, (2)](Yin_C_G0147_v45.md#energy) separately to each nonconstant member of the pair.
For a member of degree \(l\) with reflected base sums \(s_k\) and \(t=e^{-1/l}\) this gives
\[
 \sum_{k\ge1}\frac{t^k}{k}|s_k|^2
 \le l\log\frac1{1-t}+2(l-1)\eta-\frac{l(l-1)}2\log t.
\]
Only the nonzero integral discriminant is needed here, even if some roots are torsion.
Indeed the sum equals \(-\sum_{i,j}\log|1-t\gamma_i\bar\gamma_j|\).
The diagonal costs at most \(l\log(1/(1-t))\).
Off the diagonal use \(|1-tz|\ge\sqrt t\,|1-z|\) for \(|z|\le1\) and
\[
 |1-\gamma_i\bar\gamma_j|\ge
 \frac{|\alpha_i-\alpha_j|}{\max(1,|\alpha_i|)\max(1,|\alpha_j|)} .
\]
The latter follows by reflection and the disk inequality \(|1-z\bar w|^2-|z-w|^2=(1-|z|^2)(1-|w|^2)\).
The displayed sum controls \(\sum_{k\le l}|s_k|^2/k^2\) up to an absolute factor.
The remaining tail is \(O(l)\) since \(|s_k|\le l\).
Thus \(W^2\ll n\log(2n)\) by the triangle inequality and \(\eta\le1\).
Substitution in the first inequality proves (8).

The estimate is degree dependent.
Neither (8) nor a bound for one finite list of primes gives a positive uniform lower bound for \(\eta\).
Any comparison with an analytic determinant estimate must use the same coefficient shifts, row sets and nonzero determinants as the arithmetic argument.

## Assessment history

### Decision radical-discriminant-cost

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:10 |
| status | proved |
| reason | The logarithmic derivative retains a nonzero residue at every relevant branch point. The equilibrium weights charge the full discriminant, and the Smith comparison bounds the rectangular common divisibility while leaving the last square directions open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Scalar bounds](#scalar) | Discriminant, fixed prime, moving primes and general residues. Interlacing and degree of the remaining polynomial. Radical order, centered second moment and degree cost. |
| argument | [Local estimate](#local) | Disjoint disks, residue errors and equilibrium weights. |
| argument | [Differential defect](#finite) | Exact degree and precision of the rational approximation. |
| argument | [Invariant factors](#smith) | Smith summation, fixed-prime lower limit and rectangular gcd. |
| argument | [Square residual](#residual) | Intersections of the two systems of Smith directions. |
| argument | [Scaled crossing](#crossing) | Reflection, matrix bound and integral correction. |
| dependency | [Rank identity](Yin_C_G0858_v4.md#hankel) | Fixed-prime lower limit including infinite ranks. |
| dependency | [Original crossing](Yin_C_G0909_v7.md#crossing) | Initial divisor matrix with the new threshold derived here. |
| dependency | [Discriminant energy](Yin_C_G0147_v45.md#energy) | Each nonconstant factor separately. |
| dependency | [Prime weights](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Chebyshev asymptotic at modulus one. |
| review | [Independent review](../audits/reviews/Yin_R_G1498_v1.md#finding) | Complete proof including the residual example. The two requested attributions to Mahler and Queiró were added without changing the direct proofs. |

## Current assessment

[Selected decision](#decision-radical-discriminant-cost)
