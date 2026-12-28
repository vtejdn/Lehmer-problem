---
author: Yin
---

# Every Salem number admits a bordered pencil with \(k=1\)

<a id="statement"></a>
## The scope of the sufficient test

On 28 December 2026 UTC I developed this argument in working draft D70 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [bordered construction](Yin_C_G0959_v1.md#construction) gives a sufficient test for producing small positive measures.
The question is how much that test costs if we may choose a new integral presentation and multiply by cyclotomic factors without introducing the root one.

Let \(S\) be the minimal polynomial of any Salem number \(\lambda>1\), of degree \(2g\ge4\), and set \(\delta=\lambda+\lambda^{-1}-2\).
For some fixed integer \(b\ge4\) and fixed polynomial \(C\), either \(1\) or \(\Phi_r\) for one odd prime \(r\), there is a sequence of integral matrices
\[
 K=\begin{pmatrix}B&u\\-u^\top&-1\end{pmatrix},\qquad
 H=(B+B^\top)/2>0,\qquad d=\det B,\qquad
 u^\top\operatorname{adj}(B)u=d+1
\]
such that, with \(v=\operatorname{adj}(B)u\), \(w=\operatorname{adj}(B)^\top u\) and \(\ell=(v+w)^\top H(v+w)\),
\[
 \det(zK+K^\top)=S(z)C(z)(z+1)^b,\qquad
 d\longrightarrow\infty,\qquad
 \ell-\delta(d+1)\longrightarrow0.                                    \tag{1}
\]
One can take \(H\) fixed and all the \(K\) integrally congruent to each other.
Thus the infimum of \(\ell/d\) over all presentations of this Salem number in the bordered construction is exactly \(\delta\), even with negative entry fixed at \(-1\) and only the displayed factors allowed.
The lower bound follows from [the pole expansion](Yin_C_G0959_v1.md#poles).
We give a more precise identity below.

The proof first constructs an integral unimodular bilinear form \(K_0\) whose symmetrization has one negative square and whose operator \(-K_0^{-1}K_0^\top\) has characteristic polynomial \(SC\Phi_2^{b_0}\).
It uses a fractional ideal of the Salem field, a prime at which the Salem and cyclotomic actions agree if needed, and gluing for the bilinear form itself.
We explain first why this lattice suffices.

<a id="splitting"></a>
## Splitting a negative line

Write \(G_0=K_0+K_0^\top\) and \(M_0=-K_0^{-1}K_0^\top\).
Then \(G_0=K_0(I-M_0)\), and \(M_0^\top K_0M_0=K_0\) follows from \(K_0M_0=-K_0^\top\) and its transpose.
Since \(\det G_0<0\) and \(\det(I-M_0)=S(1)C(1)2^{b_0}<0\), unimodularity gives \(\det K_0=1\).

Take any integral vector \(x\) with \(G_0(x,x)=-2m<0\).
Such vectors exist by rational approximation and scaling, and \(m\) is a positive integer because \(G_0\) is even.
Adjoin four orthogonal copies of the bilinear form \([1]\) with respective generators \(f_i\).
Denote the new forms and operator by \(K,G,M\), so that \(G(f_i,f_i)=2\) and \(Mf_i=-f_i\).
Since \(4m-1\) is a positive integer, [Lagrange's four-square theorem](../literature/pdf/Fuk19.pdf#page=55) gives \(a_1,\ldots,a_4\in\mathbb Z\) with \(\sum_i a_i^2=4m-1\).
The vector
\[
                 e=2x+\sum_{i=1}^4 a_i f_i
\]
has square \(-2\) and pairs evenly with the entire lattice for \(G\).
Hence \(y\mapsto-G(e,y)/2\) is an integral functional taking value one on \(e\).
Its kernel \(e^\perp\) splits off integrally and has positive definite form.
In a basis of \(e^\perp\) followed by \(e\), \(K\) has the claimed block shape, and the determinant gives the required congruence with quotient one.
The equality \(\det(zK+K^\top)=\det(zI-M)\) gives the polynomial in (1) with \(b=b_0+4\).
If variable rank suffices, one can instead use \(4m-1\) copies with all coefficients one, without the four-square theorem.

<a id="cost"></a>
## The exact error in the upper estimate

More generally consider any [bordered matrix](Yin_C_G0959_v1.md#construction) with bottom entry \(-k\), \(k\ge1\), exterior root \(\lambda\), last basis vector \(e\) and forms \(G=K+K^\top\), \(M=-K^{-1}K^\top\).
The last coordinate functional is \(-G(e,\cdot)/(2k)\).
The last diagonal cofactor of \(zK+K^\top\) gives
\[
 \frac{(z+1)\det(zB+B^\top)}{\det(zK+K^\top)}
   =\frac{z+1}{4k^2}G\bigl(e,(zI-M)^{-1}(I-M)e\bigr)
   =d+\frac{\ell}{z}+O(z^{-2}).
\]
Indeed \(K^{-1}=(I-M)G^{-1}\), and the last expansion follows by inverting [equation (2) for the pole weights](Yin_C_G0959_v1.md#poles).
Expansion of the resolvent now gives
\[
           4k^2d=G(e,(I-M)e),\qquad
           4k^2\ell=G(e,(I-M^2)e).                                 \tag{2}
\]
The two real eigenlines for \(\lambda,\lambda^{-1}\) span a plane of signature \((1,1)\).
Both lines are null and two independent null vectors cannot be orthogonal in a Lorentz space.
Write \(e=h+y\) with \(h\) in that plane and \(y\) in its invariant positive orthogonal complement, where \(\|\cdot\|^2=G(\cdot,\cdot)\).
In eigenline coordinates \(G(h,M^jh)=\cosh(j\log\lambda)G(h,h)\).
Using \(-G(h,h)=2k+\|y\|^2\) and \(\cosh(2\log\lambda)-1=\delta(1+\cosh(\log\lambda))\) in (2) yields
\[
       \ell-\delta(d+1/k)
       =\frac{\|y-M^2y\|^2+\delta\|y+My\|^2}{8k^2}.                 \tag{3}
\]

In the preceding construction take an arbitrary timelike vector \(h_0\) in the real eigenplane of \(M_0\).
There are lattice vectors \(x_j=t_jh_0+o(1)\) with positive integers \(t_j\to\infty\).
Indeed a subsequence of the integer multiples of \(h_0\) converges modulo the lattice by compactness, and taking differences sufficiently far apart gives the assertion.
Then \(m_j\to\infty\), and the projection of \(x_j\) onto the positive complement tends to zero.
The added component \(\sum_i a_i f_i\) is killed by both \(I-M^2\) and \(I+M\), so (3) tends to zero with \(k=1\).
Equation (2) gives \(d=2m_j-1-G_0(x_j,M_0x_j)\), which tends to infinity since \(G_0(x_j,M_0x_j)/(2m_j)\to-\cosh(\log\lambda)\).
The bilinear forms in these bases are all integrally congruent, since the four added lines are fixed.

The positive lattice \(e^\perp\) has fixed rank and Gram determinant \(|\det G|/2\) by the integral splitting.
Choose a Minkowski reduced basis for its Euclidean metric, selecting each shortest vector that extends the current list to part of a basis.
The [product bound for a reduced basis](../literature/pdf/Fuk19.pdf#page=51) bounds the product of its vector lengths in terms of the rank and the covolume \(\sqrt{|\det G|/2}\).
Every length is at least one by integrality, so all lengths and then all entries of the integral Gram matrix are bounded.
Pass to a subsequence on which this matrix \(2H\) is constant.
These basis choices do not affect (2).
This proves (1) and the additional fixed-form assertion once \(K_0\) exists.

For these two uses I accept [Fukshansky's Math 195 notes, Spring 2019](../audits/literature/Fuk19/readme.md#edition), Theorem 3.3.5 on printed page 51 and Theorem 3.2.1, equation (3.5) on printed page 47 with the Euclidean unit ball.
I checked the statements and read the arguments on pages 46–48 and 51–52 (PDF pages 50–52 and 55–56), without auditing their earlier inputs.

<a id="unramified"></a>
## An immediate class and the remaining issue

If \(|S(1)|=|S(-1)|=1\) and \(2g\equiv2\bmod8\), [Gross and McMullen, Theorem 1.2](../audits/literature/GM02/Yin_U001.md#unimodular-realization) already supply an isometry \(M_0\) with characteristic polynomial \(S\) on an even unimodular lattice \(G_0\) of signature \((2g-1,1)\).
The hypotheses there hold with \(s=1\), both indices odd and their difference divisible by eight.
Since \(\det(I-M_0)=-1\), \(K_0=G_0(I-M_0)^{-1}\) is integral and unimodular.
The adjoint of \((I-M_0)^{-1}\) for \(G_0\) is \((I-M_0^{-1})^{-1}=I-(I-M_0)^{-1}\), giving the required identities.
This proves (1) here with \(C=1\) and \(b_0=0\).

For general \(S\) the determinant of \(G_0\) must equal the value at one of the enlarged characteristic polynomial.
Unimodularity of \(G_0\) would therefore impose an unnecessary restriction.
The [invariant trace pairing](../audits/literature/GM02/Yin_U001.md#ideal-trace-pairing) suggests working on ideals, now with the factor \(1-\alpha\) built into the nonsymmetric form.

<a id="ideal"></a>
## The discriminant of the bilinear form

Let \(\alpha\) denote either \(\lambda\) or a primitive root of unity of odd prime order.
Set \(E=\mathbb Q(\alpha)\), \(F=\mathbb Q(\alpha+\alpha^{-1})\) and use a bar for the involution of the quadratic extension \(E/F\) sending \(\alpha\) to \(\alpha^{-1}\).
The field \(F\) is totally real.
Mark the real places of \(F\) that become complex in \(E\).
Let \(a\in F^\times\) be positive at all marked places, and \(I\) a nonzero fractional ideal of \(\mathcal O_E\).
Consider
\[
        K_\alpha(x,y)=\operatorname{Tr}_{E/\mathbb Q}
                    \bigl(a(1-\alpha)x\bar y\bigr),\qquad x,y\in I.
\]
Multiplication by the unit \(\alpha\) preserves the ideal and satisfies \(K_\alpha(x,\alpha y)=-K_\alpha(y,x)\).
The symmetrization is the trace form with coefficient \(a(1-\alpha)(1-\bar\alpha)\).
It is positive definite at every marked place, and the sole split real place in the Salem case contributes a plane of signature \((1,1)\) since the involution exchanges its two factors.

Use the [absolute different](../audits/literature/Con26g/Yin_U001.md#con26g-u001) \(\mathfrak D_E\), the inverse of the trace dual of \(\mathcal O_E\).
The left and right dual lattices coincide and are
\[
         I^\#=J^{-1}I,\qquad
         J=\mathfrak D_E(1-\alpha)(a) I\bar I.                      \tag{4}
\]
Indeed \(a(1-\alpha)x\bar I\) must lie in the trace dual, since \(\bar I\) is an ideal, and \(1-\alpha\) and \(1-\bar\alpha\) differ by a unit.
The form is integral exactly when \(J\) is integral.

The ideal \(\mathfrak D_E(1-\alpha)\) is invariant under the involution.
Thus there is an ideal \(\mathfrak b\) of \(F\) with
\[
         \mathfrak D_E(1-\alpha)=\mathfrak b\mathcal O_E\,D,\qquad
 D=\prod_{\substack{\mathfrak P\ {\rm ramified\ in}\ E/F\\
             v_{\mathfrak P}(1+\alpha)\ {\rm odd}}}\mathfrak P .    \tag{5}
\]
Here and below the notation for a ramified prime \(\mathfrak P\) refers to a prime of \(E\) over a ramified prime of \(F\).
For split primes the exponents in each pair agree, and for inert primes extension of ideals leaves the exponent unchanged.
At a ramified prime, extension doubles the exponent, so it remains to verify the parity in (5).

Work in the local quadratic extension there.
Write \(\mathfrak p=\mathfrak P\cap\mathcal O_F\) and choose an integral basis \(1,\omega\) over the base valuation ring, possible because \(1\) is primitive in this free module over a discrete valuation ring.
The relative trace dual is \((\omega-\bar\omega)^{-1}\mathcal O_E\) locally, as the trace matrix against the proposed dual basis has rows \((0,1)\), \((1,\omega+\bar\omega)\).
For the absolute trace dual the same calculation multiplies this module by the trace dual of the local base ring, by transitivity of trace and closure under base scalars.
The additional factor has even valuation upstairs.
Since \((\alpha-\bar\alpha)/(\omega-\bar\omega)\in F_{\mathfrak p}^\times\), we have
\[
 v_{\mathfrak P}(\mathfrak D_E)\equiv v_{\mathfrak P}(\alpha-\bar\alpha)
 \equiv v_{\mathfrak P}(1-\alpha)+v_{\mathfrak P}(1+\alpha)\pmod2 .
\]
This proves (5), including residue characteristic two.
Each prime of \(D\) has \(\alpha=-1\) in its residue field.

<a id="norm"></a>
## Reducing to at most one further prime

Let \(H_F\) be the ray class field of \(F\) for the modulus consisting only of the marked real places.
The [ray class correspondence](../audits/literature/Mil96/Yin_U003.md#mil96-u003) identifies its Galois group with fractional ideals modulo principal ideals admitting a generator positive at those places.
Every finite prime is unramified in \(H_F/F\) since the finite part of the modulus is trivial.
We seek \(I,a\) giving
\[
         (a)\,N_{E/F}(I)\,\mathfrak b=\mathfrak t .                    \tag{6}
\]
Then \(I\bar I=N_{E/F}(I)\mathcal O_E\), by factorization into split, inert and ramified primes, and (4) becomes \(J=D\,\mathfrak t\mathcal O_E\).

If \(E\not\subset H_F\), take \(\mathfrak t=(1)\).
If \(E\subset H_F\), take \(\mathfrak t=(1)\) when the class of \(\mathfrak b\) restricts trivially to \(E\), and otherwise take any prime \(\mathfrak t\) of \(F\) inert in \(E\).
In the latter case the two restrictions of \(\mathfrak t\) and \(\mathfrak b\) are the same nontrivial automorphism.
In every case the class of \(\mathfrak t\mathfrak b^{-1}\) and the identity on \(E\) occur together as an automorphism of \(H_FE/F\).
Indeed a quadratic extension outside \(H_F\) is linearly disjoint from it, and in the containment case the restrictions agree.
By [Chebotarev for a fixed finite extension](../audits/literature/KW22/Yin_U001.md#kw22-u001), there is an unramified prime of \(F\) with this Frobenius, since the compositum is abelian over \(F\).
It splits in \(E\), so either prime \(I\) above it has that base prime as its ideal norm.
The class identity now gives \(a\) with the required signs in (6).

Only the containment case can ask for an inert prime.
Then \(E/F\) has no finite ramification and \(D=(1)\).
In particular this case is impossible for \(\alpha=\zeta_r\) of odd prime order \(r\).
In that field \(1+\zeta_r\) is a unit by \(\Phi_r(-1)=1\), and \(r\) is totally ramified since the \(1-\zeta_r^i\), \(1\le i<r\), are associates of norm \(r\) with product \(r\).
Thus \(D=(1)\) there too, and (6) can be solved for **any** prescribed \(\mathfrak t\) in that field's real subfield, by the same disjointness argument.
Consequently one positive cyclotomic summand can have its sole discriminant prime chosen to match the remaining Salem prime, provided the two actions agree on their residue fields.

<a id="prime"></a>
## A common inert prime with compatible actions

Write \(S(z)=z^g T(z+z^{-1})\), with \(T\in\mathbb Z[X]\) monic of degree \(g\).
Its roots are \(\lambda+\lambda^{-1}\) and \(2\cos(2\pi\theta_i)\) for \(1\le i\le g-1\), with \(0<\theta_i<1/2\).
We show that there are arbitrarily large odd primes \(r\) and rational primes \(p\ne r\) with the following property.
In the Salem and order-\(r\) cyclotomic fields there are primes over \(p\), inert over the respective real subfields, with isomorphic residue fields in which the reductions of \(\lambda\) and \(\zeta_r\) agree.

Use primes \(r\equiv1\bmod 8|T(2)|\).
By the [Salem angle independence argument](Yin_C_G0417_v3.md#salem-joint-phase-density), every nonzero integer combination of the \(\theta_i/2\) is irrational.
The [prime rotation theorem in a fixed reduced progression](../audits/literature/GT12/Yin_U001.md#gt12-u001) applied to each nonconstant Fourier mode gives equidistribution of \((r\theta_i/2)_i\) modulo one on this progression.
Here one passes from trigonometric polynomials to continuous functions by uniform approximation.
Choose arbitrarily large such primes for which \(\lfloor r\theta_1\rfloor\) is odd and all other \(\lfloor r\theta_i\rfloor\) are even, by placing the first fractional part in \((1/2,1)\) and the rest in \((0,1/2)\).

Set \(h=(r-1)/2\), let \(F_r=\mathbb Q(\zeta_r+\zeta_r^{-1})\), and take the nonzero integer
\[
       A=N_{F_r/\mathbb Q}\bigl(T(\zeta_r+\zeta_r^{-1})\bigr)
        =\prod_{j=1}^h T(2\cos(2\pi j/r)).
\]
The root above two contributes \(h\) negative factors and the \(i\)-th remaining root contributes \(h-\lfloor r\theta_i\rfloor\).
Since \(h\) is even we have \(A<0\).
Reduction at the prime above \(r\) gives \(A\equiv T(2)^h\equiv1\bmod r\).
For the last congruence, \(-1\) is a square modulo \(r\), and a primitive eighth root \(u\) gives \((u+u^{-1})^2=2\).
For every odd prime \(s\mid T(2)\), the polynomial \(X^s-1\) splits with simple roots modulo \(r\), so its discriminant \((-1)^{(s-1)/2}s^s\) is a square there and so is \(s\).
Thus \(T(2)\) is a nonzero square, proving the congruence.

Now \(|A|\equiv-1\bmod r\).
For any prime \(\mathfrak t_r\) of \(F_r\) dividing \(T(\zeta_r+\zeta_r^{-1})\), let \(p\) be its residue characteristic and \(p^f\) its norm.
We have \(p\ne r\), and at a prime above \(\mathfrak t_r\) the image \(\eta\) of \(\zeta_r\) has order \(r\).
Since the \(p^f\)-power map fixes \(\eta+\eta^{-1}\), we have \(p^f\equiv\pm1\bmod r\).
Factoring \(|A|\) into these ideal norms forces at least one choice with \(p^f\equiv-1\bmod r\).
Then \(\eta\notin\mathbb F_{p^f}\), and \(\mathfrak t_r\) is inert in the quadratic extension.

The residue of \(T\) vanishes at \(\eta+\eta^{-1}\), so \(S(\eta)=0\) in this field.
For \(r\) sufficiently large we can and do exclude \(p=2\) and all primes dividing \(\operatorname{disc} S\).
Indeed \([\mathbb F_p(\eta):\mathbb F_p]\le 2g\) implies \(r\le p^{2g}-1\), excluding any fixed finite list.
At the remaining \(p\), the orders generated by \(\lambda\) and \(\zeta_r\) are maximal locally, because their defining polynomials are separable modulo \(p\) and the square of the index divides the polynomial discriminant.
Hence evaluation at \(\eta\) gives primes of both fields with residue field \(k_p=\mathbb F_p(\eta)\).
The cyclotomic residue involution is \(\eta\mapsto\eta^{-1}=\eta^{p^f}\).
This substitution also preserves the Salem prime by the evaluation description, and acts nontrivially on its residue field.
Thus the Salem prime is inert over its restriction \(\mathfrak t\) to \(F\), and the two involutions and actions agree.
Use these two base primes in (6) when the Salem construction needs the extra prime.

<a id="gluing"></a>
## Gluing the nonsymmetric forms

For any integral nonsingular bilinear form \(K'\) on a lattice \(L'\) with equal left and right duals \(L'^\#\), the quotient \(A'=L'^\#/L'\) has a perfect pairing
\[
        \beta(x+L',y+L')=K'(x,y)\bmod\mathbb Z\quad
        \text{in }\mathbb Q/\mathbb Z.
\]
Indeed taking the left dual of the right dual, or the right dual of the left dual, returns \(L'\).
The group has order \(|\det K'|\) by the matrix formula for the dual.
If an operator \(M'\) preserving the lattice and the form satisfies \(K'(x,M'y)=-K'(y,x)\), it acts also on the dual and the quotient.
For an invariant subgroup \(W\) with \(\beta(W,W)=0\) and \(|W|^2=|A'|\), the inverse image of \(W\) in \(L'^\#\) is an invariant integral lattice of index \(|W|\) over \(L'\).
The absolute determinant there is \(|\det K'|/|W|^2=1\).
We apply this observation after taking orthogonal direct sums.

For (4) with the choices just made, \(J\) is squarefree and all its prime factors are fixed by the involution.
Thus \(J^{-1}I/I\) is a direct sum of lines over their respective residue fields, by localization at each prime.
These summands are mutually orthogonal in both orders since \(\beta(cx,y)=\beta(x,\bar c y)\) for \(c\in\mathcal O_E\), and one can choose \(c\) with residue one at one prime and zero at another.
Each summand therefore carries a perfect pairing.
Over a prime above \(p\) we identify \(\tfrac1p\mathbb Z/\mathbb Z\) with \(\mathbb F_p\) by \(j/p\mapsto j\bmod p\).

First consider the optional pair of inert primes found above.
Choose coordinates on the two lines identifying each with the common field \(k_p\), with involution denoted by a bar and operator multiplication by \(\eta\).
The adjoint identity for the residue field and nondegeneracy of its trace pairing express the two pairings as
\[
       \beta_i(x,y)=\operatorname{Tr}_{k_p/\mathbb F_p}
                         (c_i x\bar y),\qquad c_i\in k_p^\times .
\]
In fact it suffices to represent the functional \(\beta_i(\cdot,1)\) by the trace.
The identity \(\beta_i(x,\eta y)=-\beta_i(y,x)\) gives \(\bar c_i=-c_i\bar\eta\), so \(-c_1/c_2\) is fixed by the involution.
Choose \(t\in k_p^\times\) with \(t\bar t=-c_1/c_2\), possible since the norm to the fixed field is onto by cyclicity of the multiplicative group.
The graph \(\{(x,tx):x\in k_p\}\) is invariant and has identically zero pairing.
Its order is \(|k_p|\), the square root of the order of the two lines together.

<a id="minus"></a>
## The primes with scalar action minus one

On each remaining summand, from \(D\) in (5), the operator acts by \(-1\), so the pairing is symmetric over \(\mathbb F_p\), including at \(p=2\).
Split off nonsingular orthogonal lines whenever a vector has nonzero self-pairing.
Any remaining nonsingular alternating space has a subspace of half its dimension on which the pairing vanishes, obtained by successively splitting off hyperbolic planes and taking one coordinate in each.
This subspace is invariant under the scalar action.

For a split line of coefficient \(c\in\mathbb F_p^\times\) choose \(1\le s<p\) with \(s\equiv-c\bmod p\).
There is a positive definite symmetric integral matrix \(A_s\) of determinant \(p\) with first diagonal entry of \(A_s^{-1}\) equal to \(s/p\).
To construct it, start with the pair \((p,s)\) and replace \((u,v)\) by \((v,\lceil u/v\rceil v-u)\) until reaching \((1,0)\).
The second entry strictly decreases until zero and the gcd stays one.
Use the successive quotients \(\lceil u/v\rceil\) on the diagonal of a tridiagonal matrix with adjacent entries \(-1\).
The recurrence for the trailing principal determinants, ending at \(1,0\) for the recurrence boundary, gives precisely the pairs in reverse order when building up from the bottom.
Thus all trailing principal minors are positive and the first two determinants from the top are \(p,s\), giving the assertion by the cofactor formula.

Take \(A_s\) itself as an extra bilinear form.
Its associated operator is \(-I\), and its dual quotient has order \(p\) and a generator \(A_s^{-1}e_1\) of self-pairing \(s/p\bmod\mathbb Z\).
Joining the two generators diagonally gives an invariant subgroup of order \(p\) with identically zero pairing.
This includes \(p=2\), where \(A_s=[2]\).

Combining the subgroups across all the orthogonal summands gives \(W\) as required in the gluing argument.
All the added real summands have positive symmetrization and the change to a finite-index overlattice preserves the rational operator and real signature.
The resulting bilinear form \(K_0\) is integral unimodular, its symmetrization has one negative square, and its operator has characteristic polynomial \(SC\Phi_2^{b_0}\) as required.
This completes the construction.

<a id="limits"></a>
## Consequences and limits

In particular if \(E=\mathbb Q(\lambda)\) has any finite ramification over \(F=\mathbb Q(\lambda+\lambda^{-1})\), the ray class argument gives \(C=1\).
If also \(S(-1)=1\), then \(1+\lambda\) is a unit and (5) gives \(D=(1)\), so the initial \(K_0\) can be taken in degree \(2g\).
The optional inert prime addresses the stated class obstruction on fractional ideals.
The argument gives no necessity of adding a particular cyclotomic factor among all possible integral lattices.

For a sequence of Salem numbers tending to one, apply (1) separately to the \(j\)-th polynomial and choose a presentation with \(\ell/d<\delta+1/j\).
Conversely suppose any sequence of bordered matrices satisfies \(\ell/d\to0\).
The [exterior root theorem](Yin_C_G0959_v1.md#construction) implies \(\lambda\to1\).
Its monic irreducible factor has constant term of absolute value one, and apart from the exterior root and its reciprocal all roots of the pencil have modulus one.
Hence this factor must also contain the reciprocal, by the product of the root moduli.
In degree two its trace is an integer at least three, impossible eventually.
Thus the exterior roots are eventually Salem numbers.
In particular the existence of a sequence passing this sufficient test is equivalent to the existence of Salem numbers tending to one.

The construction takes the Salem number as input and gives no such sequence on its own.
The auxiliary dimension is fixed for each \(S\), with no asserted uniform bound as \(S\) varies.
It imposes no path condition on the positive block.
A lower bound for all these bordered ratios would settle the Salem case, leaving the full positive-gap question for polynomials with other exterior root configurations.
The source inputs above use the linked statement and convention checks, including the indicated scopes of class field theory, Chebotarev and prime rotation, without a new proof audit of those theorems.

## Assessment history

### Decision salem-realization

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:54 |
| status | proved |
| reason | I accept the representation and sharp infimum after the independent verification of the signed norm condition, common inert residue, gluing and fixed lattice approximation. I accept the external theorems at the checked statement scopes. This equivalence still leaves existence of a shrinking sequence open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Scope](#statement) | Every Salem minimal polynomial, fixed positive block form and the sharp limiting cost. |
| argument | [Negative line](#splitting) | Four fixed extra copies and integral splitting. |
| argument | [Exact error](#cost) | Displacements, approximation on the negative plane and fixed positive lattice. |
| argument | [Special case](#unramified) | Immediate realization under the indicated degree and endpoint conditions. |
| argument | [Ideal](#ideal) | Invariant form, dual and parity at all ramified places. |
| argument | [Norm](#norm) | Sign restrictions and reduction to one possible inert prime. |
| argument | [Common prime](#prime) | Prime rotation, norm sign, congruence and matching residue actions. |
| argument | [Gluing](#gluing) | Finite pairings, integrality, determinant and cancelling the inert lines. |
| argument | [Scalar action](#minus) | Ramified parts including characteristic two and the final lattice. |
| argument | [Limits](#limits) | Both implications for sequences and the limits of the presentation. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#construction) | Conventions, congruence and uniqueness of the exterior root. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#poles) | Expansion at infinity and lower bound for the ratio. |
| dependency | [C417 v3](Yin_C_G0417_v3.md#salem-joint-phase-density) | Independence of the angles for a fixed Salem number. |
| support | [Fuk19](../audits/literature/Fuk19/readme.md#edition) | Theorem 3.3.5 and Theorem 3.2.1, equation (3.5), in the indicated course notes. |
| support | [GM02](../audits/literature/GM02/Yin_U001.md#unimodular-realization) | Realization under the special endpoint and signature conditions. |
| support | [GM02](../audits/literature/GM02/Yin_U001.md#ideal-trace-pairing) | Model for the invariant trace form. |
| support | [Con26g](../audits/literature/Con26g/Yin_U001.md#con26g-u001) | Different and trace dual convention. |
| support | [Mil96](../audits/literature/Mil96/Yin_U003.md#mil96-u003) | Ray class group, unramified finite places and Frobenius convention. |
| support | [KW22](../audits/literature/KW22/Yin_U001.md#kw22-u001) | Existence in the given class for a fixed compositum. |
| support | [GT12](../audits/literature/GT12/Yin_U001.md#gt12-u001) | Prime rotation in a fixed reduced progression. |
| review | [R2468](../audits/reviews/Yin_R_G2468_v1.md#finding) | Isolated independent review of the entire construction and its scope, including the cited source statements. |

## Current assessment

[Selected decision](#decision-salem-realization)
