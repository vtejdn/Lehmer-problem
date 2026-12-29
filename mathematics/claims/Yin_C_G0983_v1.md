---
author: Yin
---

# Mixed differences of rational functions and the critical points of partial products

On 29 December 2026 UTC I investigated this question in draft D206 as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether a growing set of \(k\) inverse pairs of a shrinking record can yield a rational function of joint height \(o(\sqrt k)\), including when only one pair lies off the unit circle.
The [disk quotient](Yin_C_G0980_v14.md#count) itself can use just one pair in that case.
I tested other uses of the same roots for [the question about growing selections](../strategies/Yin_S_G0059.md#selection).

For coefficients in the splitting field with arbitrary roots of unity adjoined, [a square root lower bound](#degree) holds when each of \(k\) disjoint three-cycles changes the divisor and all nontorsion zeros and poles have degrees bounded by a fixed power of the input degree.
The [logarithmic derivative](#derivative) of a squarefree partial product has height \(\log k+o(1)\) with exactly \(k\) prescribed poles on shrinking records.
Every nonzero critical point determines the whole chosen set of labels and the mixed differences of the fraction persist through order \(k\).
The [finite places](#content) prevent a scalar from removing the logarithmic cost, even with arbitrary positive integer multiplicities of greatest common divisor one.
These conclusions separate two constructions on the same input but leave the unrestricted problem open.

<a id="differences"></a>
## The cost of changing many labels at bounded order

Let \(K/\mathbb Q\) be finite Galois and \(F\in K(z)^\times\).
Use the [joint torus height](Yin_C_G0904_v282.md#statement) \(T(F)\) of the coprime numerator and denominator, natural logarithms and the absolute logarithmic Weil height \(h\).
Write \(\operatorname{div}_* F\) for the signed orders at all finite nonzero algebraic points.
Let \(s_1,\ldots,s_k\) be commuting automorphisms of \(K\), acting on coefficients.
For \(I\subseteq\{1,\ldots,k\}\) put \(s_I=\prod_{i\in I}s_i\) and define
\[
               \Delta_I F=\prod_{J\subseteq I}
                     (s_J F)^{(-1)^{|I|-|J|}} .
\]
Assume for an integer \(1\le r\le k\) that
\[
 \operatorname{div}_*\Delta_{\{i\}}F\ne0\quad(1\le i\le k),
 \qquad
 \operatorname{div}_*\Delta_I F=0\quad(|I|>r).
 \tag{1}
\]
Then with \(c_*=\frac12\log((1+\sqrt5)/2)\),
\[
               T(F)\ \ge\ \frac{c_*\sqrt k}{24\sqrt3\, r^2}.            \tag{2}
\]
No restriction on degrees, scalar factors, shared labels between factors or cancellations before (1) is required.
It suffices for the second condition that \(F\), up to a scalar monomial, be a product of integer powers of factors each fixed by all but at most \(r\) of the \(s_i\).
Indeed a mixed difference involving a coordinate fixing a factor cancels that factor identically.

For the proof use the finite absolute values \(|p|_v=p^{-1}\), weights \(d_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]\) and the Gauss norm extended multiplicatively to quotients.
Use the real function on a disjoint union of three measure spaces given by
\[
 \mathcal L(F)=
 \left(
   \log|F^\sigma(z)|,\quad \log\|F\|_v,\quad
   \operatorname{ord}_\beta F
 \right).
\]
Use uniform embeddings \(\sigma\) and probability arclength for the first, the weights \(d_v\) for the second and masses \(h(\beta)\) for the third.
Only finitely many algebraic points are needed for any finite list of functions.
The map is additive under multiplication and
\[
                     \|\mathcal L(F)\|_1=2T(F).
 \tag{3}
\]
Indeed apply \(2\max(u,v)=u+v+|u-v|\) at every place to the logarithms for the reduced pair.
By [the sum of root heights formula](Yin_C_G0975_v2.md#height) the terms without absolute values contribute precisely the weighted absolute orders, since the pair is coprime and a root at zero costs nothing.
This proves (3) and subadditivity of \(T\) under multiplication.
The norm is invariant under every coefficient automorphism, which permutes the embeddings and finite places and preserves root heights.

Let \(c\) be the quotient of the leading coefficients and let \(B=F/c\).
At each embedding the integral of the log maximum dominates the logarithm of either leading modulus by the root formula, and the same comparison holds with the finite coefficient maxima.
Thus \(h(c)\le T(F)\), so \(T(B)\le2T(F)\).
All mixed differences of \(B\) for \(|I|>r\) are identically one, since they are scalar monomials with leading coefficient one and order zero at zero.
On the uniform sign cube put
\[
                  f(\epsilon)=\mathcal L(s_{\{i:\epsilon_i=1\}} B).
\]
As a polynomial in the indicators \((1+\epsilon_i)/2\) it has degree at most \(r\).
Indeed inclusion and exclusion give coefficient \(\mathcal L(\Delta_I B)\) on the product indexed by \(I\).
Write \(D_i f(\epsilon)=(f(\epsilon)-f(\epsilon^{(i)}))/2\), where \(\epsilon^{(i)}\) changes just sign \(i\).
Using product measure for all norms now gives
\[
        \|f\|_1=2T(B),\qquad \|D_i f\|_1=T(s_i B/B)\ge c_* .            \tag{4}
\]
The edge quotient is a conjugate of \(s_i B/B\) or its inverse.
Its divisor is nonzero by (1), so the [absolute minimum for a nonmonomial](Yin_C_G0904_v282.md#statement) applies.

For completeness fix a subset \(J\) of coordinates.
Multiply the signs in \(J\) independently by random signs of mean \(t\in[-1,1]\) and average \(f\) over that change to obtain \(p(t)\).
Each monomial indexed by \(I\) in the sign variables gains the factor \(t^{|I\cap J|}\).
Thus \(p\) has degree at most \(r\), \(\|p(t)\|_1\le\|f\|_1\) and \(p'(1)=\sum_{i\in J}D_i f\).
Interpolate at \(t_j=1-2j^2/r^2\), \(0\le j\le r\).
For the Lagrange basis \(\ell_j\), differentiating the products at the first node gives
\[
 |\ell_0'(1)|=\sum_{j=1}^r\frac{r^2}{2j^2}\le r^2,\qquad
 |\ell_j'(1)|=\frac{r^2}{2j^2}
        \prod_{\substack{1\le l\le r\\l\ne j}}\frac{l^2}{|l^2-j^2|}
       =\frac{r^2}{j^2}\frac{(r!)^2}{(r-j)!(r+j)!}\quad(j>0).
\]
Their sum is at most \(3r^2\), using \(\sum_{j\ge1}j^{-2}\le2\).
Subtract the two derivatives for complementary coordinate sets and apply the triangle inequality to get
\[
             \left\|\sum_i \eta_i D_i f\right\|_1\le6r^2\|f\|_1
           \qquad(\eta_i=\pm1).
\]
For independent uniform signs \(\eta_i\) and real \(a_i\), the fourth moment of \(X=\sum_i\eta_i a_i\) is at most \(3(\sum_i a_i^2)^2\) by expansion, as in the [fourth moment calculation](Yin_C_G0973_v1.md#lower).
Hölder's inequality \(\mathbb E X^2\le(\mathbb E|X|)^{2/3}(\mathbb E X^4)^{1/3}\) gives \(\mathbb E|X|\ge(\sum_i a_i^2)^{1/2}/\sqrt3\).
Average the last norm bound in \(\eta\) and use the triangle inequality for the integral of the vector of absolute differences.
This gives
\[
       \left(\sum_i\|D_i f\|_1^2\right)^{1/2}
       \le\int\left(\sum_i |D_i f|^2\right)^{1/2}
       \le 6\sqrt3\,r^2\|f\|_1 .
\]
Together with (4) and \(T(B)\le2T(F)\) this proves (2).

<a id="degree"></a>
## The degree of a necessary zero or pole

Use the [input and pure permutations](Yin_C_G0953_v1.md#inputs) for a nontorsion reciprocal unit of degree \(d\) with bounded positive total logarithmic Mahler measure \(\mu\), every positive power still of degree \(d\).
For large \(d\) let \(K\) be the rational splitting field and orient the representatives in each block of \(b\) inverse pairs as in that input.
Each pure \(A_b\) permutes its representatives and fixes all other blocks pointwise, so these subgroups act as a direct product.
On [shrinking strict records](Yin_C_G0933_v35.md#records) these hypotheses hold eventually, with \(b\gg d/(\log(3d))^{212}\) by the [block bound](Yin_C_G0345_v270.md#statement).
They allow exactly one exterior root.

Let \(L/\mathbb Q\) be finite abelian and \(F\in (KL)(z)^\times\).
The direct product of the pure alternating groups acts on \(KL\) fixing \(L\) since each factor acts trivially on the abelian intersection \(K\cap L\), by simplicity and noncommutativity.
Here we use the elementary Galois correspondence identifying \(\operatorname{Gal}(KL/L)\) with \(\operatorname{Gal}(K/(K\cap L))\) by restriction, since the fixed field of its image in \(K\) is \(K\cap L\).
We may enlarge \(L\) to include all torsion zeros and poles, and the same action still extends.

Take \(k\ge1\) disjoint three-cycles \(s_i\) in this product, each changing \(\operatorname{div}_* F\).
Put \(t=\lfloor b/3\rfloor\) and take \(r\) to be the largest size of a set \(I\) with \(\operatorname{div}_*\Delta_I F\ne0\).
Some nontorsion zero or pole \(\beta\) of \(F\) then satisfies
\[
                [\mathbb Q(\beta):\mathbb Q]\ \ge\
                 \binom tj\quad(1\le j\le\min(r,t)),
       \qquad
                r^2\ \ge\ \frac{c_*\sqrt k}{24\sqrt3\,T(F)} .           \tag{4a}
\]
The second bound follows from (2) over \(KL\).

For the first, group the signed orders by monic irreducible polynomials over \(KL\) other than \(z\).
All roots of any one such polynomial have the same order.
The resulting vector \(v\) has \(\prod_{i\in I}(s_i-1)v\ne0\) for some \(|I|=r\).
Choose a single orbit of irreducibles under this direct product on which the difference is nonzero, and take the complex vector space with basis that orbit.
Its dimension is at most \([\mathbb Q(\beta):\mathbb Q]\) for any root \(\beta\) of a factor in the orbit, since the distinct polynomials are coprime and each has a conjugate of \(\beta\) as a root.
Choose a factor occurring in \(F\).
Its roots are nontorsion since every torsion factor of \(F\) is linear and fixed.

In every block complete the given cycles to \(t\) disjoint three-cycles.
Their actions are simultaneously diagonalizable over \(\mathbb C\), by successively decomposing into eigenspaces of each commuting operator whose cube is the identity.
Some simultaneous eigenvalue tuple is nontrivial in every position of \(I\).
Let \(l_B\) be the number of its nontrivial coordinates in block \(B\), so that \(\sum_B l_B\ge r\).
In a block with \(l=l_B>0\), even permutations of the labels can send that support to any \(l\)-subset of the triples by permuting the triples and adjusting parity by a transposition inside one triple.
Conjugating by transpositions inside any even number of the \(l\) occupied triples inverts the corresponding eigenvalues independently subject to this parity condition.
Thus at least \(2^{l-1}\binom tl\) different tuples occur on that block, with independent choices across the blocks.
For any \(1\le m\le l\) this count is at least \(\binom tm\).
Indeed the successive ratios \(2(t-l)/(l+1)\) decrease, so the least count on \([m,t]\) occurs at an endpoint, and \(2^{t-1}\ge\binom tm\) by summing coefficients of the same parity.

For any \(j\) in (4a) choose nonnegative integers \(m_B\le l_B\) summing to \(j\).
The distinct simultaneous eigenvalue tuples give dimension at least \(\prod_B\binom{t}{m_B}\ge\binom tj\).
The final inequality follows by splitting a sorted \(j\)-subset of \(\{1,\ldots,t\}\) into consecutive groups of sizes \(m_B\) in fixed block order.
This proves (4a).

Consequently if each nontorsion zero and pole has degree at most \(d^C\) for fixed \(C>0\), then \(r\) is bounded in terms of \(C\).
Indeed for any fixed integer \(j>C\) we have \(\binom tj>d^C\) eventually.
Thus \(T(F)\gg_C\sqrt k\) in this range, even with arbitrary torsion factors and no bound on multiplicities or the total degrees of the numerator and denominator.
The same conclusion allows multiplication by any algebraic scalar, since the argument normalizing the leading coefficient gives \(T(F/c)\le2T(\lambda F)\) for every nonzero scalar \(\lambda\).
For example if the only finite nonzero poles are \(k\) representatives of distinct pairs with at most \(b/3\) in any one block, replacing each by an unused label through disjoint cycles changes the divisor regardless of the zeros.
To achieve \(T(F)=o(\sqrt k)\) in this case many nontorsion zeros must have large degree.

More precisely take \(2\le j\le t\) with \(\binom tj>d\).
Let \(N_j\) count the nontorsion zeros of \(F\) of degree at least \(\binom tj\), including multiplicities.
Then under this pole hypothesis
\[
          2T(F)+N_j\log2\ \ge\
             \frac{c_*\sqrt k}{24\sqrt3\,(j-1)^2}.                  \tag{4b}
\]
Indeed their monic product \(Q\) of linear factors has coefficients in \(KL\), since the selection is invariant over that field.
The reduced fraction \(F/Q\) retains the prescribed poles but has mixed differences of order at most \(j-1\) by (4a).
Thus (2) bounds \(T(F/Q)\) below by the right side.
At each embedding bound each factor \(z-\beta\) of \(Q\) on the circle by \(2\max(1,|\beta|)\), and use Gauss multiplicativity at the finite places.
This gives \(T(1/Q)=T(Q)\le N_j\log2+\sum_{Q(\beta)=0}h(\beta)\).
The sum is at most \(T(F)\) by retaining only the numerator in its local maxima and applying the root heights formula.
Subadditivity proves (4b).
In particular for \(T(F)=o(\sqrt k)\), each fixed \(C>0\) requires \(\gg_C\sqrt k\) nontorsion zeros of degree greater than \(d^C\), counted with multiplicity, by choosing a fixed \(j>\max(C,1)\).

<a id="derivative"></a>
## Partial products on an actual block

Now work in one block with oriented representatives \(x_1,\ldots,x_b\).
Choose \(2\le k\le b/3\), a set \(S\) of \(k\) labels in the block, \(n\ge1\) and arbitrary nonzero integer weights \(w_i\) for \(i\in S\).
Put \(a_i=x_i^n\), \(W=\sum_{i\in S}w_i\) and
\[
 A=\prod_{i\in S}(z-a_i),\qquad
 F=\sum_{i\in S}w_i\frac{z}{z-a_i}
    =\frac{U}{A}
    =z\,\frac{H'}{H},\qquad
 H=\prod_{i\in S}(z-a_i)^{w_i}.
 \tag{5}
\]
The poles are simple because the \(a_i\) are distinct and \(U(a_i)=w_i a_i\prod_{j\in S\setminus\{i\}}(a_i-a_j)\ne0\).
There are \(k\) disjoint three-cycles \(s_i\) replacing the selected labels one at a time by unused labels.
Each changes the divisor through a pole.
In particular (2) applies with \(r=1\) to \(H\) and also to products of one-label corrections retaining these divisor changes.

Assume first that the weights are positive.
Then
\[
             \log W\le T(F)\le \log W+kn\mu/d .                       \tag{6}
\]
The finite pair maxima equal one by monicity of \(A\) and integrality of both polynomials.
The leading coefficient of \(U\) gives the lower bound.
To prove the upper bound first let all \(a_i\) lie on the circle, allowing repetitions for this comparison.
Then \(\Re F=W/2\ge1\) on the circle away from the poles, and \(\Re F>W/2\) outside it, by taking the real parts in (5).
Hence \(U\) has no exterior zeros and the integral of the log maximum equals \(m(U)=\log W\).

For general complex \(a_i\) apply the [maximum principle in reciprocal variables](Yin_C_G0904_v28.md#contraction) to the pair.
For each \(|a_i|>1\) put \(u_i=1/a_i\) and multiply both polynomials by \(u_i\), and otherwise take \(u_i=a_i\) without scaling.
The scaled pair has polynomial dependence on every \(u_i\) since the original pair is affine in each \(a_i\).
The integral of its log maximum is bounded by the supremum for all \(|u_i|=1\).
Indeed truncate each log maximum below at \(-L\), use the submean inequality for the maximum of the two log moduli and this constant, and apply the one-variable maximum principle successively.
The continuous truncated integrals decrease to the actual integrals as \(L\to\infty\).
On the compact distinguished boundary the maxima decrease to the common value \(\log W\), by taking a convergent subsequence of maximizing points and bounding by each fixed truncation.
Undoing the scaling adds \(\sum_i\log^+|a_i|\).
Averaging over the embeddings gives the upper bound since each \(h(a_i)=n\mu/d\).

For \(w_i=1\) and \(n=1\), this gives \(T(zA'/A)=\log k+o(1)\) on shrinking records for every admissible \(k\).
To see why (2) does not give a contradiction, expand the formal logarithm of \(F/W\) at infinity when \(W\ne0\).
For nonempty \(I\subseteq S\) of size \(j\), the first nonzero term in the logarithm of \(\Delta_I F\) is
\[
       (-1)^{j-1}(j-1)!\,W^{-j}
          \prod_{i\in I}\big(w_i(s_i a_i-a_i)\big)\,z^{-j}.           \tag{7}
\]
Indeed \(F/W=1+\sum_{l\ge1}(\sum_i w_i a_i^l)z^{-l}/W\).
Every product missing any index of \(I\) cancels in the alternating sum.
At degree \(j\) in \(1/z\) only the \(j\)-th logarithm term using each selected index once survives, with \(j!\) orders.
The difference tends to one at infinity, so (7) excludes a scalar monomial at every order through \(k\).

<a id="zeros"></a>
## Each nonzero critical point determines the selected labels

Return to arbitrary nonzero integer weights.
The sums \(\sum_i w_i a_i^{\pm1}\) are nonzero since changing just one chosen label changes each sum.
Thus \(U\) has a simple zero at zero and degree \(k\) if \(W\ne0\), or \(k-1\) otherwise, by the expansions in (5).
For \(b\) sufficiently large, every nonzero root \(\beta\) of \(U\) satisfies
\[
       [\mathbb Q(\beta):\mathbb Q]\ge\binom bk .                     \tag{8}
\]
More precisely the nonzero root sets are disjoint for any two distinct \(k\)-subsets of this block, even if the weights and positive power differ between the two subsets.

To see this, work over a common normal extension containing the roots of the two numerators.
The group \(A_{S^c}\) on the unused positions acts on \(K\) but need not lift as an isomorphic subgroup of the larger field.
Use its full inverse image under restriction, which acts on at most \(k-1\) distinct nonzero roots of \(U\).
The kernel of that permutation action maps onto \(A_{S^c}\).
Indeed its image is normal, and if trivial, the quotient acting on the roots would surject onto \(A_{b-k}\), impossible since \((b-k)!/2>(k-1)!\).
Here \(b-k\ge5\) and we used [simplicity of the alternating groups as in the block argument](Yin_C_G0345_v270.md#partition).

If \(\beta\) were also a root for \(S'\ne S\), choose a three-cycle with one position in \(S'\setminus S\) and two outside \(S\cup S'\).
It has a lift fixing \(\beta\) by the preceding argument.
This changes just one summand in the second expression (5) at \(\beta\), by a nonzero amount since the old and new poles are distinct and neither is \(\beta\).
The new function still vanishes at \(\beta\), a contradiction.
Pure even permutations take \(S\) to every \(k\)-subset, so conjugates of \(\beta\) supply at least one root for every such set, proving (8).

Moreover \(\beta\) cannot be torsion.
In a normal extension containing \(\beta\) the commutator subgroup of the inverse image of the pure \(A_b\) restricts onto \(A_b\) by simplicity and noncommutativity, and fixes all roots of unity there.
A lift of a single replacement fixing \(\beta\) gives the same contradiction.
The same replacement argument excludes any power of any original root by using a selected index different from its label and two unused positions avoiding that label.
Thus the cheap fraction has genuinely new zeros as well as the prescribed poles whenever \(k\ge3\).

<a id="content"></a>
## Why scaling cannot remove the logarithmic cost

Assume now \(\gcd_{i\in S}|w_i|=1\), allowing either sign and \(W=0\).
Define
\[
 C(U)=-\sum_{v\ {\rm finite}} d_v\log\|U\|_v,\qquad
 M=\lfloor(b-k)/2\rfloor,\qquad
 E(t)=\inf_{j\ge2,\ j\in\mathbb Z}
      \left(\frac{\log j}{j-1}+\frac{j+1}{3}t\right).
\]
Then
\[
            0\le C(U)\le (3+k/M)\,E(2n\mu/d).                         \tag{9}
\]
For positive weights and every \(\lambda\in\overline{\mathbb Q}^{\times}\), this yields
\[
 T(\lambda F)\ \ge\ \sum_{U(\beta)=0}h(\beta)
 =\mathbb E_\sigma m(U^\sigma)-C(U)
 \ \ge\ \log W-(3+k/M)E(2n\mu/d),                                    \tag{10}
\]
where multiplicities are included.
The first inequality follows by taking only the numerator in the local maxima and using [the sum of root heights](Yin_C_G0975_v2.md#height) over a field containing \(\lambda\).
The last bound uses the leading coefficient, and remains valid with \(\log|W|\) for signed weights with \(W\ne0\).
In particular \(C(U)=o(1)\) on shrinking records for all \(n=O(d)\), uniformly even for unbounded primitive weights since \(M\ge k\) and \(E(t)\to0\) as \(t\downarrow0\).

Fix two disjoint sets of \(M\) unused labels in this block and write \(y_1,\ldots,y_M\) and \(z_1,\ldots,z_M\) for the corresponding \(n\)-th powers.
Keep both sets fixed at every prime.
At a rational prime \(p\) at least one weight is a unit.
If there is just one such weight then \(W\) is a unit, so every \(v\mid p\) contributes zero to \(C(U)\).
Otherwise select two indices \(i,j\) whose weights are units, depending on \(p\) but common to all \(v\mid p\).
Replace \(a_i,a_j\) by \(y_l,z_m\), respectively, and call the resulting numerator \(U_{lm}\).
These replacements come from disjoint pure three-cycles, each using a second position in its own set of unused labels.
Hence for each fixed \(l,m\) the sum over \(v\mid p\) of \(-d_v\log\|U_{lm}\|_v\) equals that for \(U\).
We may average this equality over the two independent choices.

At one such \(v\) write \(q(x)=-\log|x|_v\), \(q(0)=+\infty\), and \(t_{lm}=-\log\|U_{lm}\|_v\).
All the points are units.
Evaluation at \(y_l\) in (5) gives
\[
     t_{lm}\le R_l+q(y_l-z_m),\qquad
     R_l=\sum_{h\in S\setminus\{i,j\}} q(y_l-a_h).
 \tag{11}
\]
At depth \(s>0\), \(t_{lm}\ge s\) requires
\[
 q\left(w_i y_l+w_j z_m+\sum_{h\in S\setminus\{i,j\}}w_h a_h\right)\ge s.
 \tag{12}
\]
Indeed the coefficients of degrees \(k\) and \(k-1\) are \(W\) and the displayed weighted sum minus \(W\) times the unweighted sum.

Count the pairs satisfying (12) with \(R_l\ge s\).
Group these eligible rows by the residue class of \(w_i y_l\) modulo the additive subgroup \(q(x)\ge s\), and all columns by the class of \(-w_j z_m-\sum_{h\ne i,j} w_h a_h\), with the sum over \(S\).
For a class with \(u\) eligible rows and \(v'\) columns the number of matches is bounded by
\[
         uv'\le u+u(u-1)+v'(v'-1),
\]
since it is at most \(\min(u,v')+\max(u,v')(\max(u,v')-1)\).
The two weights are units, so the last two terms count ordered pairs with equal residues of the corresponding powers.
Integrate over \(s>0\) to bound \(\sum_{l,m}\min(t_{lm},R_l)\), and use (11) for the excess.
This gives
\[
 \sum_{l,m}t_{lm}\ \le\
      \sum_{l,m}q(y_l-z_m)+\sum_l\sum_{h\in S}q(y_l-a_h)
      +\sum_{l\ne l'}q(y_l-y_{l'})
      +\sum_{m\ne m'}q(z_m-z_{m'}).
\]
The right side now uses the same points regardless of the choice of \(i,j\) at \(p\).
For distinct points \(x,x'\) occurring in any difference here, the quotient \(x/x'\) is a nontorsion unit of height at most \(2n\mu/d\).
The [cyclotomic norm estimate at order one](Yin_C_G0345_v730.md#statement) bounds the sum of \(d_v q(x-x')\) over all finite places by \(E(2n\mu/d)\).
Sum with these weights and divide by \(M^2\) to obtain (9).

<a id="limits"></a>
## Scope of the comparison

The [bounded height test for zeros](Yin_C_G0904_v287.md#simultaneous) related to the [rational function approach](../strategies/Yin_S_G0026.md#evaluation) applies to general numerators and denominators under its degree and height hypotheses.
A square root lower bound from a count of the prescribed poles alone fails by (5) and (6).
For products of factors using bounded numbers of labels, (2) requires no upper bound on degrees.
Formula (7) locates the failure of the mixed difference condition for the logarithmic derivative, and (8) exhibits the large degrees required by (4a).

The [test of integer divisors of separated sums](../strategies/Yin_S_G0037.md#separated-sums) uses the [separation condition](Yin_C_G0953_v1.md#bound) on differences of exponent vectors.
Two distinct terms of the weighted sum in (12) differ on just two positions.
Here two free positions and the value of the numerator at a pole suffice to bound the sum of the actual local common orders, including contributions above the same rational prime at different depths.
The [delayed Salem trace derivative](../ledger/Yin_L_G0480_v1.md#cost) instead pays logarithmic cost for an integral perturbation of the full trace polynomial.

In particular on a hypothetical shrinking Salem sequence the construction works with growing \(k\) irrespective of the single exterior root.
It gives no fraction with both zeros and poles confined to the original inverse pairs and cost \(o(\sqrt k)\).
The new zeros have high degree by (8), and their combined height already accounts for at least \(\log k-o(1)\) when every weight equals one and \(n=1\), by (10).
An argument using these zeros would need to exploit their arithmetic dependence on the prescribed poles beyond the count of either set.

## Assessment history

### Decision mixed

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:20 |
| status | proved |
| reason | I accept the bounds through (12) and the examples after correcting the description of the earlier comparison. Mixed differences force high-degree zeros for a small joint height on the stated pole sets. A logarithmic derivative can have low cost by creating precisely such zeros. Primitive weights give a uniform bound for the common finite contribution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed differences](#differences) | All results through (12), beginning with the bound for commuting actions, normalization, interpolation and sign averages. |
| argument | [Degree](#degree) | Abelian extensions, orbit dimensions, every admissible index in (4a), scalar uniformity and removal with multiplicity in (4b). |
| argument | [Derivative](#derivative) | All weights in (5), positive weights in (6), limiting bound and every subset in (7) for nonzero total weight. |
| argument | [Zeros](#zeros) | Signed weights, zero total, distinct selections and powers, (8), torsion and original powers. |
| argument | [Content](#content) | Primitive weights, all primes and depths, (9)–(12), arbitrary scalars and uniform limit. |
| argument | [Comparison](#limits) | Corrected attribution, scope of the zero and separation tests, Salem specialization and limits. |
| dependency | [Joint height](Yin_C_G0904_v282.md#statement) | Reduced pair, field invariance, scalar monomials and (2) for the nonmonomial edge quotient. |
| dependency | [Root sums](Yin_C_G0975_v2.md#height) | Formula (2), actual degree, multiplicities and normalization after extension. |
| support | [Fourth moments](Yin_C_G0973_v1.md#lower) | Comparison of sign expansions only, with the linear real constant checked directly. |
| dependency | [Pure actions](Yin_C_G0953_v1.md#inputs) | Power stability, orientations and three-cycles fixing all other roots. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict decrease, unit and reciprocal hypotheses, norm descent and all positive powers. |
| dependency | [Alternating blocks](Yin_C_G0345_v270.md#statement) | Bounded measure, original degree, common size and independent actions. |
| dependency | [Partition](Yin_C_G0345_v270.md#partition) | Large block sizes, simplicity and independent alternating factors. |
| dependency | [Reciprocal coordinates](Yin_C_G0904_v28.md#contraction) | Method of scaling and successive maximum principles, adapted to the joint integral. |
| dependency | [Finite norm](Yin_C_G0345_v730.md#statement) | Order one for units of infinite order, all finite places and height envelope. |
| support | [Disk count](Yin_C_G0980_v14.md#count) | Scope of the one-pair comparison. |
| support | [Zero count](Yin_C_G0904_v287.md#simultaneous) | Primitivity, degree and height bounds for each nonzero combination. |
| support | [Separation](Yin_C_G0953_v1.md#bound) | Failure of condition (1) for the exponent differences in (12). |
| support | [Trace cost](../ledger/Yin_L_G0480_v1.md#cost) | Logarithmic measure in (3) for comparable delay and trace degree, comparison only. |
| dependency | [Height conventions](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, root formula, zero roots and multiplicities. |
| dependency | [Boundary zeros](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered Jensen formula and integrable circle zeros. |
| review | [R2699](../audits/reviews/Yin_R_G2699_v1.md#finding) | Independent review of the order test, permutation dimensions, new zeros, all local depths and the limits of the comparison. |

## Current assessment

[Selected decision](#decision-mixed)
