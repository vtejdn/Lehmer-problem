---
author: Yin
---

# Savings in the volume of a rational graph over a finite interval of precisions

<a id="statement"></a>
## A saving on the original order

Let \(\alpha\) be a nontorsion algebraic unit with monic minimal polynomial \(P\) of degree \(d\).
Write \(K=\mathbb Q(\alpha)\), \(L=\mathbb Z[\alpha]\), \(T=m_\alpha\) for multiplication by \(\alpha\), \(\Delta=|\operatorname{disc}P|\) and \(\mu=m(P)>0\) for the [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract).
Positivity uses [Kronecker's theorem](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
Fix a prime \(p\) at which \(P\) has squarefree reduction and put \(\ell=\log p\).
For \(k\ge1\) set \(q=p^k\) and \(a=p^{k-1}\).
We work on \(L\) itself, also when the operators compared are \(T^a\) and \(T^{pa}\).

Give both copies of \(L\) the Euclidean metric
\[
             \|x\|^2=\Delta^{-1/d}\sum_{\tau:K\hookrightarrow\mathbb C}
                                      |\tau x|^2 .
\]
The two embeddings of each complex pair are counted separately.
The power basis has embedding determinant of absolute value \(\sqrt\Delta\) by the Vandermonde formula.
Its real Gram matrix before rescaling is the conjugate transpose of the embedding matrix times that matrix, so the rescaled lattice has covolume one.
The operator \(T\) is normal since it is diagonal in the embedding coordinates after complexification.

Let \(\sigma\) be the [Frobenius automorphism](Yin_C_G0241_v1.md#direct-etale-frobenius-lift) of \(L_p=L\otimes\mathbb Z_p\) lifting the \(p\)-power map modulo \(p\).
We use the [graph height](Yin_C_G0926_v1.md#graph) of a rational linear isomorphism \(A:K\to K\),
\[
 D_A=L\cap A^{-1}L,\qquad
 G_A=\{(x,Ax):x\in D_A\},\qquad
 dH_g(A)=\log\operatorname{vol}G_A
 =\log[L:D_A]+\tfrac12\log\det(\mathrm{Id}+A^*A).
\]
Here and below \(A\equiv\sigma\bmod q\) means \((A-\sigma)L_p\subseteq qL_p\).
Such \(A\) is invertible over \(\mathbb Z_p\) and satisfies \(AT^a\equiv T^{pa}A\bmod q\).
Indeed \(\sigma(\alpha)\equiv\alpha^p\bmod pL_p\), and raising an equality modulo \(p^s\), \(s\ge1\), to the \(p\)-th power gains at least one further digit by binomial expansion, including at two.
Thus \(\sigma(\alpha)^a\equiv\alpha^{pa}\bmod qL_p\).

**Candidate statement.**
For every fixed \(p\) and \(M_0>0\) there are constants \(C,d_0>0\) depending only on \(p,M_0\) with the following property.
For every such input with \(0<\mu\le M_0\) and \(d\ge d_0\), some integer \(d^2<k\le d^3\) and some rational isomorphism \(A\equiv\sigma\bmod p^k\) satisfy
\[
 \boxed{\displaystyle
        \frac12\log q-H_g(A)\ \ge\ \frac{1-C/d}{2d}\log q .}        \tag{1}
\]
For arbitrary degrees and intervals the lower bound is given in [equation (7)](#window).
In particular the additive loss in a lower bound of the form \(H_g(A)\ge\tfrac12\log q-O(1+\mu)\) cannot be uniform, even under the [numerical condition on the original measure](Yin_C_G0926_v2.md#statement) and even on the [Salem family below](#salem).
The guaranteed fraction of the log precision in (1) tends to zero.
The [instability criterion](#instability) concerns a different range of precisions relevant to the unrestricted problem.

<a id="filtration"></a>
## Residue ranks and the canonical polygon

**Definition.**
Put \(B=L\oplus L\) with the orthogonal sum metric, \(n=2d\), and
\[
 \Gamma_0=B,\qquad
 \Gamma_k=\{(x,y)\in B:y-\sigma x\in p^kL_p\}\quad(k\ge1).
\]
The index of \(\Gamma_k\) in \(B\) is \(p^{kd}\), since \(y-\sigma x\) runs through \(L_p/p^kL_p\).
Use the [canonical polygon and quotient metrics](Yin_C_G0926_v1.md#filtration) with slope equal to log covolume divided by rank.
Write \(s_{k,1}\le\cdots\le s_{k,n}\) for its slopes on \(\Gamma_k\), repeated by horizontal length.
For \(0\le r\le n\) put
\[
 b_{k,i}=k\ell/2-s_{k,i},\qquad
 B_k(r)=\sum_{i=1}^{r} b_{k,i},\qquad
 V_k=\|b_k\|_2^2=\sum_{i=1}^{n} b_{k,i}^2 .
\]
The ordinate of the polygon at rank \(r\) is \(rk\ell/2-B_k(r)\), with \(B_k(0)=B_k(n)=0\).

For a rational \(r\)-plane \(W\subset K\oplus K\) define
\[
 l_k(W)=\log\operatorname{vol}(\Gamma_k\cap W),\qquad
 \rho_k(W)=\dim_{\mathbb F_p}\operatorname{im}
              \big(\Gamma_k\cap W\longrightarrow B/pB\big).
\]
In particular \(\rho_k(K\oplus K)=d\) for \(k\ge1\), since the image is the graph of the invertible reduction of \(\sigma\).
For each \(x\in L\) one can choose \(y\in L\) representing \(\sigma x\bmod p^kL_p\).
For \(1\le r<n\) put \(g_{k,r}=s_{k,r+1}-s_{k,r}\).
When \(g_{k,r}>0\), let \(W_{k,r}\) be the rational vertex subspace at that rank.
Define
\[
 F_k=\sum_{r:g_{k,r}>0}g_{k,r}
           \left(\rho_k(W_{k,r})-\frac r2\right)\qquad(k\ge1).
\]
This sum is zero for a polygon with no proper vertices.

For every fixed \(W\) and \(k\ge1\) we have
\[
 \boxed{\displaystyle
       \rho_k(W)=r-\frac{l_k(W)-l_{k-1}(W)}{\ell}.}                \tag{2}
\]
Indeed \(\Gamma_k\cap pB=p\Gamma_{k-1}\) by division of the defining congruence by \(p\).
Intersecting with \(W\) gives \(p(\Gamma_{k-1}\cap W)\), which is the kernel of reduction on \(\Gamma_k\cap W\).
Its index is both \(p^{\rho_k(W)}\) and \(p^r\exp(l_{k-1}(W)-l_k(W))\).

At the vertex \(W=W_{k,r}\) we have \(l_k(W)=rk\ell/2-B_k(r)\).
The polygon at the preceding precision gives \(l_{k-1}(W)\ge r(k-1)\ell/2-B_{k-1}(r)\), even if \(W\) was not a vertex there.
Hence
\[
 \ell F_k\ge \sum_{r=1}^{n-1}g_{k,r}\big(B_k(r)-B_{k-1}(r)\big).
\]
Since \(g_{k,r}=b_{k,r}-b_{k,r+1}\) and both partial sums vanish at both endpoints, the right side is \(\langle b_k,b_k-b_{k-1}\rangle\).
It follows that
\[
 \boxed{\displaystyle
 \ell F_k\ge\frac{V_k-V_{k-1}+\|b_k-b_{k-1}\|_2^2}{2}.}            \tag{3}
\]
This estimate goes backwards from the current vertices.
At the next precision the same comparison would bound \(\rho_{k+1}(W)-r/2\) from above by \((B_{k+1}(r)-B_k(r))/\ell\).
Since \(\rho_{k+1}(W)\le\rho_k(W)\) by inclusion, this supplies no such upper bound on the current rank.

<a id="graphs"></a>
## Extracting a graph with the prescribed reduction

**Definition.**
For the fixed metrics and \(k\ge1\) let
\[
 D_k=\sup_{A\equiv\sigma\bmod p^k}\big(k\ell/2-H_g(A)\big)
\]
over rational linear isomorphisms.
These exist by lifting the matrix entries of \(\sigma\) modulo \(p^k\) to integers in a lattice basis, since the determinant is a unit at \(p\).
We claim
\[
 \boxed{\displaystyle
              F_k/d-\log(2d)\ \le\ D_k\ \le\ F_k/d.}               \tag{4}
\]
The left inequality is realized as a lower bound for the saving of a particular graph.

Fix \(k\) and enumerate the vertex spaces, including the endpoints, as \(0=W_0\subset W_1\subset\cdots\subset W_t=K\oplus K\).
Write \(r_i=\dim W_i\), \(\rho_i=\rho_k(W_i)\) and \(\lambda_i\) for the common slope in positions \(r_{i-1}+1,\ldots,r_i\).
Then
\[
 \sum_{i=1}^t\lambda_i(\rho_i-\rho_{i-1})
 =\frac12\sum_{i=1}^t\lambda_i(r_i-r_{i-1})-F_k
 =\frac{dk\ell}{2}-F_k .
\]
The first equality uses \(\rho_0=0\) and \(\rho_t=d=r_t/2\) in summation by parts.

For an admissible graph, \(G_A\) is the intersection of its rational span with \(B\), and is contained in \(\Gamma_k\).
Each \(G_A\cap W_i\) is primitive in \(B\), so its rank \(h_i\) survives reduction modulo \(pB\) and \(h_i\le\rho_i\).
In particular \(h_0=0\) and \(h_t=d\).
Project orthogonally off the real span of \(W_{i-1}\).
The kernel on \(G_A\cap W_i\) is exactly \(G_A\cap W_{i-1}\), since \(W_{i-1}\) is rational.
Thus projection induces an injection
\[
 \frac{G_A\cap W_i}{G_A\cap W_{i-1}}
      \longrightarrow
 \frac{\Gamma_k\cap W_i}{\Gamma_k\cap W_{i-1}} .
\]
The projection contracts the quotient volume because it projects off a space containing the real span of that kernel.
Semistability of the graded lattice bounds the log volume of the image below by \(\lambda_i(h_i-h_{i-1})\).
Multiplying the quotient volumes and summing by parts gives
\[
 \log\operatorname{vol}G_A
 \ge\sum_i\lambda_i(h_i-h_{i-1})
 \ge\sum_i\lambda_i(\rho_i-\rho_{i-1}).
\]
Indeed each interior cumulative rank has coefficient \(\lambda_i-\lambda_{i+1}<0\).
This gives the upper bound for \(D_k\).

For the opposite bound we construct a basis of \(\Gamma_k\) adapted to the filtration.
In each semistable graded lattice of slope \(\lambda_i\), choose a shortest nonzero vector, pass to the orthogonal quotient by its span and repeat.
Each shortest vector is primitive, so successive lifts form a basis.
At every step the quotient is the quotient of the original graded lattice by a primitive sublattice.
Its slope is at most \(\lambda_i\), by subtracting the semistability bound for the kernel from the full log volume.
A lattice of rank \(u\) and slope at most \(\lambda_i\) has a nonzero vector of length at most \(\sqrt u\,e^{\lambda_i}\).
Indeed a cube of side \(e^{\lambda_i}+\varepsilon\) in orthonormal coordinates has volume greater than the covolume, so two points agree modulo the lattice by integration over a fundamental domain.
Take their difference and let \(\varepsilon\downarrow0\), using discreteness as in the [cube argument](Yin_C_G0926_v1.md#ranks).

Lift the bases through the filtration in order, preserving all earlier blocks.
The Gram–Schmidt lengths in block \(i\) are the lengths in the successive orthogonal quotients just used, hence at most \(\sqrt n\,e^{\lambda_i}\).
For each lifted vector subtract integral multiples of the preceding vectors in reverse order to reduce the coefficients along their Gram–Schmidt vectors to absolute value at most \(1/2\).
This does not change the Gram–Schmidt vectors or the filtration spanned by the basis.
All preceding lengths are also at most \(\sqrt n\,e^{\lambda_i}\), so the reduced vector has squared length at most \(n(1+(n-1)/4)e^{2\lambda_i}\le n^2e^{2\lambda_i}\).

Read the basis in this order, keeping a vector precisely when its image in \(B/pB\) increases the span of the images already kept.
The cumulative counts are \(\rho_i\), since each block prefix is a basis of \(\Gamma_k\cap W_i\).
Write the \(d\) retained columns as \(\left(\begin{smallmatrix}X\\Y\end{smallmatrix}\right)\) in lattice coordinates.
Both \(X\) and \(Y\) are invertible modulo \(p\) because both projections on the graph of \(\sigma\bmod p\) are isomorphisms.
Thus \(A=YX^{-1}\) is rational, invertible over \(\mathbb Z_p\) and congruent to \(\sigma\bmod p^k\).
The retained lattice has rank \(d\) and its saturation in \(B\) is \(G_A\).
In particular its first projection \(X\mathbb Z^d\) in the chosen coordinates lies in \(D_A\), with no assumption that \([L:D_A]=1\).
Bounding the volume before saturation by the product of lengths gives
\[
 dH_g(A)\le d\log n+\sum_i\lambda_i(\rho_i-\rho_{i-1})
          =d\log n+dk\ell/2-F_k .
\]
This completes (4).

<a id="extremes"></a>
## The fixed vector and the trace difference

The vector \((1,1)\) lies in every \(\Gamma_k\).
The functional \(f(x,y)=\operatorname{Tr}_{K/\mathbb Q}(y-x)\) takes values in \(p^k\mathbb Z\) there.
In fact the scalar extension of the trace to \(\mathbb Q_p\) is the trace of multiplication, which \(\sigma\) preserves by conjugating the multiplication operators.
The trace of an element of \(L_p\) lies in \(\mathbb Z_p\), and \(\mathbb Z\cap p^k\mathbb Z_p=p^k\mathbb Z\).
The norm of the vector and the dual norm of the functional satisfy
\[
 \|(1,1)\|=\sqrt{2d}\,\Delta^{-1/(2d)},\qquad
 \|f\|_*=\sqrt{2d}\,\Delta^{1/(2d)}.
\]
Indeed the trace is the sum of the embedding coordinates and its representing vector before rescaling is the vector with all entries one.
The rank-one lattice generated by \((1,1)\) gives \(s_{k,1}\le\log\|(1,1)\|\).
The rank-one quotient by the kernel of \(f\) has length at least \(p^k/\|f\|_*\) since its nonzero values have absolute value at least \(p^k\).
Its log length is at most \(s_{k,n}\) by the [primitive quotient bound](Yin_C_G0926_v1.md#filtration).
Thus \(s_{k,n}-s_{k,1}\ge k\ell-\log(2d)\).
With \(x_+=\max(x,0)\), the two extreme coordinates of \(b_k\) give
\[
                     V_k\ge\tfrac12(k\ell-\log(2d))_+^2.            \tag{5}
\]

On each copy of \(L\) the [irreducible slope bound](Yin_C_G0926_v1.md#statement) for \(T\) gives a spread at most \(\mu\), and the mean is zero.
Every rank-\(u\) sublattice of \(B\) therefore has log volume at least \(-u\mu\).
Indeed one may split off the kernel of the first projection and bound the projected volume by contraction, using the lower bound on each copy.
By duality the same holds for \(B^*\), since the individual quotient slopes are at most \(\mu\).
The inclusions \(p^mB\subseteq\Gamma_m\subseteq B\) give \(\Gamma_m^*\subseteq p^{-m}B^*\) and hence \(-\mu\le s_{m,i}\le m\ell+\mu\) for all \(i\).
For the upper bound one can dualize the last graded quotient to obtain a sublattice of \(\Gamma_m^*\) of slope \(-s_{m,n}\).
Consequently for every integer \(m\ge0\),
\[
                       V_m\le\tfrac d2(m\ell+2\mu)^2.              \tag{6}
\]

<a id="window"></a>
## The interval of permitted precisions

For arbitrary integers \(0\le m<N\), write \(c=\log(2d)\).
Sum (3) from \(m+1\) through \(N\) and use (4) to get
\[
 \sum_{m<k\le N}D_k\ge
             \frac{V_N-V_m}{2d\ell}-(N-m)c .
\]
This holds also with each \(D_k\) replaced by the actual saving of the graph constructed at that \(k\).
The maximum of the relative savings bounds their average weighted by \(k\ell\).
Using (5) and (6) gives
\[
 \boxed{\displaystyle
 \max_{m<k\le N}\frac{D_k}{k\ell}\ \ge\
 \frac{(N\ell-c)_+^2-d(m\ell+2\mu)^2-4d\ell(N-m)c}
      {2d\ell^2\big(N(N+1)-m(m+1)\big)} .}                          \tag{7}
\]
The right side guarantees a strict saving when its numerator is positive.
There is no assertion of positivity for every interval.

For \(m=d^2,\ N=d^3\) and \(\mu\le M_0\), division of the numerator by \(d^6\ell^2\) gives \(1-1/d+O_{p,M_0}(\log(2d)/d^2)\).
The denominator divided by \(2d^7\ell^2\) tends to one with error \(O(d^{-2})\).
This proves (1) for one of the constructed graphs.
For \(m=0,\ N=d^2\) the unweighted average instead gives, at some \(1\le k\le d^2\),
\[
 \frac{k\ell}{2}-H_g(A)
 \ge \frac{(d^2\ell-c)_+^2-4d\mu^2}{4d^3\ell}-c
 \ge \frac{d\ell}{4}-O_{p,M_0}(\log(2d)).
\]
These two choices can use different precisions.
Neither one specifies the saving at an individual endpoint.

<a id="salem"></a>
## A counterexample on growing Salem orders

For each integer \(h\ge1\) put
\[
 P_h(Z)=\frac{Z^{60h+2}(Z^3-Z-1)-(1-Z^2-Z^3)}{Z^5-1}.
\]
The [Salem minimum calculation](Yin_C_G0345_v286.md#statement) gives irreducibility, degree \(d=60h\) and a unique exterior root \(\beta_h>1\) increasing to the real root \(\theta>1\) of \(Z^3-Z-1\).
Every positive power of \(\beta_h\) retains full degree.
Indeed any collision of two powered conjugates can be transported by a Galois automorphism to one involving \(\beta_h\), impossible by the strict inequality between its modulus and every other root modulus.
The [small-prime calculation](Yin_C_G0345_v287.md#small-primes) gives squarefree reduction at both two and three for every \(h\).
For either fixed prime the total measure \(\mu_h=\log\beta_h<\log\theta<\log2\) satisfies
\[
 \frac{p(p+1)\mu_h}{d}<\frac15\log2<\frac74\log p-\log2.
\]
Thus these are exactly the [growing controls in the precision bound](Yin_C_G0926_v2.md#salem).

For each sufficiently large \(h\), choose \(k\) by (1) on \(\mathbb Z[\beta_h]\).
Then \(k>d^2\) and the saving exceeds \((1-C/d)d\log p/2\), which tends to infinity.
This contradicts any lower bound \(\tfrac12\log q-C'(1+\mu_h)\) with \(C'\) independent of \(h,k,A\), even allowing dependence on the fixed prime.
The same conclusion holds for the [cost \(h(A)/d\)](Yin_C_G0926_v2.md#statement), since it is at most \(H_g(A)\).
The construction is consistent with the earlier coefficient \(1/32\).
The total measures converge to \(\log\theta>0\).

<a id="instability"></a>
## A necessary bound at the smaller powers

For each \(k\ge1\), put \(S=T^a\oplus T^{pa}\).
It preserves \(\Gamma_k\) by the power congruence in the statement and is unimodular.
The two powers have degree \(d\) by the [local power bases](Yin_C_G0926_v2.md#local).
Their distinct total measures \(a\mu\) and \(pa\mu\) give distinct irreducible characteristic polynomials.
Consequently polynomial expressions in \(S\) over \(\mathbb Q\) give both coordinate projections by Bézout's identity, and the only proper nonzero invariant rational spaces are the two summands.
Their intersections with \(\Gamma_k\) are \(p^kL\) on their respective axes by invertibility of \(\sigma\).
Both have slope \(k\ell\), whereas a proper vertex has slope from the origin strictly below the mean \(k\ell/2\).

Thus each crossing rank \(u_r=\dim((W_{k,r}+SW_{k,r})/W_{k,r})\) is positive.
The [simultaneous expansion inequality](Yin_C_G0926_v1.md#crossings) gives \(\sum_r g_{k,r}u_r\le E(S)\), with the sum over proper vertices.
By [normality and the singular value formula](Yin_C_G0926_v1.md#statement), \(E(S)=a\mu+pa\mu=(p+1)a\mu\).
Because \(\rho_k(W_{k,r})\le\min(r,d)\), one has \(\rho_k(W_{k,r})-r/2\le d/2\).
It follows that
\[
             \boxed{\displaystyle
                   \frac{F_k}{d}\le\frac{p+1}{2}p^{k-1}\mu .}       \tag{16}
\]
This comparison uses the ranks on the same lattice before any choice of graph basis, so the loss \(\log(2d)\) in (4) does not enter (16).

On any sequence with fixed \(p\), squarefree reduction and \(\mu\to0^+\), choose \(a=p^{k-1}\le\mu^{-1/2}<pa\).
Then (16) gives \(F_k/d\le(p+1)\sqrt\mu/2\).
A positive lower bound independent of the input on a subsequence would contradict this estimate.
More generally any lower bound strictly greater than the right side of (16) at an allowed precision would suffice.
At first entry into \(a\mu\in[u,pu)\) for fixed \(u>0\) the [graph comparison](Yin_C_G0926_v1.md#graph) itself bounds the saving by \((p+1)a\mu/2\).
In both regimes \(k\ell=O_{p,u}(1+\log(1/\mu))\), while the [discriminant estimate](Yin_C_G0219_v10.md#bound) gives \(\log d\gg(\log(1/\mu))^2\) since \(\Delta\ge1\).
Thus (5) gives only zero at these precisions.

The [degree-preserving reduction](Yin_C_G0911_v1.md#digits) would supply a shrinking reciprocal sequence if the [unrestricted gap](../tasks/Yin_T_G0002_v1.md#contract) failed.
To use (16) for that question one would need a contradictory rank estimate on a subsequence of every such sequence, with squarefree reduction at an available prime and the stated control of \(p,a,\mu\), or a separate treatment of the remaining inputs.
Neither the required rank estimate nor this prime coverage follows here.
In particular the [powered-order graph test](Yin_C_G0926_v1.md#powers) also allows repeated reduction, whereas the fixed Frobenius automorphism used for this nested family requires the squarefree hypothesis.

<a id="scope"></a>
## Provenance and scope

This candidate is a project deduction for Yin's [Lehmer Task](../tasks/Yin_T_G0001_v1.md#contract), proposed and developed by the research delegate at 2026-12-12T18:32 UTC for the [question on the coefficient one half](../strategies/Yin_S_G0016.md#threshold).
The slope convention and the filtration follow [Grayson, Gra84, §1, pp. 605–610](../audits/literature/Gra84/Yin_U001.md#gra84-u001) through the cited lattice arguments.
The new comparison uses reduction modulo \(pB\) at successive precisions to pass from the fixed vector and trace functional to rational graphs on the original order.
The finite interval yields an unbounded additive saving and leaves the behavior of a fixed fractional saving under joint growth of degree and precision open.

## Assessment history

### Decision finite-frobenius-saving

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:59 |
| status | proved |
| reason | The changes in reduction ranks bound the growth of the slope variance. A fixed rational vector and the trace difference force this variance to grow at high precision, and an adapted basis realizes a saving with the full graph index included. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Saving](#statement) | Fixed prime, bounded original measure and the indicated metric at an explicitly bounded precision. Counterexample to a bounded additive loss. Smaller powers at a prime of squarefree reduction. |
| argument | [Filtration](#filtration) | Rank differences and summation at all cuts. |
| argument | [Graphs](#graphs) | Lower and upper volume bounds, primitive reduction, adapted basis and saturation. |
| argument | [Extreme slopes](#extremes) | Covolumes, invariant scalar, trace functional and variance bounds. |
| argument | [Window](#window) | Summation and both choices of the precision interval. |
| argument | [Salem example](#salem) | Verification on the original Salem orders at the two selected primes. |
| argument | [Instability criterion](#instability) | Crossing ranks, threshold comparison and missing prime coverage. |
| dependency | [Local lift](Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | Compatible Frobenius on the original order at every precision. |
| dependency | [Filtration](Yin_C_G0926_v1.md#filtration) | Canonical polygon, volume and simultaneous expansion inequalities. |
| dependency | [Salem inputs](Yin_C_G0345_v286.md#statement) | Irreducibility and measure. |
| dependency | [Reduction](Yin_C_G0345_v287.md#small-primes) | Both small primes. |
| dependency | [Discriminant bound](Yin_C_G0219_v10.md#bound) | Separation of the two regimes of precision. |
| review | [Independent review](../audits/reviews/Yin_R_G1495_v1.md#finding) | Full derivation, quantifiers and controls. |

## Current assessment

[Selected decision](#decision-finite-frobenius-saving)
