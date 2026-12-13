---
author: Yin
---

# Dyadic errors, rational slice rank and the cost of triangle wires

<a id="statement"></a>
## The diagonal test

The [trace packet](Yin_C_G0928_v7.md#packet) uses an odd Hankel determinant to obtain a diagonal on three sites modulo a power of two.
Its [nonsingular controls](../computations/programs/Yin_J_G0205/readme.md#results) leave a large Euclidean error.
Here we allow arbitrary choices of both errors.
We ask how cheaply the remaining tensor can be represented by sums of restrictions of products of two-site wires, allowing a different choice of wires in every summand and allowing tensor powers.

This project deduction was developed by the S13 research delegate for Yin on 2026-12-13 UTC.
The [matrix test for different places](Yin_C_G0928_v1.md#statement) motivates keeping track of every cut.
The new issue here is that a sum may use a different small cut in every term.
The argument uses a contraction that kills one set of slices to prescribed dyadic precision and measures the rank left by the two other sets.
The [external sources and limits](#scope) distinguish the spectral interpretation from the arithmetic estimates.

<a id="data"></a>
**Definition.**
Use binary logarithms and the specified coordinate bases at the three vertices of a unit equilateral triangle.
For positive integers \(K,q\) and an integer \(b\ge0\), suppose
\[
 Y=\sum_{i=1}^{K} e_i\otimes e_i\otimes e_i=Z+G+L,\qquad
 2^b Z\in\mathbb Z^{K\times K\times K},\qquad
 G\in 2^q\mathbb Z^{K\times K\times K}.
\]
Thus \(L\) is dyadic as well.
Put
\[
 h=q+b,\quad \rho=\|L\|_F/\sqrt K,\quad
 \alpha=\log_2(1+3\rho),\quad\beta=b/h,\quad s=\alpha+\beta .
\]
The Frobenius norm is the square root of the sum of squared absolute entries, so \(\|Y\|_F=\sqrt K\).
The full number of entries is \(K^3\).

For a tensor \(T\) in \(V_1\otimes V_2\otimes V_3\) over a field \(F\), its slice rank \({\rm sr}_F(T)\) is the minimum of \(r_1+r_2+r_3\) over \(F\)-subspaces \(U_i\subset V_i\) of dimensions \(r_i\) with
\[
 T\in U_1\otimes V_2\otimes V_3+
       V_1\otimes U_2\otimes V_3+
       V_1\otimes V_2\otimes U_3 .                                    \tag{1}
\]
Expanding along bases of the \(U_i\) gives the equivalent minimum number of summands each factoring across some singleton cut, as in [Der22, preprint Definition 1.2](https://arxiv.org/pdf/2002.08435v1#page=2).
Write \(r={\rm sr}_{\mathbb Q}(Z)\), so \(r\le K\) by using the entire first space.

**Conclusions.**

1. If \(s<1\), every flattening of \(Z\) separating one vertex from the other two has rank at least \((1-s)K\).
2. If \(s<1/3\), then \(r>K/128\).
   Along any sequence with \(s\to0\),
   \[
                    \liminf r/K\ \ge\ 1-\exp(-1).                     \tag{2}
   \]
   In particular the two-interval argument alone gives \(5/9\).
3. For every \(N\ge1\) and every [wire representation](#wires) of \(Z^{\otimes N}\), grouped at the three sites, the quantity \(B_N\) defined there satisfies \(B_N\ge 2r/3\).
   No sequence with \(K\to\infty\), \(s<1\) and such representations, with \(N\) arbitrary at each step, can satisfy
   \[
       (1-s)\tfrac32\log_2(K/B_N)>
                  3s\log_2 K+\tfrac32\log_2 3 .                       \tag{3}
   \]
   The strict comparison (3) tests the upper bound obtained by paying for those representations.
   No lower bound on the planar functional itself is inferred from this restriction on upper bounds.

<a id="cuts"></a>
## Divisibility of minors and the three cuts

Suppose a dyadic matrix \(A\) is a sum \(D+E\) of rational matrices with
\[
 {\rm rank}(D)\le u,\qquad
 2^bD\in R^{m\times n},\qquad E\in2^q R^{m\times n},
 \qquad R=\mathbb Z_{(2)}=\{a/c:a,c\in\mathbb Z,\ c\text{ odd}\}.
\]
A minor of order \(k\) expands by columns into terms with at most \(u\) columns from \(D\), since all terms with more such columns vanish by linear dependence.
Each surviving term has 2-adic valuation at least \(qk-hu\).
The minor itself is dyadic, so it belongs to \(2^{qk-hu}\mathbb Z\), even when this exponent is negative.
If \(k={\rm rank}(A)>0\), choose a nonzero such minor.
Orthogonally projecting successive columns off the preceding ones bounds its absolute determinant by the product of their lengths, at most \((\|A\|_F/\sqrt{k})^k\) by arithmetic and geometric means.
Thus
\[
                qk-hu\le \frac{k}{2}\log_2(\|A\|_F^2/k).              \tag{4}
\]
For \(k=0\) take the right side to be zero.
An odd denominator in the minor would invalidate this conversion from divisibility to an absolute lower bound.

On a fixed singleton cut keep only the \(K\) columns where the other indices coincide.
The resulting matrix for \(Y-L\) is \(A=I-L'\) with \(\|L'\|_F\le\rho\sqrt K\).
On \(\ker A\) the matrix \(L'\) is the identity, so \(K-k\le\|L'\|_F^2\le\rho^2K\).
Also \(\|A\|_F\le (1+\rho)\sqrt K\) by the triangle inequality.
Apply (4) with \(u\) equal to the rank of the corresponding flattening of \(Z\).
For \(s<1\) we have \(\rho<1/3\), and
\[
 \log_2(\|A\|_F/\sqrt{k})\le
 \delta=\tfrac12\log_2\!\frac{1+\rho}{1-\rho}\le\tfrac32\rho .
\]
The last bound is the chord bound for the convex function \(\delta\) from zero to \(1/3\).
The concave function \(\alpha\) on the same interval satisfies \(\alpha\ge3\rho\).
As \(q\ge1\), we have \(\rho^2+\delta/q\le3\rho\le\alpha\).
Rearranging (4) and using \(q/h=1-\beta\) now yields
\[
 \frac uK\ge(1-\beta)(1-\rho^2)(1-\delta/q)
 \ge(1-\beta)(1-\alpha)\ge1-s.
\]
This proves the first assertion for each cut, including the case \(\rho=0\).
For example any rank-two exterior approximation as in [C928 v7, (2)](Yin_C_G0928_v7.md#packet) must have \(s\ge1-2/K\).

<a id="integral"></a>
## Rational slice spaces at the prime two

Fix a minimizing triple in (1) for \(Z\) over \(\mathbb Q\).
Each \(U_i\) has a basis extending to a basis of \(R^K\) in the sense that its \(R\)-span is \(U_i\cap R^K\) and its basis matrix can be completed in \({\rm GL}_K(R)\).
Indeed, in any rational basis matrix of full column rank choose a nonsingular maximal square row submatrix of least 2-adic determinant valuation.
Multiply on the right by its inverse.
The selected rows become an identity and each remaining entry belongs to \(R\) by the minor ratios.
Completing by standard coordinate columns on the other rows gives determinant \(\pm1\), up to row order.
For zero dimension use the standard basis as the completion.

Denote these basis matrices by \(P_i\) and the first \(r_3\) columns of \(P_3\) by \(W\).
In adapted bases \(2^b Z\) has entries in \(R\).
Every entry with all three indices outside the respective initial \(r_i\) vanishes by (1).
Assign each other entry to one of the eligible sites.
Returning to the given bases expresses \(2^b Z\) as a sum of the three types in (1) with all coefficients in \(R\).
This choice avoids assuming that an arbitrary rational slice decomposition has integral coefficients.

For \(v\in\mathbb Z^K\) satisfying \(W^\top v\equiv0\bmod 2^h R\), contract the last site and set
\[
 A(v)=(Y-L)(v)={\rm diag}(v)-L(v)=Z(v)+G(v).
\]
The third group from \(2^b Z\) contributes entries in \(2^h R\) before division by \(2^b\).
The first group after contraction has column space in \(U_1\) and the second has row space in \(U_2\).
Consequently (4) applies to \(A(v)\) with \(u=r_1+r_2\).
The matrix is dyadic in the original bases, and no Euclidean bound on \(P_i\) has been used.

If \(b=0\), \(L\) is integral and has at most \(\rho^2K\) nonzero entries.
Delete every first coordinate occurring in this support and restrict all three sites to the remaining common indices.
Modulo two, the restriction of \(Z\) is a diagonal with at least \((1-\rho^2)K\) states.
Its slice rank over \(\mathbb F_2\) is at most \(r\) by the integral decomposition.
For a diagonal with \(m\) states take any cover (1) with dimensions \(u_1,u_2,u_3\).
Annihilate its third covering space by a vector with at least \(m-u_3\) nonzero coordinates.
Such a vector exists by setting all free variables of the homogeneous system to one.
The resulting matrix has rank at least \(m-u_3\) and at most \(u_1+u_2\).
Thus \(u_1+u_2+u_3\ge m\), including the empty restriction.
This is the three-site case of [Tao's diagonal lemma](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/), Lemma 1, (2), 18 May 2016.
We obtain
\[
                     b=0\quad\Longrightarrow\quad r\ge(1-\rho^2)K.   \tag{5}
\]

<a id="contraction"></a>
## Contracting one site with a difference of conditional samples

We now allow \(b\) and \(q\) to grow.
Write
\[
 a=(r_1+r_2)/K,\qquad c=r_3/K.
\]
Use Shannon entropy \(H\) in bits.
Take \(X\) uniform on \(\{0,\ldots,2^q-1\}^K\) and reveal
\[
             S=W^\top X\bmod 2^h R .
\]
Reduction of odd denominators modulo \(2^h\) identifies \(R/2^hR\) with \(\mathbb Z/2^h\mathbb Z\), so \(H(S)\le hr_3\).
For \(1\le j\le q\), put \(M=2^j\) and reveal also the higher bits \(D_j=\lfloor X/M\rfloor\) coordinatewise.
Conditional on \(\mathcal C_j=(S,D_j)\), draw \(X'\) independently with the conditional law of \(X\).
Set \(v=X-X'\), \(k={\rm rank}(A(v))\) and \(x_j=\mathbb E k/K\).
All expectations include the choice of \(\mathcal C_j\).
This construction gives both \(W^\top v\equiv0\bmod 2^h R\) and \(|v_i|<M\).

For any fixed linear map \(T\) on the last coordinate space into a Euclidean space, let \(T(v)\) denote its value and \(\|T\|_F\) the Euclidean norm of its matrix entries.
Conditional independence and orthogonal projection onto functions of the revealed variables give
\[
 \begin{aligned}
 \mathbb E\|T(v)\|^2
 &=2\mathbb E\|T(X)-\mathbb E(T(X)\mid\mathcal C_j)\|^2\\
 &\le2\mathbb E\|T(X)-\mathbb E(T(X)\mid D_j)\|^2
 =\frac{M^2-1}{6}\|T\|_F^2 .
 \end{aligned}                                                       \tag{6}
\]
The last equality uses independence and variance \((M^2-1)/12\) of each low coordinate given just \(D_j\).
It does not require independence of those coordinates after revealing \(S\).
Apply (6) to contraction of \(L\) and of \(Y-L\).
The resulting bounds are
\[
 \mathbb E\|L(v)\|_F^2\le M^2K\rho^2/6,\qquad
 \mathbb E\|A(v)\|_F^2\le M^2 K C_\rho,\qquad
 C_\rho=(1+\rho)^2/6.
\]
Suppose \(\mathbb E k>0\).
Average (4) using the original probabilities, and weight the logarithm on its right by \(k/\mathbb E k\).
Concavity of the logarithm bounds \(\mathbb E[k\log_2(\|A(v)\|_F^2/k)]\) from above by
\((\mathbb E k)\log_2(\mathbb E\|A(v)\|_F^2/\mathbb E k)\).
Consequently
\[
             (q-j)x_j\le ha+\tfrac{x_j}{2}\log_2(C_\rho/x_j),          \tag{7}
\]
where the last term is set to zero at \(x_j=0\), in which case (7) holds directly.

For \(0<\tau\le1\) let \(p_j(\tau)=K^{-1}\sum_i\Pr(|v_i|\ge \tau M)\).
We will use
\[
                 p_j(\tau)\le x_j+\frac{\rho^2}{6\tau^2}.            \tag{8}
\]
Indeed let \(I\) be the random set of the coordinates counted on the left.
The coordinate subspace supported on \(I\) intersects \(\ker A(v)\) in dimension at least \((|I|-k)_+\).
On this intersection \(L(v)\) equals \({\rm diag}(v)\), so \(\|L(v)u\|_2\ge\tau M\|u\|_2\) for each vector \(u\) there.
Summing squared norms on an orthonormal basis of the intersection gives \(\|L(v)\|_F^2\ge (|I|-k)_+\tau^2 M^2\).
Averaging and applying (6) gives (8).
In particular no estimate replaces \(k\) by the full number of large coordinates without accounting for the Euclidean residual.

<a id="uniform"></a>
## A uniform finite bound for \(s<1/3\)

Here \(\rho<(2^{1/3}-1)/3<87/1000\) and \(h<3q/2\).
The case \(b=0\) follows from (5).
Otherwise \(q\ge3\).
Suppose \(r\le K/128\) and let \(J_0=\lfloor q/2\rfloor\).
Write \(F_j\) for the vector of the bits at position \(j-1\), counting the lowest position as zero.
Conditioning on \(D_{J_0}\) leaves \(J_0 K\) independent fair bits and \(S\) can remove at most \(hr_3\) bits of entropy.
The chain rule in descending order gives
\[
 \sum_{j=1}^{J_0} H(F_j\mid\mathcal C_j)
       \ge J_0K-hr_3 .
\]
In particular some \(j\le J_0\) has entropy deficit \(K-H(F_j\mid\mathcal C_j)\le(9/2)r_3\), since \(J_0\ge q/3\).

For this \(j\), let \(p_i\) be the conditional probability of a one in coordinate \(i\) of \(F_j\).
The binary entropy \(H_2\) satisfies \(1-H_2(p)\ge2(p-1/2)^2/\ln 2\) by the second derivative on \((0,1)\) and continuity at the endpoints.
By subadditivity of conditional entropy the expected proportion of different bits in the two samples is at least
\[
 \frac1K\sum_i\mathbb E\,2p_i(1-p_i)
 \ge \tfrac12-\frac{\ln2}{K}\big(K-H(F_j\mid\mathcal C_j)\big)
 \ge \tfrac12-\frac{9\ln2}{256}.
\]
Different bits and \(|v_i|<M/8\) require \(X_i\bmod M\) to lie within distance strictly less than \(M/8\) of the separating threshold \(M/2\).
This event with different bits is impossible for \(M\le8\), and for larger powers of two its unconditional probability is at most \(1/4\) by uniformity of \(X_i\bmod M\).
Thus (8) gives
\[
                  x_j\ge\tfrac14-\frac{9\ln2}{256}-\frac{64\rho^2}{6}
                             >\tfrac18 .
\]
Since \(C_\rho<1/4\), the logarithm in (7) is less than one.
It follows that
\[
      a\ge \frac{(q/2-1/2)x_j}{h}\ge \frac{x_j}{6}>\frac1{48},
\]
contradicting \(a\le r/K\le1/128\).
This proves the finite bound.

<a id="vanishing"></a>
## Vanishing errors and several intervals of bits

Assume \(s\to0\), equivalently \(\rho\to0\) and \(b/q\to0\).
On indices with \(b=0\), (5) suffices.
On the remaining indices \(q\to\infty\), since \(b\) is a positive integer.
Choose integers \(B\to\infty\) with \(B=o(q)\) and \(2^B\rho\to0\).
For instance take the integer part of the minimum of \(\sqrt q\) and \(\tfrac12\log_2(1/\rho)\), using \(+\infty\) for the latter when \(\rho=0\).

For \(B\le j\le q\), let \(F_{j,B}=\lfloor X/2^{j-B}\rfloor-2^B D_j\) be the vector of the next \(B\) bits below \(D_j\), regarded as integers from zero to \(2^B-1\) in each coordinate.
Use the same conditional samples as in (6).
Given \(\mathcal C_j\), the second block \(F'_{j,B}\) is independent of \(F_{j,B}\).
If \(|v_i|<M2^{-B}\), the two block values in coordinate \(i\) differ by at most one, since they are floors after division by \(M2^{-B}\) and the higher bits agree.
Given the second block, one bit per coordinate specifies whether the distance test fails, and the first block coordinate then has at most three possibilities on success and at most \(2^B\) on failure.
By the entropy chain rule and (8),
\[
 \begin{aligned}
 H(F_{j,B}\mid\mathcal C_j)
  &=H(F_{j,B}\mid\mathcal C_j,F'_{j,B})\\
  &\le K\big(1+\log_2 3+B p_j(2^{-B})\big)\\
  &\le KB\left(x_j+\frac{2^{2B}\rho^2}{6}
                             +\frac{1+\log_2 3}{B}\right).            \tag{9}
 \end{aligned}
\]
The overhead \(1+\log_2 3\) in this estimate is paid just once per block per coordinate.

Fix \(0=t_0<t_1<\cdots<t_n<1\), independently of the sequence.
For \(j\le t_iq\), (7) implies \(x_j\le a/(1-t_i)+o(1)\) uniformly, because \(h/q\to1\), \(a\le1\) and the term \(x\log_2(C_\rho/x)\) is bounded above on \(0\le x\le1\).
Let \(J_i=\lfloor t_iq\rfloor\).
Use the chain rule from the highest bit below \(J_n\) downwards, starting with \(S,D_{J_n}\) revealed.
Split the positions from \(J_{i-1}\) through \(J_i-1\) into descending blocks of length \(B\), with fewer than \(B\) leftover bits per coordinate in each interval.
When each full block is reached, the already revealed data give exactly \(\mathcal C_j\) for the top endpoint \(j\) of that block.
The total conditional entropy is at least \(KJ_n-hr_3\).
Its upper bound from (9), counting leftover bits at full cost, gives after division by \(qK\)
\[
      t_n-c\le a\sum_{i=1}^{n}\frac{t_i-t_{i-1}}{1-t_i}+o(1).
\]
Here \(h c/q=c+o(1)\), the lost fraction from incomplete blocks is at most \(nB/q\), and both error terms in the last line of (9) vanish.
Take \(t_i=1-(n/(n+1))^i\), so every ratio in the sum is \(1/n\).
We obtain
\[
           \liminf r/K=\liminf(a+c)\ge 1-(n/(n+1))^n .
\]
For \(n=2\) the endpoints are \(1/3,5/9\).
Letting \(n\) tend to infinity after taking the lower limit proves (2).
No bound on the growth of \(q\) relative to \(K\) has been imposed.

<a id="powers"></a>
## Passing from rational slices to complex tensor powers

We need the bound
\[
 {\rm sr}_{\mathbb C}(Z^{\otimes N})^{1/N}
       \ge \tfrac23\,{\rm sr}_{\mathbb Q}(Z) \qquad(N\ge1),            \tag{10}
\]
where the \(N\) legs belonging to any one site are grouped together.
This follows from the results of Derksen cited [below](#scope).
We give a direct argument for (10) so the constant and the change of field can be checked here.
The case \(Z=0\) is immediate.

<a id="weights"></a>
### Weighted bases and descent

**Definition.**
For \(Z\ne0\) consider triples of complex bases with a weight in \([0,1]\) on each basis vector.
Require the sum of the three weights at every nonzero coordinate of \(Z\) to be at least one.
Let \(f\) be the minimum total weight over the three bases subject to this requirement.
A minimum exists since there are finitely many possible supports in fixed dimensions and for each realized support the feasible weights form a nonempty compact set.
In particular \(f\ge1\).
This is the support covering problem used in [Der22, preprint Section 4](https://arxiv.org/pdf/2002.08435v1#page=15), in the three-site setting.

For each space, the spans of vectors of weight at least \(t\), for all real \(t\), give a decreasing family of subspaces with finitely many jumps.
The support condition depends only on these three weighted flags.
Indeed \(Z\) must belong to the sum of products of three such subspaces whose thresholds add to at least one.
Expanding in any bases adapted to the flags gives the converse.

Among all minimizers choose one minimizing the sum of squares of all the weights.
Existence follows by the same compactness argument.
The triple of weighted flags for this second minimum is unique.
To see this, any two flags in one space admit a common adapted basis.
List the two chains in increasing order as \(E_i,F_j\), starting with zero.
In each \(E_i\cap F_j\) choose a complement to
\((E_{i-1}\cap F_j)+(E_i\cap F_{j-1})\) for \(i,j>0\).
Induction on \(i+j\) shows that the complements up to \((i,j)\) in both indices sum directly to \(E_i\cap F_j\), because the two preceding spaces intersect in \(E_{i-1}\cap F_{j-1}\).
Bases of these complements therefore work simultaneously.
In such common bases at all sites, both weight lists cover the same support.
Their midpoint also covers it and has the same total weight.
Strict convexity of the sum of squares forces the lists to coincide, proving uniqueness of the flags.

Every automorphism of \(\mathbb C\) fixing \(\mathbb Q\) carries an adapted basis to another one with the same support for the rational tensor \(Z\).
Keep the weights as real labels on the transformed vectors.
Uniqueness therefore fixes every flag subspace under all these automorphisms.
Their common fixed field is \(\mathbb Q\).
Indeed an algebraic number outside \(\mathbb Q\) can be sent to a different conjugate, extending first to the algebraic closure of \(\mathbb Q\) and fixing a transcendence basis over it.
A transcendental number can be included in such a basis and sent to itself plus one, fixing the other basis elements.
In both cases the resulting isomorphism extends to the algebraic closures by extending partial embeddings one algebraic element at a time using a maximal extension.
The image is algebraically closed and the target algebraic over it, hence the extension is onto.
Now the unique reduced row echelon description of each subspace is fixed entrywise and hence rational.
Choose rational bases adapted to the chains, so the weights of total \(f\) are available over \(\mathbb Q\).

For rounding, let \(t\) be uniform in \([0,1/3]\) and take a uniformly random permutation of
\((t,t+1/3,2/3-2t)\) as the three site thresholds.
They sum to one and each is uniform on \([0,2/3]\), by combining the two half-interval densities with the full-interval density.
Select every basis vector whose weight is at least the threshold at its site.
Every support triple has a selected vector and the expected number selected is at most \(3f/2\), since a weight \(w\) is selected with probability \(\min(1,3w/2)\).
The selected spans give (1) over \(\mathbb Q\) for every choice, so \(r\le3f/2\).

<a id="scaling"></a>
### Euclidean scaling and all powers

Fix \(0<R_0<f\).
Among invertible complex contractions \(A_i\) at the three sites, minimize
\[
  \ln\|T\|_F^2-\frac1{R_0}\sum_i\ln|\det A_i|^2,\qquad
                   T=(A_1\otimes A_2\otimes A_3) Z .                 \tag{11}
\]
Here contraction means operator norm at most one.
We show that the minimum is attained with invertible matrices.
Along a sequence approaching a singular triple, write the singular values at all sites as \(\exp(-w_{ij})\), \(w_{ij}\ge0\), and set \(W_0=\sum_{i,j}w_{ij}\to\infty\).
Pass to a subsequence on which the right singular bases and all \(w_{ij}/W_0\) converge.
Some nonzero coordinate of \(Z\) in the limiting bases has sum of limiting normalized weights at most \(1/f\).
Otherwise dividing all normalized weights by the minimum support sum and truncating at one would give a feasible cover of total strictly below \(f\).
That coordinate stays bounded away from zero in the moving bases.
Orthogonality of the left singular bases then bounds (11) below by
\[
                  2W_0(1/R_0-1/f-o(1))+O(1)\longrightarrow+\infty .
\]
This subsequence argument excludes singular limits of minimizing sequences, and compactness of the closed operator balls gives the minimum.

At a minimum vary \(A_i\) by left multiplication by \(\exp(-t uu^*)\) for a unit vector \(u\) at that site and \(t\ge0\).
The right derivative of (11) is nonnegative.
Writing \(T_i\) for the matrix with that site as rows, this gives
\[
                   u^* T_iT_i^* u\le\|T\|_F^2/R_0 .
\]
Indeed the derivative of the logarithm of the squared norm is \(-2u^* T_i T_i^*u/\|T\|_F^2\) and the determinant term contributes \(2/R_0\).
Normalize \(T\) to norm one.
For its \(N\)-th tensor power the row Gram matrices are tensor powers up to coordinate ordering, so all their eigenvalues are at most \(R_0^{-N}\).

Consider a slice cover (1) of this normalized tensor power over \(\mathbb C\), with site projections \(\Pi_i\) onto the three covering subspaces.
Their extensions to the full tensor space act on different factors and commute.
The product of the three complementary projections kills the tensor by (1).
The projection onto the sum of the three ranges is bounded above by \(\sum_i\Pi_i\), as seen on simultaneous eigenvectors.
Thus the squared norm one is bounded by the sum of the three squared projected norms, each at most \({\rm rank}(\Pi_i)R_0^{-N}\) by the row Gram bounds.
The slice rank is consequently at least \(R_0^N\).
It is unchanged by the invertible local maps and the nonzero normalization.
Let \(R_0\uparrow f\) and use \(f\ge 2r/3\) to obtain (10).

<a id="wires"></a>
## The charge for a sum of wire products

**Definition.**
At the three fixed sites, a wire of size \(d\) between two vertices is \(\sum_{j=1}^d e_j\otimes e_j\) with a one-dimensional factor at the other vertex.
A restriction applies an independent complex linear map at each vertex after grouping all its legs.
Represent \(Z^{\otimes N}\) as a finite sum of restrictions of products of wires.
Write \(a_i,b_i,c_i\) for the products of wire sizes on the three edges in summand \(i\), with empty products equal to one, and put
\[
       B_N=\left(\sum_i(a_i b_i c_i)^{2/3}\right)^{1/N}.
\]
Single-site vector factors may be absorbed into the local maps.
All transport indices in the represented products are included.

The three cut ranks of summand \(i\) are bounded by \(a_i b_i,b_i c_i,c_i a_i\) in some order, since these are the dimensions at the vertices before restriction.
Its slice rank is at most the smallest such number by expanding in a basis on that cut, hence at most their geometric mean \((a_i b_i c_i)^{2/3}\).
Summing the slice decompositions and using (10) gives
\[
                    B_N\ge {\rm sr}_{\mathbb C}(Z^{\otimes N})^{1/N}
                             \ge 2r/3 .                               \tag{12}
\]
Grouping powers at each site and allowing the smallest cut to change between terms are both essential here.
For a single product the cut bounds also give \(B_N\ge(1-s)K\) when \(s<1\), since each flattening of the power has rank at least \(((1-s)K)^N\).

Under the [spectral axioms in Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001), a summand has multiplicative functional at most \((a_i b_i c_i)^{2/3}\).
Indeed each unit-length wire has logarithmic cost \(\log_2 d\) and the logarithmic functional equals \(3/2\) times the binary logarithm of the multiplicative functional.
The sum is a restriction of the direct sum via the local maps on disjoint coordinate blocks.
Additivity on that direct sum and multiplicativity on powers give the upper certificate \(\mathcal P_2(Z)\le\tfrac32\log_2 B_N\) for nonzero \(Z\).
Substituting this bound into the proposed strict comparison for \(D_Y=K^3\) gives exactly (3).

If \(s<1\), the cut bound ensures \(Z\ne0\), so \(B_N\ge1\).
Inequality (3) would require
\[
             \frac{B_N}{K}<3^{-1/(1-s)}K^{-2s/(1-s)} .                \tag{13}
\]
For \(s\ge1/3\) this contradicts \(B_N\ge1\).
For \(s<1/3\) it already rules out the single-product bound \(B_N/K\ge1-s\).
For sums, the uniform finite estimate and (12) give \(B_N/K>1/192\).
On any sequence satisfying (13) with \(K\to\infty\), this forces \(s\to0\), since every subsequence with \(s\) bounded below by a positive constant would have right side tending to zero.
Now (2) and (12) give
\[
              \liminf B_N/K\ge\tfrac23(1-\exp(-1))>\tfrac13,
\]
whereas (13) requires \(B_N/K<1/3\).
This proves the asserted obstruction uniformly in the chosen powers and representations.

<a id="scope"></a>
## Sources and limitations

The parameters and the proposed comparison come from the [S13 question](../strategies/Yin_S_G0013.md#next-step) and [Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001), Theorem 1.1 and Corollary 1.2, pp. 2–4 of the 9 December 2026 preprint.
The [diagonal cut calculation](#cuts) is a special case of the estimate in [Ope26j, Theorem 2.1, p. 6](../literature/pdf/Ope26j.pdf#page=6).
For \(r=K\) and \(\epsilon=\rho<1/3\), its logarithmic loss is \(\log_2(1+\rho/\sqrt{1-\rho^2})\le\delta\), since \(\sqrt{1-\rho^2}+\rho\le1+\rho\).
We include the direct argument to use the minor estimate (4) also on other matrices.
The strict inequality (3) describes the upper bound one would need for a contradiction.
Its infeasibility for the stated wire certificates follows from the arithmetic and linear algebra above, independently of the stability theorem.

For attribution of (10), the matching source is Harm Derksen, [Der22, *The G-stable rank for tensors*, arXiv:2002.08435v1](https://arxiv.org/pdf/2002.08435v1), with numbering for the preprint.
Theorem 2.5 on p. 7 gives invariance under field extension, Corollary 3.7 on p. 13 bounds the \(G\)-stable rank above by slice rank, Proposition 4.9 on p. 16 gives the reverse lower bound with factor \(2/d\) in tensor order \(d\), and Theorem 5.4 on p. 20 gives supermultiplicativity over \(\mathbb C\).
Here the fields are \(\mathbb Q\subset\mathbb C\), the tensor order is three and all the site weights in the \(G\)-stable rank are one.
Thus those statements together also imply (10) by passing the rational lower bound to \(\mathbb C\) before taking powers.
The factor \(3/2\) in the field comparison is also identified in Chen and Ye, [*Stability of ranks under field extensions*](https://arxiv.org/pdf/2409.04034v4#page=19), Discrete Analysis 2025:27, Remark 5.5, (22).
The delegate checked the cited statements and their parameters without auditing the entire source proofs.
The [weighted-basis argument](#weights) and [scaling argument](#scaling) above supply the required estimate directly.

The obstruction is specific to the literal unit diagonal in the stated bases, the dyadic lattice, the Euclidean normalization and the upper bounds charged in (12)–(13).
A smaller planar value established by some other argument, other targets with additional shared factors, and place-dependent decompositions require their own estimates.
Neither the finite calibration nor this obstruction resolves the [unrestricted Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision triangle-wire-cost

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:52 |
| status | proved |
| reason | The argument controls sums even when the most favorable cut changes from term to term. The rational slice estimate transfers to every grouped complex power. Together these bounds exclude the proposed strict inequality for the charged wire representations as K increases. They give no unconditional lower estimate on a general planar functional. The reference to (1.1) on p. 3 of Ope26j in R1677 identifies the comparison precisely. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Diagonal test](#statement) | All three conclusions for the literal diagonal, dyadic decomposition, stated norm, grouped powers and comparisons. |
| argument | [Data](#data) | Dyadic precision, errors, bases, ranks and total entry count. |
| argument | [Minors](#cuts) | Divisibility, real norm and each singleton cut. |
| argument | [Integral slices](#integral) | Bases and reduction at two. |
| argument | [Sampling](#contraction) | Conditional contraction, norm and rank with varying cut. |
| argument | [Finite case](#uniform) | Strict K/128 lower bound below the one-third threshold. |
| argument | [Intervals](#vanishing) | Two-interval and limiting constants. |
| argument | [Field change](#powers) | (10) for complex grouped powers. |
| argument | [Weighted flags](#weights) | Rational descent, normalization and rounding. |
| argument | [Scaling](#scaling) | Hermitian comparison and tensor powers. |
| argument | [Wires](#wires) | (12)–(13) and exclusion of (3) including varying powers. |
| support | [Attribution](#scope) | Ope26j for the proposed inequality and cut comparison, Derksen and Chen and Ye for the indicated rank statements. The proof here supplies the power estimate directly. |
| support | [Source conventions](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001) | Conditional planar interpretation only, no stability premise. |
| support | [J205 control values](../computations/programs/Yin_J_G0205/readme.md#results) | Motivation from the nonsingular tests only. |
| support | [J205 verifier](../computations/programs/Yin_J_G0205/verify.py) | Program at the R1677 digest, illustrative only. |
| support | [Additional attributions](../audits/reviews/Yin_R_G1677_v1.md#finding) | Diagonal slice rank, fixed fields, determinant and limits on source comparisons. |
| review | [R1677](../audits/reviews/Yin_R_G1677_v1.md#finding) | Independent whole proof, source checks, constants and verification of the motivating example separately. |

## Current assessment

[Selected decision](#decision-triangle-wire-cost)
