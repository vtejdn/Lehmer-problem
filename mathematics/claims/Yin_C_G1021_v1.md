---
author: Yin
---

# Total Mahler measure and individual factors for coupled Chebyshev equations on a cycle

<a id="origin"></a>
## Construction before the choice of roots

On 1 January 2027 UTC I proposed these equations as a strategy delegate for Sheng Yin and developed the argument after the coordinating researcher selected [S85](../strategies/Yin_S_G0085.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [fixed point construction in C1019 v1](Yin_C_G1019_v1.md#statement) tests the complete equation for a composition of two monic polynomials.
Here each equation involves both neighbors of a vertex, and the degrees and the number of vertices can all vary.
The equations give integral polynomials with an exterior root even as every modulus approaches one.
A fourth moment measures the cost of the full polynomial.
To test whether selecting one factor can avoid this cost, we compare the height of a root with the largest absolute logarithm of its conjugate moduli.

<a id="statement"></a>
## The coordinate polynomials and the two lower bounds

Use natural logarithms and the [Haar probability convention of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(Z)=a\prod_j(Z-\alpha_j)\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) is
\[
 m(P)=\int_{\mathbb T}\log|P(z)|\,d\omega(z)
     =\log|a|+\sum_j\log\max\{1,|\alpha_j|\},
\]
where \(\omega\) is probability arclength and multiplicities count.
The root sum follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, formula (1.2), PDF pp. 7–8](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removing any power of \(Z\) at zero.
The removed monomial has modulus one on the circle, and boundary zeros have integrable logarithms and contribute zero to the sum.

Use the [Chebyshev normalization and reciprocal lift of C345 v952](Yin_C_G0345_v952.md#statement).
Put \(T(z)=z+z^{-1}\), \(C_0=2\), \(C_1(X)=X\) and \(C_{k+1}=XC_k-C_{k-1}\) for \(k\ge1\).
Induction gives \(C_k(T(z))=T(z^k)\) and shows that \(C_k\) is monic integral for \(k\ge1\).

Let \(r\ge3\) be an integer, take indices in \(\mathbb Z/r\mathbb Z\), and choose integers \(d_i\ge11\).
Write \(d_*=\min_i d_i\) and \(N=\prod_i d_i\).
At each vertex choose independently one of the two polynomials
\[
 F_i(X)=X_{i-1}+X_{i+1}
 \qquad\text{or}\qquad
 F_i(X)=X_{i-1}X_{i+1}.
\]
Consider the system and its algebra
\[
 C_{d_i}(x_i)=F_i(x)\quad\text{for all }i,\qquad
 \mathcal A=\mathbb Z[X_0,\ldots,X_{r-1}]
       \big/\big(C_{d_i}(X_i)-F_i(X)\mid i\in\mathbb Z/r\mathbb Z\big).
 \tag{1}
\]
The algebra is free of rank \(N\) over \(\mathbb Z\).
Let \(M_i\) denote the matrix of multiplication by the class of \(X_i\) in a common integral basis, and put
\[
 Q_i(Y)=\det(YI_N-M_i),\qquad P_i(Z)=Z^NQ_i(T(Z)).
\]
Each \(P_i\) is primitive, monic and reciprocal of degree \(2N\) with constant coefficient one.
It has a real root greater than one, and every root \(z\) satisfies
\[
              \big|\log|z|\big|<2/d_i.
 \tag{2}
\]
The full measure satisfies
\[
 \frac{11}{600}\operatorname{arcosh}(\sqrt5/2)\frac{N}{d_i}
       \ \le\ m(P_i)\ \le\ 2\frac{N}{d_i}.
 \tag{3}
\]

For an algebraic unit \(z\) with monic minimal polynomial \(p_z\) of degree \(e\), put
\[
 H(z)=\max_{\sigma}\big|\log|\sigma z|\big|,\qquad
 h(z)=\frac{m(p_z)}{e},
\]
where \(\sigma\) runs through the embeddings of \(\mathbb Q(z)\) into \(\mathbb C\).
Here \(h\) is the absolute logarithmic height in [Smy08, arXiv:math/0701397v2, §1, p. 323, (5), PDF p. 2](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

There are absolute constants \(D_0\ge11\) and \(\kappa>0\) such that if \(d_*\ge D_0\), every nontorsion root \(z\) of every \(P_i\) satisfies
\[
           h(z)\ge\kappa H(z),\qquad
           m(p_z)\ge\kappa(\log 2)/4.
 \tag{4}
\]
In particular the lower bound holds for a single copy of any monic noncyclotomic irreducible factor of \(P_i\) over \(\mathbb Q\).
The [choice of constants](#height) uses two fixed subvarieties of the three-dimensional torus.

<a id="basis"></a>
## Integral reduction and the joint list of solutions

In a monomial replace any factor \(X_i^{d_i}\) by
\[
 B_i=X_i^{d_i}-C_{d_i}(X_i)+F_i(X).
\]
Every resulting monomial has strictly smaller total degree.
The linear combination of reduced monomials at termination is independent of the choices.
Indeed, assume this for all smaller total degrees.
For two distinct possible first indices \(i,j\), write the original monomial as \(U X_i^{d_i}X_j^{d_j}\).
After either first step we may next reduce the displayed power at the other index in each term, obtaining \(U B_i B_j\) in both cases.
Induction gives identical final results, and two choices of the same index already agree.
Extend this reduction linearly over \(\mathbb Z\).
It kills every monomial multiple of \(X_i^{d_i}-B_i\) by choosing \(i\) first, so it kills the defining ideal.
Each polynomial is congruent to its reduction, and the map fixes all monomials \(\prod_i X_i^{a_i}\) with \(0\le a_i<d_i\).
Their classes therefore form an integral basis of size \(N\).

Over \(\mathbb C\) the commuting \(M_i\) have a common triangular basis.
Indeed, successively taking an eigenspace for each operator inside the common invariant space left by the preceding ones gives a common eigenvector.
Induction on the quotient by its line gives the basis.
For each diagonal position \(s\) let \(x^{(s)}\) be the tuple of diagonal entries at that position.
The defining polynomial identities for the matrices imply (1) at every \(x^{(s)}\).
For every polynomial \(G\) we have
\[
 \operatorname{tr}G(M_0,\ldots,M_{r-1})=\sum_{s=1}^N G(x^{(s)}),
 \qquad
 Q_i(Y)=\prod_{s=1}^N(Y-x_i^{(s)}).
 \tag{5}
\]
Every complex solution occurs in the list.
Otherwise a product of affine linear polynomials separating that solution from each listed tuple would give a polynomial \(G\) equal to one there and zero on the list.
Multiplication by \(G\) would be strictly triangular, so \(G^N=0\) in the complex algebra by application to the class of one.
Evaluation at the omitted solution contradicts this identity.
For any distinct listed tuple \(x\), a polynomial equal to one at \(x\) and zero at all the other distinct tuples exists by the same separation.
Its trace in (5) equals the number of occurrences of \(x\), independently of the triangular basis.
This counts repeated diagonal entries even when the algebra has nilpotents or several distinct tuples have the same \(i\)-th coordinate.

Consequently
\[
 P_i(Z)=\prod_{s=1}^N (Z^2-x_i^{(s)}Z+1).
 \tag{6}
\]
The integral matrices give \(Q_i\in\mathbb Z[Y]\), so the lift has integer coefficients.
The product in (6) is reciprocal of degree \(2N\) with both extreme coefficients one, which also gives primitivity.
Every coordinate in a solution is an algebraic integer and both choices of \(z_i\) with \(T(z_i)=x_i\) are units, since they are roots of the monic integral \(P_i\) and are mutual inverses.
For each \(s\) choose either lift \(z_i^{(s)}\).
Each quadratic contributes the absolute value of the logarithm of its chosen root modulus, also at double roots \(1\) and \(-1\).
Thus
\[
              m(P_i)=\sum_{s=1}^N\big|\log|z_i^{(s)}|\big|.
 \tag{7}
\]

<a id="moduli"></a>
## A real exterior root and a bound at every embedding

For \(t\ge0\), \(C_d(2\cosh t)=2\cosh(dt)\).
Hence \(C_d\) maps \([2,\infty)\) continuously and strictly increasingly onto itself for \(d\ge1\).
On \([2,3]^r\) all \(F_i\) take values in \([4,9]\), and \(C_{d_i}(3)\ge C_3(3)=18\).
The map with \(i\)-th component \(C_{d_i}^{-1}(F_i(x))\) on this branch maps the cube into itself and preserves coordinatewise order.
Its iterates from the all-two tuple increase coordinatewise and converge by boundedness.
Continuity gives a solution, with each coordinate strictly greater than two since \(F_i\ge4\).
By (6) each \(P_i\) therefore has a real root greater than one.

Now fix any solution and choose lifts at all its vertices in a common number field \(K\).
Write \(H_i=H(z_i)\) and \(R=\max_i d_i H_i\).
The maximum in \(H_i\) may be taken over the embeddings of \(K\), since every embedding of the coordinate field extends to \(K\).
At a vertex and an embedding attaining \(R\), the reverse triangle inequality gives
\[
 e^R-e^{-R}\le |T((\sigma z_i)^{d_i})|=|F_i(\sigma x)|
                 \le 4 e^{2R/d_*}.
\]
Indeed \(|\sigma x_j|\le 2e^{R/d_*}\) for each neighbor and this bound on \(F_i\) covers both choices.
Since \(e^{-R}\le1\), we have \(e^R\le 5 e^{2R/d_*}\) and
\[
             R\le\frac{\log 5}{1-2/d_*}\le\frac{11}{9}\log5<2.
 \tag{8}
\]
For the last inequality, \(\sum_{k=0}^5(18/11)^k/k!>5\).
This proves (2) and the upper bound in (3) by (7).
We will also use
\[
 |x_j|\le2\cosh(2/11),\qquad |F_i(x)|\le4\cosh^2(2/11)<5.
 \tag{9}
\]
In fact \(\cosh(2/11)\le\sum_{k\ge0}(2/11)^{2k}=121/117\), and \(4(121/117)^2<5\).

<a id="moment"></a>
## The fourth moment of the right side

For any polynomial \(G\) of total degree at most eight, the trace in (5) equals the trace of multiplication by \(G\) in the algebra obtained by setting every right side of (1) equal to zero.
Both computations use the same basis.
For a basis monomial \(U\), start each term of \(GU\) at total degree at most \(\deg U+8\).
In a reduction at \(j\), a term coming from \(F_j\) lowers the total degree by at least \(d_j-2\ge9\).
From that point on, all its descendants have degree below \(\deg U\).
Such terms give no contribution to the coefficient of \(U\).
The other terms of the reduction agree with those for \(C_{d_j}(X_j)=0\).
Using the same choice of reducible index on each common term gives equal diagonal entries and hence equal traces.

For the equations with zero right sides, the roots at \(j\) are the \(d_j\) distinct values
\[
             2\cos\theta_k,\qquad
             \theta_k=\frac{(2k+1)\pi}{2d_j},\quad 0\le k<d_j.
\]
There are \(N\) distinct solutions in their Cartesian product, so each occurs once by the argument for (5).
The first four moments of a uniformly chosen coordinate from this product are \(0,2,0,6\).
The odd moments vanish by symmetry.
The averages of \(\cos(2\theta_k)\) and \(\cos(4\theta_k)\) vanish by geometric summation since \(d_j>2\).
Expanding \(4\cos^2\theta_k\) and \(16\cos^4\theta_k\) gives the two even moments.

The neighbors are distinct because \(r\ge3\), so their coordinates are independent under this product average.
The fourth moment of their sum is \(6+6\cdot2\cdot2+6=36\), and that of their product is \(6^2=36\).
Since \(F_i^4\) has degree at most eight, the comparison gives the exact complex identity
\[
                  \frac1N\sum_{s=1}^N F_i(x^{(s)})^4=36.
 \tag{10}
\]
Its absolute value is at most the average of \(|F_i(x^{(s)})|^4\).

Put \(b=\operatorname{arcosh}(\sqrt5/2)>0\) and \(t_s=d_i\big|\log|z_i^{(s)}|\big|\).
When \(t_s\le b\), equation (1) gives \(|F_i(x^{(s)})|\le2\cosh(t_s)\le\sqrt5\).
For the fraction \(p\) of positions with \(t_s>b\), use (9).
Thus \(36\le25(1-p)+625p\), so \(p\ge11/600\).
Now (7) gives \(m(P_i)\ge pNb/d_i\), proving (3).

<a id="height"></a>
## A common threshold for two fixed varieties

For a unit \(u\) in a number field \(K\), the height convention above gives
\[
 h(u)=\frac{1}{[K:\mathbb Q]}
       \sum_{\sigma:K\hookrightarrow\mathbb C}\max(0,\log|\sigma u|)
 \le H(u).
\]
Each embedding of \(\mathbb Q(u)\) is counted \([K:\mathbb Q(u)]\) times, and the finite places contribute zero.
The sum of the signed logarithms is zero because the norm is a unit in \(\mathbb Z\).
Hence \(h(u^{-1})=h(u)\), and \(H(u^{-1})=H(u)\) by definition.
Raising \(u\) to an integer power \(q\) multiplies both quantities by \(|q|\), and a root of unity as a multiplier preserves both.
These assertions follow by computing in one field containing the numbers being compared.

For a triple of units \(A,B,C\in K\), [Bil97, published edition, p. 465, (1), PDF p. 1](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) gives the tuple height
\[
 \begin{aligned}
 h_3(A,B,C)
   &=\frac{1}{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}
        \max\{0,\log|\sigma A|,\log|\sigma B|,\log|\sigma C|\}\\
   &\le h(A)+h(B)+h(C).
 \end{aligned}
 \tag{11}
\]
Again the finite places vanish, and the complex places occur with both conjugate embeddings.
The inequality holds at each embedding by summing the three positive parts.

In \(\mathbb G_m^3\) over \(\overline{\mathbb Q}\) take the two closed sets
\[
 X_+=\{T(A)=T(B)+T(C)\},\qquad
 X_\times=\{T(A)=T(B)T(C)\}.
\]
For either \(X\) let \(X^*\) be what remains after removing every torsion translate contained in \(X\).
Such a translate is a subtorus multiplied by a torsion point, and the subtorus may have dimension zero.
We use [Bil97, §5, Theorem 5.1(b), p. 474, PDF p. 10](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement), attributed there to Zhang.
It gives \(\inf_{X^*}h_3>0\) whenever \(X^*\ne\varnothing\).
Both sets are defined by fixed Laurent equations, and the theorem permits reducible closed sets.
The [fixed rational function result of C852 v1](Yin_C_G0852_v1.md#fixed-rational-function-height-gap) requires multiplicatively independent inputs.
Here the coordinates may be dependent, so we apply Bil97, Theorem 5.1(b) directly and analyze the contained translates.

Take \(\eta\) to be the minimum of one and the infima for the nonempty complements, omitting empty complements.
Put
\[
              \kappa=\eta/8,\qquad
              D_0=\max\{11,\lceil8/\eta\rceil\}.
 \tag{12}
\]
If \(d_*\ge D_0\) and \(h(z_i)<\kappa H_i\), set \(A=z_i^{d_i}\), \(B=z_{i-1}\), \(C=z_{i+1}\).
Equation (1) places this triple on the corresponding \(X\).
By (8), (11) and (12),
\[
 h_3(A,B,C)\le d_i h(z_i)+h(z_{i-1})+h(z_{i+1})
       <2\kappa+4/d_*\le3\eta/4<\eta.
 \tag{13}
\]
It follows that the triple lies on a torsion translate contained in \(X\).

<a id="characters"></a>
## Passing to a neighbor with larger maximum

On the translate in (13) use coordinates \(t\) of its underlying torus and write
\[
           A=\xi t^a,\qquad B=\beta t^b,\qquad C=\gamma t^c
\]
for integer exponent vectors and roots of unity \(\xi,\beta,\gamma\).
Indeed the coordinate homomorphisms of a torus are Laurent monomials, as follows by comparing coefficients of \(f(st)=f(s)f(t)\) for a nonzero Laurent polynomial \(f\).
As in the [character comparison in C853 v1](Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate), we compare coefficients of distinct Laurent monomials on the entire translate.
We allow coincidences among these characters and give the comparison for each equation below.
The inequality \(h(z_i)<\kappa H_i\) implies \(H_i>0\), so \(A\) is nontorsion at our point and \(a\ne0\).

For \(X_+\) the nonzero term with exponent \(a\) on the left must have a matching term on the right.
Thus \(a\) equals one of \(b,-b,c,-c\).
The corresponding neighbor \(j\) has \(z_j\) equal to \(A\) or \(A^{-1}\) times a root of unity.
Consequently \(H_j=d_iH_i\) and \(h(z_j)=d_i h(z_i)\).

For \(X_\times\), if \(b,c\) were linearly independent over \(\mathbb Q\), the four exponents \(\pm b\pm c\) would be distinct and have nonzero coefficients.
They cannot give the two terms with exponents \(a,-a\).
Moreover some exponent \(\pm b\pm c\) must equal \(a\), even after collecting terms.
Hence \(a,b,c\) span a single rational line.
At our point \(A\) is a root of unity times \(B^{\pm1}C^{\pm1}\), so
\[
                 d_i H_i=H(A)\le H_{i-1}+H_{i+1}.
\]
Choose the neighbor \(j\) with the larger \(H_j\), breaking ties arbitrarily.
We have \(H_j\ge d_i H_i/2>0\), so its character is nonconstant.
The rational dependence on \(a\) gives nonzero integers \(p,q\) and a root of unity \(\zeta\) with \(z_j^p=\zeta A^q\).
Therefore
\[
 |p|H_j=|q|d_iH_i,\qquad |p|h(z_j)=|q|d_i h(z_i).
\]
In either case we have found a neighbor satisfying
\[
       H_j\ge d_i H_i/2>H_i,\qquad
       \frac{h(z_j)}{H_j}=\frac{h(z_i)}{H_i}<\kappa.
\]
Choosing an index of maximal \(H_i\) among those violating the height bound in this fixed finite solution would now give a contradiction.
This proves the first inequality of (4) for all roots by (6).

<a id="factors"></a>
## The cost of one irreducible factor

For any nontorsion root \(z\) of \(P_i\), the monic minimal polynomial \(p_z\) is integral and noncyclotomic.
Its degree \(e\) is greater than one because the only rational units in the ring of algebraic integers are \(1\) and \(-1\).
We use [Dim19, arXiv:1912.12545v1, Theorem 1, p. 1](../literature/pdf/Dim19.pdf#page=1) at the [absolute house bound checked in Smy08-U001](../audits/literature/Smy08/Yin_U001.md#smy08-house).
For a monic irreducible noncyclotomic integer polynomial of degree \(e>1\) this theorem gives a root of modulus at least \(2^{1/(4e)}\).
It follows that
\[
       H(z)\ge\frac{\log 2}{4e},\qquad
       m(p_z)=e h(z)\ge e\kappa H(z)\ge\frac{\kappa\log 2}{4}.
\]
The use of Bil97 and Dim19 is at the level of their checked statements and applicability.
Their original proofs have not been audited here.

Each irreducible factor can be tested using any one of its roots, regardless of how many solutions in (5) produce that root.
The last calculation uses exactly the degree of the selected root.
By additivity of the root formula, every monic divisor of \(P_i\) in \(\mathbb Q[Z]\) of positive measure therefore satisfies the same lower bound when \(d_*\ge D_0\).
The field restriction matters because the linear factor over \(\mathbb C\) at the real exterior root has positive measure less than \(2/d_i\) by (2).
The full estimate (3) already applies at \(d_*\ge11\).
The argument gives no numerical value for the threshold in (12).

<a id="boundary"></a>
## A local cancellation with two independent characters

Allowing the product and one additional summand in a single equation changes the character argument.
For independent torus parameters \(u,v\) the identity
\[
           T(uv)=T(u)T(v)+T(-u/v)
\]
holds because the last term cancels the two cross terms.
Thus \(T(A)=T(B)T(C)+T(D)\) contains the torsion translate parametrized by \((uv,u,v,-u/v)\).
The exponent \((1,1)\) of the first coordinate is proportional to none of \((1,0),(0,1),(1,-1)\).
This identity alone supplies no transfer of the height ratio to a single neighbor.
Whether this cancellation is compatible with the equations at other vertices is a separate question.
The exclusion in (4) concerns the two choices in (1) and leaves the unrestricted Lehmer problem open.

## Assessment history

### Decision cycle-factors

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:31 |
| status | proved |
| reason | I accept the construction and both measure bounds after R3129. The degree decrease in a reduction with a neighboring term excludes any such contribution to the fourth moment trace. At a single nontorsion lift with small ratio the fixed variety theorem forces proportional characters after the stated case distinction, leading to a neighbor with larger maximum at the same ratio. The individual threshold is nonnumerical and does not apply to the mixed equation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1021 v1](#statement) | The integral coordinate equations, the fourth moment lower bound for the full polynomial and the gap for every positive measure factor at sufficiently large minimum power. |
| argument | [Coordinate ring](#basis) | Integral reduction and algebraic multiplicities. |
| argument | [Individual embeddings](#moduli) | The common upper bound and the real solution with exterior lifts. |
| argument | [Fourth moment](#moment) | The diagonal entries and the resulting complete measure. |
| argument | [Fixed varieties](#height) | The tuple height and the common threshold. |
| argument | [Character identities](#characters) | The propagation to a nontorsion neighbor. |
| argument | [Individual factor](#factors) | The normalization by its own degree and the house bound. |
| argument | [Mixed equation](#boundary) | The local cancellation that requires a new argument. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The probability convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The logarithmic measure formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula including circle roots. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#statement) | The Chebyshev and trace conventions. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height versus total measure. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | The tuple height at all embeddings. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | The fixed variety threshold and exact torsion complement. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | The inspected absolute house bound in Dim19, Theorem 1, for degree above one. |
| support | [C853 v1](Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | Character comparison on a prescribed translate. |
| support | [C852 v1](Yin_C_G0852_v1.md#fixed-rational-function-height-gap) | The earlier fixed map test. |
| support | [C1019 v1](Yin_C_G1019_v1.md#statement) | The earlier complete equation. |
| review | [R3129](../audits/reviews/Yin_R_G3129_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cycle-factors)
