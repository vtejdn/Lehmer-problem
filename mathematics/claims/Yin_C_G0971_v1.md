---
author: Yin
---

# Removing one record from a product in a specified field

<a id="statement"></a>
## Clearing the last projection

On 29 December 2026 UTC I investigated the [cost of relative projections](../strategies/Yin_S_G0056.md#relative) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [coordinate isolation in C901 v70](Yin_C_G0901_v70.md#denominators) raises a representative to the order of the torsion group in a splitting field.
Here I use two differences and the subgroup fixing the retained positions to descend the representative itself.
This matters when other splitting fields are present and there is no given bound on their roots of unity.

Write \(h\) for the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), \(m(z)=[\mathbb Q(z):\mathbb Q]h(z)\), and \([z]\) for the multiplicative class modulo roots of unity, written additively.
For a unit, \(h(z)\) is half the mean of \(|\log|\sigma z||\) over all embeddings.
Use natural logarithms.
Let \(a\) be a root of a reciprocal [strict degree record](Yin_C_G0933_v35.md#records) of degree \(d\) and measure \(0<\mu=m(a)\le M\), for \(d\) sufficiently large in terms of \(M\).
In the [two coordinate models of C901 v84](Yin_C_G0901_v84.md#modules) write \(d=2ub\), where \(u\) is the number of blocks and \(b\ge9\) their common size in inverse pairs.
Choose one root \(a_i\) from each pair, using a canonical half of each block in the oriented case.
In the independent inversion case the classes \([a_i]\) form a basis.
In the oriented case the only relations are the vanishing sums over each block, so we take coefficient vectors of sum zero on each block.
The action in the latter case permutes positions with a common sign on each transported block.

Let \(L\) be the compositum of the splitting field of \(a\) and a finite Galois extension \(L_0/\mathbb Q\).
Assume \(\operatorname{Gal}(L/L_0)\) contains the group \(J\) acting independently by the alternating group on each block, with pure permutations of the chosen representatives, and also by all even flips on each block in the independent inversion case.
This is the [relative group of C901 v159](Yin_C_G0901_v159.md#orbits) when \(L_0\) comes from earlier records.
Let \(\gamma\in L\) be a unit and suppose
\[
           [\gamma]=v_0+v,\qquad v=\sum_i q_i[a_i]\ne0,\quad
           q_i\in\mathbb Q,
\]
where \(v_0\) is fixed by \(\operatorname{Gal}(L/L_0)\).
This decomposition is unique since the coordinate module has zero fixed space under \(J\).
Put \(n=|Jv|\).
In the independent inversion case \(4q_i\in\mathbb Z\) at every position and we take \(Q=4\).
In the oriented case let \(s\) be the least positive common denominator of all \(q_i-q_j\) with \(i,j\) in the same block.
Then
\[
           s\mid b,\qquad
           s\le\frac{18\mu^2}{u}
                         (29920\log(8d^{3/2}))^{36},\qquad Q=2s .       \tag{1}
\]
In either case there is a unit \(w\in\mathbb Q(\gamma)\) such that
\[
       [w]=Qv_0,\qquad
       [\mathbb Q(\gamma):\mathbb Q(w)]\ge n\ge b,\qquad
       h(w)\le Qh(\gamma).
\]
In particular, with \(C(d)=128(29920\log(8d^{3/2}))^{36}\),
\[
                m(\gamma)\ \ge\ \frac{n}{Q}m(w),\qquad
                \frac{n}{Q}\ \ge\ \frac{d}{C(d)\mu^2}.                \tag{2}
\]
For \(v_0=0\) the measure comparison with \(w\) is vacuous.
The denominator estimates still apply.

<a id="stabilizers"></a>
## Removing the possible torsion in a difference

Write \(G=\operatorname{Gal}(L/\mathbb Q)\).
In each block the alternating group is perfect.
The group obtained by also including all even flips is perfect as well.
Indeed commuting a three-cycle with a flip on one of its positions and a spare position gives a double flip on the first position and its image, generating all double flips as the labels vary.
This proof works on any subset of at least five positions.
A perfect subgroup acts trivially on the roots of unity of \(L\) since their automorphism group is abelian.
Consequently whenever such a subgroup fixes \([\eta]\) for \(\eta\in L^\times\), it fixes \(\eta\).
Indeed \(g\mapsto g(\eta)/\eta\) is then a homomorphism to the roots of unity.

For \(g\in G\) write \(\Delta_g z=z/g(z)\).
First consider independent inversions.
For distinct \(i,j,k\) in one block let \(f_{ij}\in J\) be the flip on \(i,j\), and set
\[
           \eta=\Delta_{f_{ik}}\Delta_{f_{ij}}\gamma,\qquad
                  [\eta]=4q_i[a_i].                                 \tag{3}
\]
We show \(\eta\in\mathbb Q(a_i)\).
The perfect group of even flips and alternating permutations on the other \(b-1\) positions of the block fixes \(\eta\) by (3).
Given any \(\sigma\in G\) fixing \(a_i\), left multiply it by an element of this group so that it fixes \(a_j,a_k\) as well.
This is possible since the block is preserved, two prescribed images can be corrected by an even permutation and two signs can be corrected using a spare position.
For this adjusted \(\sigma\) the permutations \(f_{ij},f_{ik}\) commute with \(\sigma\) on every record root and on \(L_0\).
The coordinates \(i,j\) of \(\sigma v-v\) vanish and \(\sigma v_0-v_0\) is fixed by \(J\), the latter by normality of \(\operatorname{Gal}(L/L_0)\) in \(G\).
Hence \(\Delta_{f_{ij}}(\sigma\gamma/\gamma)\) is torsion.
The second difference kills it because \(f_{ik}\) lies in the perfect group \(J\).
So \(\sigma\eta=\eta\), also for the original \(\sigma\).
Since \(a_i\) is [primitive on its line in its own field](Yin_C_G0901_v101.md#fields) by strictness, (3) implies \(4q_i\in\mathbb Z\).
Indeed if a reduced fractional multiple of \([a_i]\) of denominator \(t>1\) were represented in that field, Bézout with \([a_i]\) would realize \([a_i]/t\) there, giving positive measure at most \(\mu/t\).

Now take the oriented case and distinct \(i,j,k,l,m\) in one block.
With pure three-cycles acting on the positions, put
\[
          \eta=\Delta_{(i\,l\,m)}\Delta_{(i\,j\,k)}\gamma,\qquad
          [\eta]=(q_i-q_k)([a_i]-[a_l]).                              \tag{4}
\]
Indeed the first difference has support in \(i,j,k\), with coefficient \(q_i-q_k\) at \(i\).
The representative lies in \(\mathbb Q(a_i,a_l)\).
The alternating group on the other \(b-2\) positions is perfect and fixes its class, so fixes \(\eta\).
Every element fixing \(a_i,a_l\) preserves the chosen half on this block and can be adjusted by that alternating group to fix \(a_j,a_k,a_m\) individually.
As above, the adjusted element commutes with the two three-cycles on both generating fields.
The first difference of \(\sigma\gamma/\gamma\) is torsion since \(\sigma v-v\) vanishes at \(i,j,k\) and its other summand is fixed by \(J\).
The second difference kills this torsion.
This proves the field assertion.

<a id="oriented"></a>
## One denominator for all oriented differences

Fix an ordered pair \(i,l\) of distinct positions in one chosen half.
Transitivity on the halves and the alternating groups within them transport (4) to this pair from every other block and ordered pair.
Thus every within-block coefficient difference times \([a_i]-[a_l]\) has an actual representative in \(K=\mathbb Q(a_i,a_l)\).
Together with \([a_i]-[a_l]\) these classes generate \(([a_i]-[a_l])/s\) over the integers by the definition of the common denominator.
Choose a unit \(\xi\in K\) representing this last class.

The orbit of \(a_l\) under the stabilizer of \(a_i\) is the rest of the same half, by the alternating action there.
Consequently \([K:\mathbb Q(a_i)]=b-1\).
The norm of \(\xi\) down to \(\mathbb Q(a_i)\) has class \(b[a_i]/s\), using the zero class of the sum over that half.
Primitivity now gives \(s\mid b\).

To control its size, take any \(s\)-th root \(x\) of \(a_i\).
The numbers \(x,\xi\) are multiplicatively independent by the relations in the coordinate model, and
\[
 [\mathbb Q(x,\xi):\mathbb Q]\le s d(b-1),\qquad
                    h(x)+h(\xi)\le \frac{3\mu}{sd}.
\]
Apply the [plane curve argument of C901 v150](Yin_C_G0901_v150.md#curve) with \(N=\lceil\sqrt{2sd(b-1)}\rceil\).
That argument for conjugates only uses their joint degree to find the curve.
Here \(\binom{N+2}{2}\) exceeds the joint degree, giving a vanishing rational polynomial of degree at most \(N\).
An irreducible factor vanishing at the point defines a proper rationally irreducible curve in the torus of [degree of definition](../audits/literature/AV12/Yin_U001.md#degree-of-definition) at most \(N\).
The point lies on no proper torsion coset by independence.
Thus the [height theorem of Amoroso and Viada](../audits/literature/AV12/Yin_U001.md#av12-u001) gives
\[
            \frac{3\mu}{sd}\ge h(1:x:\xi)
                \ge\frac1{N(29920\log(4N))^{18}}.
\]
Using \(N\le2\sqrt{sd(b-1)}\le2d^{3/2}\) and squaring gives
\(s\le36\mu^2(b-1)(29920\log(8d^{3/2}))^{36}/d\), proving (1).

<a id="removal"></a>
## Preserving the field when removing the last part

We choose an actual monomial \(Z(v)\) in the \(a_i\), of class \(Qv\), equivariantly under \(G\).
In the independent case take the exponents \(4q_i\).
In the oriented case take, on a block \(B\), the exponents
\[
         s\left(2q_i-\max_{j\in B}q_j-\min_{j\in B}q_j\right).
\]
They are integers by (1) and subtract only a common exponent on that block, preserving the required class.
The exponents change sign under a common change of orientation, so the resulting monomial is equivariant as an actual unit.
Put \(w=\gamma^Q/Z(v)\).
Every automorphism fixing \(\gamma\) fixes \(v\) by uniqueness of the decomposition and normality of \(\operatorname{Gal}(L/L_0)\), and hence fixes \(w\).
Thus \(w\in\mathbb Q(\gamma)\).
Its class is fixed by \(J\), so \(J\) fixes \(w\) by perfection.
It follows that \([\mathbb Q(\gamma):\mathbb Q(w)]\ge|Jv|\), since the distinct images of \(v\) under \(J\) give distinct images of \(\gamma\).
The [single occupied block count](Yin_C_G0901_v159.md#orbits) gives \(n\ge b\).
In fact a nonempty proper support or a nonconstant color class has at least \(b\) different images, while a fully supported signed block gives at least \(2^{b-1}\) sign choices.

For each \(\sigma\in G\), averaging \(\log|\sigma j\gamma|\) over \(j\in J\) gives \(\log|\sigma w|/Q\).
Indeed the \(J\)-average of \(v\) vanishes, and \(v_0\) is fixed.
Taking absolute values and then means gives \(h(w)\le Qh(\gamma)\).
This proves the measure comparison in (2).
For the numerical inequality use \(b=d/(2u)\) and (1) in the oriented case.
In the independent case use \(Q=4\) and the [block count (2) of C901 v150](Yin_C_G0901_v150.md#statement),
\[
                  u<16\mu^2(29920\log(8d))^{36}.
\]
This completes the proof.

## Assessment history

### Decision remove

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:56 |
| status | proved |
| reason | I accept the bounds and the descent of the actual unit. The adjusted point stabilizers and the second difference remove torsion without using its order. Transfer between halves gives a single denominator whose cost is controlled by the norm and the height of a point on a plane curve. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C971 statement](#statement) | Both coordinate models, record and relative action hypotheses, all units and nonzero projections, (1), (2) and the torsion endpoint. |
| argument | [Stabilizers](#stabilizers) | Perfection, both difference identities, parity corrections, descent of representatives and primitivity. |
| argument | [Oriented differences](#oriented) | Transport, common denominator, norm, joint degree, independent point, curve and numerical bounds. |
| argument | [Removal](#removal) | Equivariance, actual fields, relative degree, orbit lower bound, height averaging and both constants. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Minimality through degree \(d\) and strict decrease in (9), including degree descent. |
| dependency | [Block hypotheses](Yin_C_G0901_v84.md#statement) | Reciprocal strict units at fixed measure ceiling and sufficiently large degree. |
| dependency | [Coordinate modules](Yin_C_G0901_v84.md#modules) | Compression, signed basis, canonical halves, common signs and full kernel. |
| dependency | [Relative setting](Yin_C_G0901_v159.md#statement) | Earlier splitting fields for distinct increasing record degrees under its size hypotheses. |
| dependency | [Relative action](Yin_C_G0901_v159.md#orbits) | Pure alternating permutations and even flips in the example, and the occupied block count for any admissible \(J\). |
| dependency | [Primitive line](Yin_C_G0901_v101.md#fields) | Saturation in the actual field, specialized by strictness and checked directly. |
| dependency | [Two-root bound](Yin_C_G0901_v150.md#statement) | Equation (2) with compressed degree \(d\), two roots per label and block size \(b\). |
| dependency | [Plane curve](Yin_C_G0901_v150.md#curve) | Joint degree argument, height inequality and extension to independent coordinates of different degrees. |
| dependency | [Earlier isolation](Yin_C_G0901_v70.md#denominators) | Power by the splitting field's torsion order for comparison only. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, embedding weights and total logarithmic measure. |
| dependency | [Theorem 1.1](../audits/literature/AV12/Yin_U001.md#av12-u001) | Proper rationally irreducible curve, torsion locus, projective height and constants. |
| dependency | [Definition 2.1](../audits/literature/AV12/Yin_U001.md#degree-of-definition) | Set-theoretic degree of definition of the projective closure. |
| review | [R2629](../audits/reviews/Yin_R_G2629_v1.md#finding) | Isolated independent review including the field descent, the two coordinate models, the oriented denominator, the height argument and the numerical constants. |

## Current assessment

[Selected decision](#decision-remove)
