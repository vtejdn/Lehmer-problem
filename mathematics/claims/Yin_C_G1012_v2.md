---
author: Yin
---

# Simultaneous constraints on the directions at positive rational nodes

<a id="origin"></a>
## The arithmetic question for a rational parametrization

On 31 December 2026 UTC I developed this project deduction as a delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [parametrization in S76](../strategies/Yin_S_G0076.md#mechanism) leads to [simultaneous equations at the nodes](../strategies/Yin_S_G0076.md#first).
The [bound in terms of edge paths](Yin_C_G0954_v1.md#width) motivates asking whether the number of directions can grow.
I take the equations as hypotheses and compare the two signs of every projected vector at every rational prime.
The same tree calculation controls the vertex coefficients of the primitive equation.

<a id="statement"></a>
## A bound for each real projection

Let \(r_1,\ldots,r_n\) be distinct positive rational numbers and let \(w_i=(a_i,b_i)\) be nonzero integer vectors spanning \(\mathbb R^2\).
A direction means the unoriented line \(\mathbb Rw_i\).
For positive \(x,y\) and distinct indices \(i,j\) put
\[
 q(x,y)=\frac{|x-y|}{x+y},\qquad
 q_{ij}=q(r_i,r_j)=\frac{A_{ij}}{B_{ij}},\qquad
 D_{ij}=\det(w_i,w_j),
\]
where \(A_{ij},B_{ij}\) are relatively prime positive integers.
Thus \(0<A_{ij}<B_{ij}\).
Assume
\[
              \prod_{j\ne i}q_{ij}^{D_{ij}}=1
                     \qquad(1\le i\le n).                         \tag{1}
\]
For every real linear functional \(\ell\) on \(\mathbb R^2\), write \(c_i=\ell(w_i)\).
With natural logarithms one has
\[
 \boxed{\displaystyle
 \sum_{\substack{i<j,\ c_i c_j<0\\ D_{ij}\ne0}}
 |c_i c_j|\log\frac{B_{ij}}{A_{ij}}
 \ \le\
 \sum_{\substack{i<j,\ c_i c_j<0\\ D_{ij}=0}}
 |c_i c_j|\log A_{ij}.}                                           \tag{2}
\]
At least two distinct directions must each contain a pair \(w_i,w_j\) with \(w_j\) a negative multiple of \(w_i\) and \(A_{ij}>1\).
In particular, pairwise distinct directions are impossible.
At a single prime the valuation equations (3) imply the local inequality (8) and collinearity of the slopes out of each disc whose voltage is nonzero.
The [example at the prime three](#return) shows that the latter conclusion can fail for slopes farther down the tree after the voltage returns to zero.

Consider also \(k\ge2\) pairs of nodes \(x_i,y_i\) with vectors \(u_i,-u_i\), respectively, where the \(k\) lines \(\mathbb Ru_i\) are distinct and all \(2k\) nodes satisfy the conditions above.
Equation (1) is impossible if all products \(x_i y_i\) coincide, or if \(k\ge3\) and all but one coincide.
The [separated pairs below](#separated) satisfy (2) for every projection with arbitrarily many directions and fail (1).

For the conclusions about the curve, set
\[
 h_i(t)=\frac{t-r_i}{t+r_i},\qquad
 f(t)=\prod_i h_i(t)^{a_i},\qquad
 g(t)=\prod_i h_i(t)^{b_i}.
\]
Let \(F(X,Y)\) be the primitive integral irreducible equation of \((f,g)\), with any Laurent monomial factor removed.
Under (1) the Newton polygon of \(F\) has dimension two and its inward normal rays at the edges are exactly the rays of the vectors \(\pm w_i\).
Every vertex coefficient is \(1\) or \(-1\).
Each edge polynomial is, up to a sign and a Laurent monomial,
\[
                 (U-1)^e(U+1)^d,\qquad e,d\ge0,\quad e+d>0,
\]
where \(U\) is a monomial in a primitive lattice direction along the edge and \(e,d\) are integers.
Every nonempty proper face therefore has logarithmic Mahler measure zero.

<a id="tree"></a>
## Slopes and voltages on the residue discs

We can multiply all \(r_i\) by a common positive integer to make them integral.
This preserves \(q_{ij}\) and amounts to scaling the parameter \(t\) by the same factor.
For a rational prime \(p\) use the additive valuation \(v_p(p)=1\) and put \(\nu_{ij}=v_p(q_{ij})\).
Unique factorization of positive rationals makes (1) equivalent to
\[
                   \sum_{j\ne i}\nu_{ij}D_{ij}=0                   \tag{3}
\]
for every \(i\) at every \(p\).
We first assume (3) at a single prime.

**Definition.**
Put a vector \(s_z\) at each point of \(Z=\{\pm r_i\}\), with \(s_{r_i}=w_i\) and \(s_{-r_i}=-w_i\).
Choose an integer \(N\) larger than all \(v_p(z-z')\) for distinct \(z,z'\in Z\).
At depth \(j=0,\ldots,N\) take the nonempty intersections of \(Z\) with the residue classes modulo \(p^j\), retaining the depth even when the intersection is unchanged.
Connect each such disc to its parent at the preceding depth by an edge of length one.
The root is \(Z\), and each leaf at depth \(N\) contains one point.
For a disc \(C\) put \(W_C=\sum_{z\in C}s_z\).
The vector voltage \(V\) starts at zero at the root and has constant slope \(W_C\) along the edge from the parent to \(C\).

The paths of distinct \(z,z'\) share length \(v_p(z-z')\).
Writing \(V_z\) for the leaf value gives
\[
 V_{r_i}=(N-v_p(2r_i))w_i+\sum_{j\ne i}\nu_{ij}w_j,\qquad
 V_{-r_i}=-V_{r_i}.
\]
By (3) the sum is collinear with \(w_i\) and independent of \(N\).
We take \(N\) large enough that \(V_z=\lambda_z s_z\) with \(\lambda_z>0\) at every leaf.
Any further increase of \(N\) preserves this property.

For every disc \(C\), summing the leaf determinants below it gives
\[
 0=\sum_{z\in C}\det(s_z,V_z)
   =\det(W_C,V_C)+
     \sum_{E\text{ strictly below }C}\det(W_E,W_E).
\]
Indeed each edge below \(C\) contributes its slope once for each leaf below that edge.
Thus \(\det(W_C,V_C)=0\), and each child \(E\) of \(C\) satisfies \(\det(W_E,V_C)=0\) since \(V_E=V_C+W_E\).

Subdivide an edge at any isolated interior zero of \(V\).
An edge with both endpoints zero has zero voltage throughout.
On each connected component of the set where \(V\ne0\) the values lie on one oriented ray, since on an edge the endpoints are collinear and a change of sign passes through zero.
The leaf vectors in that component point along this same ray.

Every such component contains a leaf.
At each internal vertex other than the root the incoming slope is the sum of the outgoing slopes.
Thus the voltage there is the average of its neighbouring values with weights proportional to the reciprocals of the edge lengths.
This holds also after subdivision.
If a component had no leaf, choose a linear functional positive on its ray.
The positive maximum of the projected voltage on its closure would propagate to all neighbours of a maximizing vertex and hence along a path to the zero boundary, a contradiction.

<a id="return"></a>
## A return to zero at the prime three

Take \(r=(1,4,13)\) and \(w_1=(-2,-2),\ w_2=(1,0),\ w_3=(0,1)\).
The ratios \(q_{12},q_{13},q_{23}\) are \(3/5,6/7,9/17\), with valuations \(1,1,2\) at \(3\).
The corresponding determinants are \(2,-2,1\), so the three sums in (3) are \(2-2,-2+2,2-2\).
The disc \(1\bmod 3\) has voltage \((-1,-1)\).
Its child \(4\bmod 9\) contains \(4,13\) and has slope \((1,1)\), so its voltage is zero.
The two subsequent leaf directions are independent.
This disproves the assertion that (3) at one prime forces all descendants of a disc with nonzero voltage to be collinear.
The first product in (1) equals \((7/10)^2\), so this is a local example.

<a id="energy"></a>
## Comparing two sets of grounded vertices

Keep the subdivided tree and let \(B\) be a set of vertices containing the root and no leaf.
Grounding \(B\) means requiring a scalar function \(U\) on the vertices to vanish on \(B\).
For a real vector \(y=(y_z)_{z\in Z}\) define
\[
 Q_B(y)=\max_{U|_B=0}
 \left(2\sum_{z\in Z}y_z U_z
       -\sum_{\{v,w\}}\frac{(U_v-U_w)^2}{L_{vw}}\right),           \tag{4}
\]
where the second sum runs over unordered edges of lengths \(L_{vw}>0\).
The sum of squares is positive definite on the allowed functions, since equality to zero forces a constant function vanishing at the root.
Consequently the maximum exists and is unique by completing the square.
The equations for the maximizing function at vertices \(v\notin B\) are
\[
 \sum_{w\sim v}\frac{U_v-U_w}{L_{vw}}=
 \begin{cases} y_z &\text{if }v\text{ is the leaf }z,\\
                0 &\text{otherwise}.
 \end{cases}                                                       \tag{5}
\]
Write \(G_B\) for the linear map from \(y\) to the leaf values of this solution.
It is symmetric since it is the leaf submatrix of the inverse of the symmetric positive definite matrix in (5).
Multiplying (5) by \(U_v\) and summing gives the sum of squares in (4) equal to \(\sum_z y_z U_z\).
Hence \(Q_B(y)=y^{\mathsf T}G_B y\).

With just the root grounded write \(G\) for this matrix.
For a source \(1\) at \(z'\) and zero at all other leaves, the solution at \(v\) is the common length of the paths from the root to \(v\) and \(z'\).
Its slope is one along the path to \(z'\) and zero elsewhere, verifying (5).
In particular \(G_{zz}=N\) and \(G_{zz'}=v_p(z-z')\) for distinct leaves.

Now ground every vertex with vector voltage zero and denote the matrix by \(G_0\).
Formula (4) gives \(y^{\mathsf T}G y\ge y^{\mathsf T}G_0 y\) for every \(y\).
For \(x_z=\ell(s_z)\) the solution with just the root grounded is \(\ell(V)\), by the slope sums and the slope on each terminal edge.
It already vanishes at the additional grounds, so \(G_0 x=G x\).

For a single positive unit source the solution of (5) is nonnegative.
A negative minimum at a free vertex would force equality at all neighbours by (5), or contradict (5) at the source.
Propagation to a grounded vertex excludes that minimum.
The solution vanishes on components separated from the source by grounds, by the zero equations there and uniqueness.
Adding grounds can only decrease the solution pointwise, since the old solution minus the new one is nonnegative on the new boundary and satisfies the zero equations elsewhere.
The same minimum argument applies to this difference.
Thus \((G_0)_{zz'}\) is nonnegative and can be nonzero only for leaves whose vectors lie on the same oriented ray.

For \(i\ne j\) put \(d_+=v_p(r_i+r_j)\) and \(d_-=v_p(r_i-r_j)\).
The paths to \(r_i,-r_j\) coincide up to depth \(d_+\).
Their common vertex at depth \(m=\min(d_+,d_-)\) is grounded.
Indeed \(2r_i\) is divisible by \(p^m\), so the residue class of \(r_i\) and every ancestor are invariant under negation.
Their slopes vanish by cancellation of opposite charges, giving voltage zero at depth \(m\).
Grounding just the root and that vertex gives common length \(d_+-m\) for this pair, by the path calculation on the subtree starting at that vertex.
This covers \(m=0\) and \(p=2\).
Consequently
\[
  0\le (G_0)_{r_i,-r_j},\ (G_0)_{-r_i,r_j}
       \le d_+-m=[-\nu_{ij}]_+,\qquad [x]_+=\max(x,0).             \tag{6}
\]

<a id="sum"></a>
## Summing the local inequalities

Take \(x_{\pm r_i}=\pm c_i\) as above and \(y_{\pm r_i}=\pm|c_i|\).
We have
\[
 y^{\mathsf T}G y-x^{\mathsf T}G x
 \ \ge\ y^{\mathsf T}G_0 y-x^{\mathsf T}G_0 x.                     \tag{7}
\]
In each difference the terms for a single index \(i\), including the entries joining \(r_i\) and \(-r_i\), cancel.
For \(i<j\) and signs \(\sigma,\tau\in\{1,-1\}\) the change in the product of the two source values at \(\sigma r_i,\tau r_j\) is
\(\sigma\tau(|c_i c_j|-c_i c_j)\).
It vanishes whenever \(c_i c_j\ge0\), including every zero projection.
For \(c_i c_j<0\), the two equal-sign choices each contribute \(2|c_i c_j|d_-\) on the left before reversing the order of the leaves.
The two opposite-sign choices each contribute \(-2|c_i c_j|d_+\).
Counting both orders gives \(8|c_i c_j|\nu_{ij}\).

On the right of (7) the equal-sign terms are nonnegative.
An opposite-sign entry can contribute only if \(w_i,-w_j\) point along the same ray, which requires \(D_{ij}=0\).
By (6) the two opposite-sign choices in both orders contribute at least \(-8|c_i c_j|[-\nu_{ij}]_+\) in total.
After division by eight, (7) yields
\[
 \sum_{\substack{i<j,\ c_i c_j<0\\D_{ij}\ne0}} |c_i c_j|\nu_{ij}
 +\sum_{\substack{i<j,\ c_i c_j<0\\D_{ij}=0}} |c_i c_j|[\nu_{ij}]_+
 \ \ge\ 0.                                                        \tag{8}
\]
Here \(\nu+[-\nu]_+=[\nu]_+\).
Multiplication by \(\log p\) and summation over primes replace \(\nu_{ij}\) by \(\log(A_{ij}/B_{ij})\) and \([\nu_{ij}]_+\) by \(\log A_{ij}\).
Only finitely many primes contribute.
This proves (2).

<a id="lines"></a>
## Two directions must each contain opposite vectors

Suppose at most one line contains antiparallel vectors with \(A_{ij}>1\).
Choose that line \(L\) if it exists and any represented line otherwise.
If at least three lines are represented, take a nonzero \(\ell\) with kernel \(L\).
The right side of (2) is zero.
For an index \(i\) on \(L\), the form \(w\mapsto\det(w_i,w)\) is a nonzero multiple of \(\ell\).
Taking logarithms in its row of (1) gives
\[
                 \sum_{j\ne i}c_j\log(B_{ij}/A_{ij})=0.
\]
Every logarithmic weight is positive, so among the nonzero projections both signs occur.
They occur across at least one pair of distinct lines, since otherwise all vectors of either sign would be parallel to a fixed vector of the other sign.
This contradicts (2).

If exactly two lines occur, a row from each line in (1) forces the vectors on the other line to occur in both orientations by the same logarithm argument.
Choose a basis \(u,v\) along \(L\) and the other line.
Set \(\ell(u)=\varepsilon>0\) and \(\ell(v)=1\).
The left side of (2) is a positive constant times \(\varepsilon\), since a pair on distinct lines has opposite projections for at least one choice of the two vectors.
The right side is a fixed nonnegative constant times \(\varepsilon^2\).
Letting \(\varepsilon\) decrease to zero gives the remaining contradiction.

<a id="pairs"></a>
## Opposite pairs with a common product and one possible exception

First suppose \(x_i y_i=C\) for all \(i\).
Interchange the nodes and negate the corresponding \(u_i\) as needed so that \(x_i>\sqrt C\).
The numbers \(s_i=x_i-C/x_i\) are positive rational and distinct by strict increase.
For \(i\ne j\),
\[
 \frac{q(x_i,x_j)}{q(x_i,C/x_j)}
 =\frac{|x_i-x_j|(x_ix_j+C)}{(x_i+x_j)(x_ix_j-C)}
 =q(s_i,s_j).
\]
In the row at \(x_i\) the exponent for \(y_i\) is zero and those for \(x_j,y_j\) are opposite.
Thus (1) gives the same system on \(s_i,u_i\), contradicting the [requirement on two directions](#lines).

Next suppose exactly one pair, indexed by \(j\), has product different from \(C\), with at least two other pairs.
For each \(i\ne j\) write
\[
 T(t)=t+C/t,\qquad
 H_i(t)=\frac{(t-x_i)(t-y_i)}{(t+x_i)(t+y_i)}
       =\frac{T(t)-(x_i+y_i)}{T(t)+(x_i+y_i)}.
\]
Divide the row at \(x_i\) by that at \(y_i\).
For each \(l\ne i\) the resulting factor is
\[
             \left|\frac{H_i(x_l)}{H_i(y_l)}\right|^{\det(u_i,u_l)}.
\]
All values here are finite and nonzero by distinctness and positivity.
For \(l\ne i,j\) the factor is one because \(T(x_l)=T(y_l)\).
Thus \(|H_i(x_j)|=|H_i(y_j)|\), since the remaining determinant is nonzero.
We have \(T(x_j)-T(y_j)=(x_j-y_j)(1-C/(x_j y_j))\ne0\).
The map \(z\mapsto(z-a)/(z+a)\) is injective for \(z>0\) and \(a=x_i+y_i>0\), so the two values of \(H_i\) must be negatives.
Cross multiplication gives
\[
                         (x_i+y_i)^2=T(x_j)T(y_j).
\]
All pairs of product \(C\) would have the same positive sum and hence the same two roots of a monic quadratic, a contradiction.

<a id="separated"></a>
## Separated pairs that satisfy the bound

For every \(k\ge2\) take \(M=2\cdot7^{k-1}\) and
\[
 u_i=(1,i),\qquad x_i=4^i,\qquad y_i=4^i(2+1/M)
                  \qquad (1\le i\le k).
\]
Use vectors \(u_i,-u_i\) at \(x_i,y_i\).
The larger of two nodes from different pairs is at least \(4/3\) times the smaller, so their ratio \(q\) is at least \(1/7\).
Within a pair \(q=(M+1)/(3M+1)\), whose reduced numerator is at least \((M+1)/2\) because the common divisor divides \(2\).
Write \(z_i=\ell(u_i)\).
For \(i<j\) with \(z_i z_j\ne0\), exactly two of the four choices across the pairs have opposite projected signs.
When \(z_i z_j=0\) all four contributions vanish.
The left side of (2) is at most
\[
          2\log 7\sum_{i<j}|z_i z_j|
          \le (k-1)\log 7\sum_i z_i^2
\]
by \(2|z_i z_j|\le z_i^2+z_j^2\).
The right side is at least this last expression by the within-pair numerator bound, also when some \(z_i=0\).
Yet the row at \(x_1\) in (1) has product
\[
            \prod_{j=2}^k
             \left(\frac{q(x_1,x_j)}{q(x_1,y_j)}\right)^{j-1}<1,
\]
since \(x_1<x_j<y_j\) and \(q(x_1,t)\) is strictly increasing for \(t>x_1\).

<a id="equation"></a>
## The primitive equation in monomial coordinates

We now prove the assertions about \(F\).
Use any monomial coordinates \(U,V\) on \(X,Y\) whose integer exponent matrix has determinant \(\pm1\), including the original coordinates.
Write \(\phi(t),\psi(t)\) for their values at \(f(t),g(t)\).
For \((a,b)\ne(0,0)\), the order of \(f^a g^b\) at \(r_i\) is \((a,b)\cdot w_i\), nonzero for some \(i\) by the spanning condition.
Thus every such monomial is nonconstant.

For clarity, the substitution map
\[
             \mathbb Q[U,V]\longrightarrow\mathbb Q(t),
             \qquad U\mapsto\phi(t),\quad V\mapsto\psi(t)
\]
has kernel generated by one polynomial \(H\).
Indeed \(t\) is algebraic over \(\mathbb Q(\phi)\) because a coprime expression \(\phi=P(t)/Q(t)\) gives the nonzero polynomial \(P(T)-\phi Q(T)\) with root \(t\).
Thus \(\phi\) is transcendental over \(\mathbb Q\) and \(\psi\) is algebraic over \(\mathbb Q(\phi)\).
Identify \(\mathbb Q(U)\) with \(\mathbb Q(\phi)\), clear the denominators of the minimal polynomial of \(\psi\) and remove the common content in \(\mathbb Q[U]\) to obtain \(H\).
Any polynomial \(P\) in the kernel satisfies \(D P=H K\) for \(0\ne D\in\mathbb Q[U]\) and \(K\in\mathbb Q[U,V]\), by division over \(\mathbb Q(U)\).
For each irreducible divisor of \(D\), reduction modulo that divisor leaves \(H\) nonzero and forces \(K\) to reduce to zero.
Successive cancellation gives \(H\mid P\) over \(\mathbb Q[U,V]\).
This is the primitive polynomial argument of [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) over the polynomial ring in \(U\).
We use polynomial division over fields and the polynomial identity for coprime pairs as in [Hun74, III.3.9 and III.3.11, pp. 139–140](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals).

The kernel is prime because its image lies in a field, so \(H\) is irreducible.
Neither variable divides \(H\), since both images are nonzero.
Choose its rational scalar to make its integer coefficients primitive.
The same polynomial generates the kernel after adjoining the inverse variables, as one sees by clearing a monomial in each relation.
The inverse integer matrix gives the inverse Laurent substitution.
Consequently \(H\) is the transform of \(F\) up to a sign and a monomial.
Indeed two generators differ by a Laurent unit, which is a scalar times a monomial because the widths in each variable add under multiplication by the nonvanishing of the extreme coefficient products.
The exponent map is injective, so primitivity forces the scalar to be a sign.
The support of \(F\) spans a polygon of dimension two, since support on a line would give a polynomial relation over \(\mathbb Q\) on a single nonconstant monomial after clearing a Laurent monomial.
Such a monomial is transcendental by the same argument as for \(\phi\).

<a id="lift"></a>
## Lifting finite points to the projective parameter

Let \(K\) be a field of characteristic zero and let \(\xi,\eta\in K\) satisfy \(H(\xi,\eta)=0\).
We show that there is a point of the projective parameter line over a finite extension of \(K\) at which \(\phi,\psi\) are regular with values \(\xi,\eta\).
This includes a zero value of either coordinate and applies separately in each monomial chart.

Choose a rational \(t_0\) at which both functions are finite and \(\phi(t_0)\ne\xi\).
Only finitely many rational points are excluded since the functions are nonconstant.
Use \(t=t_0+1/s\) and write \(\phi=P(s)/Q(s),\ \psi=R(s)/S(s)\) with coprime numerator and denominator in each pair over \(\mathbb Q\).
Here \(s=0\) represents \(t=\infty\), and \(s=\infty\) represents \(t_0\).
Let \(m=\max(\deg P,\deg Q)>0\).
Since \(\phi(t_0)\) is finite, \(\deg Q=m\), and the coefficient \(L(U)\) of \(s^m\) in \(P-UQ\) satisfies \(L(\xi)\ne0\).

For the \(m\) roots \(\theta\) of \(P-UQ\) counted with multiplicity in a splitting field over \(\mathbb Q(U)\), form
\[
                 \prod_\theta (R(\theta)-V S(\theta)).
\]
This is the product in [Mil22, Proposition 4.35(b), p. 72](../literature/pdf/Mil22.pdf#page=82) for the monic first polynomial \((P-UQ)/L(U)\).
For the specialization argument, the product is symmetric in the roots over \(\mathbb Q[V]\).
By [Mil22, Theorem 5.36, pp. 99–100](../audits/literature/Mil22/readme.md#symmetric) it is a polynomial over that ring in their elementary symmetric functions.
These are the signed coefficients of the monic polynomial, so multiplying by \(L(U)^M\) for some integer \(M\ge0\) gives \(J(U,V)\in\mathbb Q[U,V]\).
The same formula computes \(J\) after each substitution with \(L(U)\ne0\), including multiple roots.
We use [Mil22, Proposition 2.7, p. 31](../audits/literature/Mil22/readme.md#finite-splitting-field) for finite splitting fields here and below.
I checked the statements in the 2022 Kea Books edition, including the coefficient ring in Theorem 5.36, and use them at statement scope.

At \(U=\phi,\ V=\psi\) the leading coefficient is nonzero and one root is \(s\) itself, making the corresponding factor zero.
Thus \(H\mid J\) by the kernel calculation.
At \((\xi,\eta)\) it follows that \(J(\xi,\eta)=0\), with \(L(\xi)\ne0\).
A root \(s_*\) of \(P-\xi Q\) in its finite splitting field over \(K\) therefore satisfies \(R(s_*)-\eta S(s_*)=0\).
Coprimality in each pair ensures both denominators are nonzero there, since a polynomial combination equal to one remains so over the extension.
This proves the lifting assertion, including the case \(s_*=0\).

<a id="values"></a>
## Valuations at points of the torus

Fix \(p\).
On any finite extension \(K\) of \(\mathbb Q_p\) use the unique extended valuation \(v\) with \(v(p)=1\).
The [finite extension argument in C944 v15](Yin_C_G0944_v15.md#valuation) applies to the complete discretely valued field \(\mathbb Q_p\) of characteristic zero and gives \(v(x)=v_p(N_{K/\mathbb Q_p}x)/[K:\mathbb Q_p]\) for \(x\ne0\).
Uniqueness gives compatibility on passing to a further finite extension.

For \(\xi,\eta\in K^\times\) with \(F(\xi,\eta)=0\), [lift the point](#lift) in the original coordinates.
At \(t=\infty\) both function values are one.
No \(t=\pm r_i\) can occur, since the two orders there form the nonzero vector \(\pm w_i\) and both required values are finite and nonzero.
At any remaining parameter the vector of valuations is
\[
              (v(\xi),v(\eta))=\sum_{z\in Z}s_z v(t-z).             \tag{9}
\]
As in the [tree calculation](#tree), use the simultaneously scaled integral nodes and parameter.
If \(v(t)<0\), every term \(v(t-z)\) equals \(v(t)\) and the vector is zero.
Otherwise choose \(z_*\in Z\) maximizing \(D=v(t-z_*)\), which is finite and nonnegative.
For \(z\ne z_*\) one has
\[
                    v(t-z)=\min(D,v_p(z-z_*)).
\]
Unequal valuations give the equality directly, and in the equal case the lower bound \(D\) and maximality of \(D\) agree.
Take the leaf depth \(N>D\) large enough for positive leaf factors.
The vector in (9) is exactly the voltage at depth \(D\) on the path to \(z_*\), since each \(s_z\) contributes along its common path up to that depth.
Linear interpolation covers nonintegral \(D\).
Each nonzero component contains a leaf on its ray, so
\[
                    (v(\xi),v(\eta))\in\bigcup_i\mathbb R w_i.      \tag{10}
\]

<a id="vertices"></a>
## The coefficient at each vertex

Fix a vertex of the Newton polygon of \(F\).
Choose an integral vector \((a,b)\) whose dot product has its strict maximum there, separates all support points and lies on none of the lines \(\mathbb Rw_i\).
The open cone between the two outward normals at the vertex gives the strict maximum.
Deleting the finitely many lines of ties and forbidden directions leaves an open set containing a rational vector, which we can scale to an integral one.

Multiply \(F(T^a,T^b)\) by a power of \(T\) so that its least exponent is zero.
The resulting polynomial has nonzero constant term and its leading coefficient is the chosen vertex coefficient.
It retains every coefficient of \(F\) without collisions.
If \(p\) divides the leading coefficient, some other coefficient is a \(p\)-adic unit by primitivity.
Split the polynomial over a finite extension of \(\mathbb Q_p\) with the valuation used in (9).
If all roots had nonnegative valuation, every coefficient divided by the leading coefficient would have nonnegative valuation by the elementary symmetric expressions.
Thus there is a root \(\rho\ne0\) with \(v(\rho)<0\).
The finite nonzero coordinates \((\rho^a,\rho^b)\) give a zero of \(F\) in the torus with valuation vector \(v(\rho)(a,b)\), contradicting (10).
No prime divides the chosen coefficient, proving the vertex assertion.

<a id="faces"></a>
## Roots of the edge polynomials

For a primitive inward normal \(\mathbf n=(h,k)\) choose integers \(a,b\) with \(ah+bk=1\) and take
\[
                     U=X^{-k}Y^h,\qquad V=X^aY^b.
\]
The determinant of the exponent matrix is \(-1\).
In these coordinates the \(V\)-exponent of a monomial is the dot product of its original exponent with \(\mathbf n\).
After shifting both least exponents to zero, \(H(U,0)\) therefore represents the minimizing face.
For an edge, remove its lowest power of \(U\) to obtain a polynomial of positive degree with nonzero constant term.
For any root \(\xi\) in a splitting field over \(\mathbb Q\), apply the [lifting argument](#lift) at \((\xi,0)\) for the functions \(\phi=f^{-k}g^h,\ \psi=f^a g^b\).

Since \(\psi\) vanishes there, the parameter must be \(t=\sigma r_i\) for some \(\sigma\in\{1,-1\}\).
The values at infinity are one and all factors are finite and nonzero away from the marked points.
The order of \(\phi\) is zero since \(\xi\ne0\), while that of \(\psi\) is positive.
Thus \(\sigma w_i=m\mathbf n\) with the positive integer \(m=\operatorname{ord}_{\sigma r_i}\psi\).
The exponent of \(h_i\) in \(\phi\) vanishes, and all its remaining factors have rational values there.
In particular \(\xi\) is rational, and \(h_j(-r_i)=1/h_j(r_i)\) for \(j\ne i\) gives
\[
 |\xi|=\prod_{j\ne i}q_{ij}^{\sigma\det(\mathbf n,w_j)}
       =\left(\prod_{j\ne i}q_{ij}^{D_{ij}}\right)^{1/m}=1.
\]
Every such root is \(1\) or \(-1\).
The leading coefficient of the edge polynomial is a vertex coefficient, so the claimed factorization follows with all multiplicities.

Conversely, choose \(\mathbf n\) primitive along any ray of \(\sigma w_i\) and use the same coordinates.
Then \(\phi\) has order zero and \(\psi\) has positive order at \(\sigma r_i\).
Evaluating the identity \(H(\phi,\psi)=0\) there gives a nonzero root of \(H(U,0)\).
This face cannot be a single vertex, so it is an edge with the prescribed normal.

For the measure conclusion use [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the natural logarithm integrated against Haar probability.
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including integrability at circle zeros.
After removal of the monomial, the leading coefficient has modulus one and all roots have modulus one, so the integral in \(U\) is zero.
The same integral results on the two-dimensional torus because fixing one coordinate and varying the other with nonzero exponent in \(U\) gives a rotation of a nonzero integer power of a uniform circle variable.
This holds also for the absolute value of the logarithm, justifying the iterated integral.
Vertex monomials have modulus one everywhere on the torus.

<a id="limits"></a>
## What remains for the construction

The local return to zero rules out propagation of collinearity through every descendant using only one prime.
The separated pairs show that (2) alone permits arbitrarily many directions.
For opposite pairs with two distinct products each occurring at least twice, the division of rows in the [common product argument](#pairs) leaves interactions with the entire other class.
Whether (1) can hold with unboundedly many directions remains unresolved here.
The face calculation gives no upper estimate tending to zero for the logarithmic Mahler measure of the full equation and supplies no sequence of positive measures tending to zero.

## Assessment history

### Decision rational-directions

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:11 |
| status | proved |
| reason | I adopt the simultaneous projection inequality and all conditional conclusions in the statement after R3058. I checked the ground at each return to zero, the admissible sign changes, the two opposite pair restrictions, and how the torus points lift after monomial coordinate changes. The example at three concerns a single prime. The separated examples satisfy the projection inequality alone. The conditional vertex and edge assertions still require the simultaneous equations throughout. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1012 v2](#statement) | At least two directions must carry opposite vectors of the specified arithmetic type. A common pair product or a single exception cannot realize the proposed pairing. The identities also force unit vertices and zero measure on each proper face. |
| argument | [Residue discs](#tree) | Conservation and the local slope restriction. |
| argument | [Return to zero](#return) | Failure of collinearity for more distant descendants. |
| argument | [Grounded trees](#energy) | The two quadratic forms. |
| argument | [Global inequality](#sum) | The product formula for node ratios. |
| argument | [Opposite vectors](#lines) | Two directions with positive numerator cost. |
| argument | [Paired nodes](#pairs) | Exclusion at a common product and one exception. |
| argument | [Separated examples](#separated) | Why the projected inequality alone is insufficient. |
| argument | [Monomial coordinates](#equation) | Primitive torus equation. |
| argument | [Projective parameter](#lift) | Realization of a finite torus point. |
| argument | [Valuations](#values) | Image directions on the tree. |
| argument | [Vertex units](#vertices) | Primitive equation and valuation test. |
| argument | [Edge roots](#faces) | Which binomials occur on a face. |
| argument | [Scope](#limits) | Uncontrolled direction counts and remaining integral. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products. |
| dependency | [Hun74 U007](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Principal ideal calculation. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates. |
| dependency | [C944 v15](Yin_C_G0944_v15.md#valuation) | Valuation extension. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable mean. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| support | [C954 v1](Yin_C_G0954_v1.md#width) | Need for growing numbers of directions. |
| review | [R3058](../audits/reviews/Yin_R_G3058_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rational-directions)
