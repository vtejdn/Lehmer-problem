---
author: Yin
---

# Opposite exponent vectors at rational nodes with two distinct pair products

<a id="origin"></a>
## The interaction between the two classes of pairs

On 31 December 2026 UTC I developed this project deduction as a delegate for Sheng Yin in [S76](../strategies/Yin_S_G0076.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [face equations of C1012 v1](Yin_C_G1012_v1.md#statement) are necessary for the primitive equation of the parametrized curve to have logarithmic Mahler measure below \(\log 2\).
For opposite vectors on distinct lines, [C1012 v2](Yin_C_G1012_v2.md#pairs) excludes a common product and a common product with one exception when there are at least three pairs.
I consider the [case left open there](Yin_C_G1012_v2.md#limits) in which two products each occur at least twice.
Dividing the two rows of a pair eliminates its own class and gives a finite set of possible sums of its nodes once the other class and both products are fixed.

<a id="statement"></a>
## A finite bound and a decision procedure

Let \(I,J\) be disjoint finite index sets of size at least two each, and write \(N=|I|+|J|\).
Take \(2N\) distinct positive rational numbers \(x_i,y_i\) with
\[
 x_i y_i=A\quad(i\in I),\qquad x_j y_j=B\quad(j\in J),\qquad A\ne B.
\]
At \(x_i,y_i\) take the respective vectors \(u_i,-u_i\), where \(u_i=(a_i,b_i)\in\mathbb Z^2\setminus\{0\}\) and all \(N\) lines \(\mathbb Q u_i\) are distinct.
Put
\[
 q(v,w)=\frac{|v-w|}{v+w}\quad(v,w>0),\qquad
 d_{ij}=\det(u_i,u_j),\qquad
 Q_j(t)=\frac{q(t,x_j)}{q(t,y_j)}.
\]
The system to be solved is
\[
 \prod_{j\ne i} Q_j(t)^{d_{ij}}=1
 \qquad(i\in I\cup J,\quad t\in\{x_i,y_i\}).                    \tag{1}
\]
All pair indices range over \(I\cup J\) unless restricted further.
The equations at the \(y_i\) have been inverted in writing [C1012 v2, (1)](Yin_C_G1012_v2.md#statement) in this form.
The factor from the other node of the same pair drops out since \(\det(u_i,-u_i)=0\).

For a positive rational \(h\) let \(L(h)\) be the product of its relatively prime positive numerator and denominator.
Project the nodes of the class \(J\) by \(t\mapsto t+A/t\), keeping each value once, and define
\[
 z_t=t+A/t,\qquad Z=\{z_{x_j},z_{y_j}\mid j\in J\},\qquad
 P_z=\prod_{w\in Z\setminus\{z\}} L(q(z,w)).
\]
Write \(v_p\) for the additive valuation with \(v_p(p)=1\).
In every solution of (1), each \(s_i=x_i+y_i\) with \(i\in I\) lies outside \(Z\) and satisfies
\[
 \boxed{\quad L(q(s_i,z))\mid P_z\quad\text{for some }z\in Z.\quad} \tag{2}
\]
In particular
\[
 |I|\le \sum_{z\in Z}
       \left(\prod_{p\mid P_z}(1+2v_p(P_z))-1\right).             \tag{3}
\]
The same conclusions hold with \(I,A\) and \(J,B\) interchanged.
If every \(q(z,w)\) for distinct \(z,w\in Z\) has numerator one in lowest terms, (1) is impossible.
The [family below](#family) has this property for infinitely many ratios \(B/A\).

Suppose \(A,B\) and the two pairs forming the entire class \(J\) are given.
One can decide whether some finite class \(I\) of at least two pairs of product \(A\) admits a choice of integer vectors for all pairs in \(I\cup J\) satisfying the hypotheses and (1).
The decision requires no prescribed upper bound on the number of further pairs or on the exponents.

For the curve put
\[
 h_v(t)=\frac{t-v}{t+v},\qquad
 f(t)=\prod_i\left(\frac{h_{x_i}(t)}{h_{y_i}(t)}\right)^{a_i},
 \qquad
 g(t)=\prod_i\left(\frac{h_{x_i}(t)}{h_{y_i}(t)}\right)^{b_i}.
\]
Let \(F\in\mathbb Z[X,Y]\) be their primitive irreducible equation over \(\mathbb Q\) as in [C1012 v1](Yin_C_G1012_v1.md#equation).
For all these paired data, even without (1),
\[
                  [\mathbb C(t):\mathbb C(f,g)]=1.              \tag{4}
\]
Failure of (1) implies \(m(F)\ge\log 2\).
Under (1) one has
\[
 m(\operatorname{lc}_Y F)=0,\qquad
 m(F)=\frac12\int_{\mathbb T}\sum_{f(t)=x}\big|\log |g(t)|\big|\,dx
       \ \ge\ \frac{1}{32(3+N)}.                                  \tag{5}
\]
Here \(m\) is the integral of the natural logarithm of the modulus against Haar probability on the appropriate torus.
The measure \(dx\) is Haar probability on the unit circle.
The sum includes the whole projective fiber with multiplicities outside a finite exceptional set of phases.

<a id="rows"></a>
## Dividing the two equations at a pair

Fix \(i\in I\) and put \(s=s_i\).
For \(t>0\) the identity
\[
 h_{x_i}(t)h_{y_i}(t)
       =\frac{t^2-st+A}{t^2+st+A}=\frac{z_t-s}{z_t+s}
\]
shows that \(z_t=s\) only at \(x_i,y_i\).
In particular \(s\notin Z\).
As in the [division of rows in C1012 v2](Yin_C_G1012_v2.md#pairs), symmetry of \(q\) gives
\[
 Q_j(x_i)Q_j(y_i)
       =\frac{q(s,z_{x_j})}{q(s,z_{y_j})}\qquad(j\ne i).
\]
For \(j\in I\setminus\{i\}\) the two values \(z_{x_j},z_{y_j}\) coincide.
Multiplying the two equations as written in (1) thus gives
\[
 \prod_{j\in J}
  \left(\frac{q(s,z_{x_j})}{q(s,z_{y_j})}\right)^{d_{ij}}
       =\prod_{z\in Z}q(s,z)^{c_z}=1,                              \tag{6}
\]
where the combined exponent at each value is
\[
 c_z=\sum_{\substack{j\in J\\ z_{x_j}=z}}d_{ij}
      -\sum_{\substack{j\in J\\ z_{y_j}=z}}d_{ij}.
\]

To see that some \(c_z\) is nonzero, join \(z_{x_j}\) and \(z_{y_j}\) by one edge for each \(j\in J\), keeping all incidences.
Distinct positive \(t,t'\) have \(z_t=z_{t'}\) exactly when \(tt'=A\).
Thus there are no loops, since \(B\ne A\), and at most two incidences at a vertex.
A traversal of an edge from the node \(t\) reaches the node \(B/t\).
Continuing by a different edge at the same vertex requires starting that edge at \(A/(B/t)=(A/B)t\).
A cycle of length \(k\), including a possible cycle of two parallel edges, would give \((A/B)^k=1\).
This is impossible for distinct positive \(A,B\).
Each component is therefore a path with at least one edge.
At either endpoint \(c_z\) is a single signed determinant and is nonzero by distinctness of the lines.

<a id="divisors"></a>
## A divisor bound independent of the exponents

Choose \(z\) maximizing \(|c_z|\).
This maximum is positive and we keep the same \(z\) for all primes.
For \(w\in Z\) put \(r_w=(s-w)/(s+w)\).
These are nonzero rationals of modulus less than one.
Fix a prime \(p\) and put \(\alpha_w=v_p(r_w)\).
Taking valuations in (6) and using \(|c_w|\le |c_z|\) gives
\[
                 |\alpha_z|\le\sum_{w\ne z}|\alpha_w|.           \tag{7}
\]
For \(w\ne z\) we have
\[
 q(z,w)=\left|\frac{r_w-r_z}{1-r_wr_z}\right|,\qquad
 |v_p(q(z,w))|\ge\min(|\alpha_z|,|\alpha_w|).                     \tag{8}
\]
Indeed, if both valuations are positive the denominator is a unit and the numerator has valuation at least their minimum.
If both are negative, replacing both fractions by their reciprocals preserves the modulus of the quotient and reduces to the positive case.
If the valuations are \(a>0\) and \(-b<0\), the numerator has valuation \(-b\) and the denominator has valuation at least \(\min(0,a-b)\).
Thus the quotient has valuation at most \(-\min(a,b)\), including when \(a=b\).
A zero valuation makes the lower bound in (8) trivial.
These arguments also apply at \(p=2\).

Truncating each summand in (7) at \(|\alpha_z|\) preserves the inequality since either one summand reaches the threshold or none changes.
It follows that
\[
 v_p(L(q(s,z)))=|\alpha_z|
 \le\sum_{w\ne z}\min(|\alpha_z|,|\alpha_w|)
 \le\sum_{w\ne z}|v_p(q(z,w))|=v_p(P_z).
\]
This proves (2).

To enumerate the possible sums for this \(z\), take relatively prime integers \(0<a<b\) with \(ab\mid P_z\).
The two solutions of \(q(s,z)=a/b\) are
\[
                  z\frac{b+a}{b-a},\qquad z\frac{b-a}{b+a}.       \tag{9}
\]
For each prime power \(p^e\) exactly dividing \(P_z\), an ordered coprime pair of factors with product dividing \(P_z\) assigns exponent zero to both or an exponent from \(1\) through \(e\) to just one of them.
This gives \(1+2e\) choices.
Discard \((1,1)\) and divide the remaining count by two to impose \(a<b\).
Each such pair gives the two choices in (9), yielding the summand in (3).
Each sum determines at most one unordered pair of product \(A\), as the roots of \(T^2-sT+A\).
Different pairs in \(I\) have different sums by distinctness of all nodes.
This proves (3), and interchanging the classes gives the other bound.

<a id="family"></a>
## An exclusion for infinitely many product ratios

The numbers \(q(s,z)\) in (6) all belong to \((0,1)\).
Since the coefficients are not all zero, (6) requires both signs and gives
\[
  \prod_{c_z>0}q(s,z)^{c_z}
  =\prod_{c_w<0}q(s,w)^{-c_w}\in(0,1).
\]
Choose a prime \(p\) dividing the denominator of this common value in lowest terms.
Each side has negative valuation, so we can take \(z\) on the left and \(w\) on the right with \(\alpha_z,\alpha_w<0\).
The case of two negative valuations in (8) gives \(v_p(q(z,w))>0\).
Thus the numerator of \(q(z,w)\) is greater than one.

For an integer \(n\ge2\) with \(3\nmid n\), put
\[
 r=\frac{n+1}{n-1},\qquad k=\frac{2n+1}{2n-1},\qquad
 A=r^2 k,\qquad B=r^3 k.
\]
Let the entire class \(J\) consist of \((A,r)\) and \((A/r,r^2)\).
Both products are \(B\), and \(1<k<r\) gives \(r<rk<r^2<A\).
The distinct projected values are
\[
 z_0=1+A,\qquad z_1=r+A/r,\qquad z_2=r^2+A/r^2.
\]
In fact,
\[
 \begin{aligned}
 q(z_0,z_1)&=\frac{r-1}{r+1}\frac{rk-1}{rk+1}=\frac{3}{2n^2+1},\\
 q(z_1,z_2)&=\frac{r-1}{r+1}\frac{r-k}{r+k}=\frac{1}{2n^2-1},\\
 q(z_0,z_2)&=\frac{r^2-1}{r^2+1}\frac{k-1}{k+1}=\frac{1}{n^2+1}.
 \end{aligned}
\]
As \(n^2\equiv1\pmod 3\), all three reduced numerators are one.
Consequently even a single pair in \(I\) cannot satisfy (6) with distinct lines.
The ratios \(B/A=r\) are distinct as \(n\) varies.

<a id="linear"></a>
## Deciding existence with two prescribed pairs

Suppose \(J=\{1,2\}\) and fix its nodes and both products.
Use (9) for every \(z\in Z\) and take the union of the resulting finite lists.
Keep only sums outside \(Z\) for which \(s^2-4A\) is the square of a nonzero rational.
The roots of \(T^2-sT+A\) are then distinct positive rationals.
Since \(s\notin Z\), neither root is a node of \(J\).
Pairs with different sums cannot share a node because \(A\) determines the partner of each node.
Order each new pair by \(x_i>y_i\), since exchanging the two nodes and negating \(u_i\) preserves the assigned vectors at the nodes.

We may solve the valuation equations over \(\mathbb Q\) with \(u_1=(1,0)\) and \(u_2=(0,1)\).
Indeed, for integer vectors, (1) is equivalent by prime factorization to
\[
 \sum_{j\ne i}d_{ij}\,v_p(Q_j(t))=0
       \qquad(t=x_i,y_i,\quad p\text{ prime}).                    \tag{10}
\]
Any invertible rational change of basis applied to all vectors multiplies every determinant by the same nonzero scalar.
In any solution the vectors on the two prescribed pairs are linearly independent, so such a change sends them to this basis.
Conversely a common positive integer multiple clears the denominators of any rational solution of (10) and gives an integer solution of (1) with the same distinct lines.
This normalization concerns only existence for the system of equations.

For a proposed sum \(s\) let
\[
 R_j(s)=\frac{q(s,z_{x_j})}{q(s,z_{y_j})}\qquad(j=1,2).
\]
At most one of \(R_1(s),R_2(s)\) equals one.
Indeed \(z_{x_j}\ne z_{y_j}\) because \(x_jy_j=B\ne A\).
For different positive \(z,w\), the equality \(q(s,z)=q(s,w)\) forces the two signed fractions to be negatives by injectivity of \(v\mapsto(s-v)/(s+v)\).
It is therefore equivalent to \(s^2=zw\).
Here
\[
 z_{x_j}z_{y_j}=B+\frac{A^2}{B}+\frac{A}{B}(x_j^2+y_j^2).
\]
Equality of the two products on the left for \(j=1,2\) would give equal positive sums \(x_j+y_j\), hence identical pairs.

For \(u_i=(a_i,b_i)\) the two determinants are \(-b_i\) and \(a_i\).
Taking valuations in (6) gives the necessary linear equations
\[
               -b_i v_p(R_1(s))+a_i v_p(R_2(s))=0
                          \qquad\text{for all }p.                  \tag{11}
\]
Only the primes in the reduced numerators and denominators of the two ratios need be used.
The matrix has rank at least one because a positive rational different from one has a nonzero valuation at some prime.
Rank two rules out the sum.
At rank one the kernel specifies a unique rational line for \(u_i\).
Discard the sum if this line is either coordinate axis.

Enumerate the subsets of at least two surviving sums with pairwise distinct lines.
For each subset choose a nonzero rational representative \(v_i\) on each new line and write \(u_i=\lambda_i v_i\) with \(\lambda_i\ne0\).
Set \(v_j=u_j\) and \(\lambda_j=1\) for \(j\in J\).
Divide each equation of (10) by \(\lambda_i\) to obtain the affine linear system
\[
 \sum_{j\ne i}\det(v_i,v_j)\,v_p(Q_j(t))\,\lambda_j=0
        \qquad(i\in I\cup J,\quad t=x_i,y_i).                     \tag{12}
\]
Include every prime occurring in the reduced numerators or denominators of the finitely many \(Q_j(t)\) used here.
At every other prime (12) vanishes identically.

Solve (12) by rational elimination.
An empty solution space or an identically zero required coordinate excludes the subset.
Otherwise parametrize the affine solution space over \(\mathbb Q\).
The product of the required coordinates is a nonzero polynomial in the free parameters, including a nonzero constant for a single point.
It has a nonzero value on a rational tuple, since one can successively specialize a variable while preserving a nonzero coefficient in the remaining variables by avoiding finitely many roots.
Thus the subset gives a solution with every \(\lambda_i\ne0\).
The divisions are reversible for this solution, and clearing denominators gives the requested integer vectors.
Conversely (2) and (11) retain the sums and lines of any solution after normalization, and its own scalars solve (12).
This proves the decision assertion.

<a id="example"></a>
## Cancellation of two rows can conceal their individual values

Take the paired data
\[
 \begin{array}{c|c|c}
 i &(x_i,y_i)&u_i\\ \hline
 1 &(14,2)&(1,0)\\
 2 &(7,4)&(0,1)\\
 3 &(6,1)&(1,-1)\\
 4 &(12,1/2)&(1,1)
 \end{array}
\]
with \(J=\{1,2\}\), \(I=\{3,4\}\), \(A=6\) and \(B=28\).
The nodes are distinct and the four lines are distinct.
For \(i=3\) we have \(d_{31}=d_{32}=1\) and \(d_{34}=2\).
Direct substitution gives
\[
 \begin{array}{c|ccc}
 t & Q_1(t)& Q_2(t)&Q_4(t)\\ \hline
 6 &4/5&5/13&13/33\\
 1 &13/5&5/4&33/13
 \end{array}
\]
so the two factors from \(J\) in (6) are \(52/25\) and \(25/52\).
Their product is one, as required by (6) for this pair.
The left side of (1) at \(6\) is
\[
                    \frac4{13}\left(\frac{13}{33}\right)^2<1.
\]
Thus the combined equation of a single pair can hold when its individual equations fail.

<a id="degree"></a>
## The degree of the parametrization

Both \(f\) and \(g\) are nonconstant, since the vectors span two dimensions and all signed nodes are distinct.
Apply the [common parameter argument of C977 v1](Yin_C_G0977_v1.md#parameter) over \(\mathbb C\) to \(f,g\), with the scope checked in [R2657](../audits/reviews/Yin_R_G2657_v1.md#finding).
It gives \(H=U/V\) with coprime polynomials \(U,V\) such that
\[
 \mathbb C(f,g)=\mathbb C(H),\qquad
 e=[\mathbb C(t):\mathbb C(f,g)]=\max(\deg U,\deg V).
\]
The attribution for the intermediate field and degree formulas is [Mil22, Kea Books, Theorem 9.19 and Lemma 9.24, pp. 153–154](../audits/literature/Mil22/readme.md#subfield).
The cited project argument proves both formulas for two generators.

Write \(f=f_0(H)\), \(g=g_0(H)\).
At a point \(t\) over \(v=H(t)\) let \(m_t\) be the multiplicity of \(H\) there, measured in local coordinates at \(t\) and \(v\).
Substitution of the leading powers in these coordinates gives
\[
 (\operatorname{ord}_t f,\operatorname{ord}_t g)
       =m_t(\operatorname{ord}_v f_0,\operatorname{ord}_v g_0).
\]
The vector on the left equals \(u_i\) on \(\{x_i,-y_i\}\) and \(-u_i\) on \(\{y_i,-x_i\}\).
It vanishes everywhere else, including at infinity.
Since \(m_t>0\), any two nonzero order vectors in a fiber lie on the same ray.
The distinct lines of the \(u_i\) therefore force each of these \(2N\) two-point sets to be a union of full \(H\)-fibers.

Each projective fiber has total multiplicity \(e\), by homogenizing \(U,V\) to degree \(e\) and taking the linear combination for that value.
There is no common zero of the homogeneous forms, including at infinity by the choice of \(e\).
A two-point set consisting of \(l\) fibers contributes \(le-2\ge e-2\) to \(\sum_t(m_t-1)\).

All marked points are finite.
The polynomial \(U'V-UV'\) is nonzero in characteristic zero since \(H\) is nonconstant.
Its degree is at most \(2e-2\), using cancellation of the highest terms when both degrees equal \(e\).
At a finite point \(t\) with \(V(t)\ne0\), differentiating \(H(T)-H(t)\) with respect to \(T\) gives vanishing order \(m_t-1\) for this polynomial at \(t\).
At a pole the same conclusion follows by differentiating \(V/U\).
Counting its zeros at the marked points gives
\[
                         2N(e-2)\le 2e-2.
\]
Since \(N\ge4\), this excludes \(e\ge3\).

Suppose \(e=2\).
A two-point set that splits into two fibers consists of two points of multiplicity two, accounting for two zeros of \(U'V-UV'\).
There can be at most one such set among the \(2N\) sets.
As each class contains at least two pairs, in each class we can choose an index \(i\) for which both sets are single fibers.
For either chosen index we have
\[
                   H(x_i)=H(-y_i),\qquad H(y_i)=H(-x_i).
\]
For degree at most two, expansion gives the polynomial identity
\[
 U(T)V(S)-U(S)V(T)
      =(T-S)\big(\alpha TS+\beta(T+S)+\gamma\big),
\]
where the three constants are not all zero since \(H\) is nonconstant.
Substitution of \((x_i,-y_i)\) and \((y_i,-x_i)\) is valid also at poles and yields
\[
 -\alpha x_i y_i+\beta(x_i-y_i)+\gamma
 =-\alpha x_i y_i-\beta(x_i-y_i)+\gamma=0.
\]
Thus \(\beta=0\) and \(\gamma=\alpha x_i y_i\).
The two chosen indices give \(\alpha A=\alpha B\), forcing \(\alpha=\gamma=0\), a contradiction.
This proves (4).

<a id="measure"></a>
## The primitive equation and the other points in each fiber

The \(2N\) original positive nodes and the spanning vectors \(u_i,-u_i\) satisfy the rational hypotheses of [C1012 v1, (1)–(2)](Yin_C_G1012_v1.md#statement), checked in [R3052](../audits/reviews/Yin_R_G3052_v1.md#finding).
Its necessary condition below \(\log 2\) is exactly (1), proving the lower bound on failure.
In particular that bound holds for every allowed choice of the other pairs and vectors in the [excluded family](#family).

Assume (1).
By [C1012 v2](Yin_C_G1012_v2.md#statement), with its [proper face calculation](Yin_C_G1012_v2.md#faces) checked in [R3058](../audits/reviews/Yin_R_G3058_v1.md#finding), the Newton polygon has dimension two and each nonempty proper face has logarithmic Mahler measure zero.
The face of highest \(Y\)-degree is proper, and its polynomial is \(Y^{\deg_Y F}\operatorname{lc}_Y F(X)\).
Since the monomial has modulus one on the torus, this gives \(m(\operatorname{lc}_Y F)=0\).

The normalization here is [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula used in the two cited calculations](../audits/literature/Den09/Yin_U001.md#root-formula-scope) is the local deduction from [Hay59, TIFR electronic text, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
Substituting the leading coefficient measure and (4) into the [full fiber formula](Yin_C_G1012_v1.md#cost) gives the equality in (5).
The [direction bound](Yin_C_G1012_v1.md#polygon) applies with exactly \(N\) lines, giving the inequality.

<a id="limits"></a>
## Dependence on the prescribed nodes

The integers \(P_z\) depend on the prescribed class and the other product.
The argument gives no bound independent of these data when both classes vary.
The decision procedure uses exactly two prescribed pairs to determine each new line from (11).
Existence of solutions with unboundedly many directions remains unresolved here.
Each point on the imaginary axis contributes zero in (5) because \(|h_v(t)|=1\) there for every positive node \(v\).
A sequence of solutions producing the small measures sought in S76 would have to make the integral over all other preimages tend to zero.

## Assessment history

### Decision pair-products

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:28 |
| status | proved |
| reason | I adopt (1) through (5), the decision procedure and the example at their displayed scopes after R3065. I checked the path endpoints after identifying coincident projected nodes, the divisor count, the two distinct projected directions and the exclusion of a common involution at covering degree two. The two prescribed pairs are the whole of one class for the decision procedure. The bound depends on the geometry of the prescribed nodes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1012 v3](#statement) | The two product classes give reciprocal finite bounds for one another. With two given pairs in one class, existence with unrestrictedly many additional pairs can be decided. Every such parametrization has covering degree one. |
| argument | [Projected nodes](#rows) | Elimination of the same product and nontriviality of the resulting exponents. |
| argument | [Prime divisors](#divisors) | A finite list that does not use the exponents. |
| argument | [Infinite family](#family) | An exclusion from reciprocal integer ratios. |
| argument | [Projective directions](#linear) | Reduction to finitely many linear systems. |
| argument | [Individual equations](#example) | Why a combined test can miss an obstruction. |
| argument | [Covering degree](#degree) | Ramification and the possible involution. |
| argument | [Leading term and fibers](#measure) | The cost on the primitive equation. |
| argument | [Scope](#limits) | The dependence on the given data. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#pairs) | Opposite pair formulation. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#equation) | Rational function degree. |
| dependency | [C977 v1](Yin_C_G0977_v1.md#parameter) | Common parameter. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#subfield) | Field degree. |
| dependency | [C1012 v2](Yin_C_G1012_v2.md#faces) | Vanishing leading term. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#statement) | Face test and lower estimate. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#cost) | Complete fiber. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#polygon) | Number of directions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| support | [R2657](../audits/reviews/Yin_R_G2657_v1.md#finding) | Prior common parameter review. |
| support | [R3052](../audits/reviews/Yin_R_G3052_v1.md#finding) | Whole fiber formula. |
| support | [R3058](../audits/reviews/Yin_R_G3058_v1.md#finding) | Leading coefficient conclusion. |
| review | [R3065](../audits/reviews/Yin_R_G3065_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-pair-products)
