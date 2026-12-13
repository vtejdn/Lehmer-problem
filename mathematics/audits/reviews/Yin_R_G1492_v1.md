---
author: Yin
---

# Independent review of the cost of lifting Frobenius on the original order

<a id="finding"></a>
## Whole-proof finding for Yin C G0926 v2

At 2026-12-12T17:37 UTC I found the [precision bound](../../claims/Yin_C_G0926_v2.md#statement), its complete argument, both examples and the stated limitations mathematically supported.
In particular, for every rational lift on the original order under the squarefreeness, local invertibility, congruence and size hypotheses of v2, the two covolume-one normal metrics may be chosen independently and
\[
 H_g(A)\ge\frac{h(A)}d\ge\frac{\log q-\log2-257\mu}{32}.
\]
The finding supports adoption at that scope.
It makes no assessment selection and does not complete [Yin's unrestricted Task](../../tasks/Yin_T_G0001_v1.md#contract).

I reviewed for Yin as a separate Codex agent with no role in proof development and no proposer discussion, development account or defense.
I checked the working copies of [v2](../../claims/Yin_C_G0926_v2.md#statement) (SHA-256 `06452847338E4F6E16D77A9BE1FC321FCB66C0A673FA82135A0B30BAA341DF2A`) and [v1](../../claims/Yin_C_G0926_v1.md#statement) (SHA-256 `84DC0F2B2CA2C0CF7DD0E03C8E35132E99EAD60FC95334532B2AE0FF007E9CF3`).
I formed my findings from the fixed mathematics and its inputs before consulting the earlier dependency reviews listed below.
I used no verdict on the companion v1.
My coverage of v1 is confined to the interfaces specified here.

### The finite interval and the two graph arguments

For each fixed \(H\), the map \((X\cap H)+(Y\cap H)\hookrightarrow(X+Y)\cap H\) and the dimension formula give supermodularity in the direction required for maximization.
The possible scores form a finite set even over an infinite field.
Both the sum and the intersection of two maximizers must attain the maximum, so a largest-dimensional maximizer contains every other one.
For \(c<c'\), supermodularity and the two optimality inequalities give \((c'-c)\dim(W_{c'}/(W_c\cap W_{c'}))\le0\).
Thus the greatest maximizers decrease with \(c\).

Shifting the list transports the greatest maximizer to \(UW_c\).
For \(X\subseteq Z\) the added endpoint contributes at most \(\dim(Z/X)\) to the increment, by injection into \(Z/X\), and the removed endpoint subtracts a nonnegative increment.
Hence for \(X=W_{c-1}\), \(Y=UW_c\), the \(F_{c-1}\) increment from \(X\) to \(X+Y\) dominates the shifted \(F_c\) increment there.
The latter dominates the shifted increment from \(X\cap Y\) to \(Y\), which is nonnegative.
Maximality forces equality, and \(X\) contains the resulting maximizer \(X+Y\).
This needs no estimate at \(n=N\), and repetitions in the list count with multiplicity.

There are \(2d+1\) successive comparisons starting from \(W_{4d}\) and at most \(2d\) strict drops.
At an equality, invertibility gives \(UW_c=W_c\).
Here \(4d<c\le6d+1\le7d<N\), including \(d=1\).
Thus \(F_c(G)>(7d-c)d\ge0\), whereas zero and the whole space score \(0\) and \((N-2c)d<0\).
If the maximizer has dimension \(d\), comparison with \(G\) cancels the dimension penalty and gives \(N\dim(W_c\cap G)\ge N(d-r)\) by invariance.

The parametrization by \(x\) in (8) identifies the intersection with \(\ker(Z^nB-BT^n)\).
For \(T\oplus T\), stability under \(\mathbb Q[T]=K\) makes the proper nonzero maximizer a \(K\)-line.
Neither coordinate line meets the graph nontrivially since \(B\) is invertible.
Writing the line as the graph of \(m_z\) gives \(\dim\ker(B-m_z)\ge d-r\), as needed for (9).
For \(T\oplus m_z\) with distinct minimal polynomials, Bézout gives both projections even if \(\mathbb Q(z)\) is a proper subfield.
The first component is zero or all of \(K\).
In the first case every intersection has dimension zero.
In the second each has dimension \(s=\dim W_2\) by invertibility and invariance, so the score is \((N-c)s-cd\le(N-2c)d\).
Both contradict positivity.
With the same minimal polynomial, \(\mathbb Q(z)=K\) by degree, and \(\alpha\mapsto z\) defines an automorphism \(\sigma\) without any normal-extension hypothesis.
Applying (9) to \(\sigma^{-1}B\) and composing on the left gives \(m_b\sigma\) with \(b\ne0\) and unchanged rank error.

### Height and the companion lattice input

The graph on \(D_A\) has volume \(I_A\sqrt{\det(\mathrm{Id}+A^*A)}\) by the Gram determinant and source covolume one.
This part of v1 applies to any rational isomorphism independently of the hypotheses on the two actions in its congruence estimate.
Each ratio \(\sqrt{1+s_i^2}/\max(1,s_i)\) lies in \([1,\sqrt2]\), giving (2).
For (10), clearing denominators gives finite indices.
Restricting to \(D_C\) and killing the image in the intermediate lattice modulo \(D_B\) costs at most \(I_C I_B\), as does intersection for sums.
In singular bases the maximum exterior norm including degree zero is \(e^{E}\), so submultiplicativity in each degree proves the product estimate.
For addition the diagonal and summation together cost at most \(2^k\) at degree \(k\le\operatorname{rank}(B+C)\), with \(E(B\oplus C)=E(B)+E(C)\).
The inverse domain \(BD_B\) has index \(|\det B| I_B\) since both covolumes are one.
Reciprocal singular values cancel the resulting log determinant even with different metrics.

I checked the slope bound through [v1's filtration](../../claims/Yin_C_G0926_v1.md#filtration) and [exterior-power proof](../../claims/Yin_C_G0926_v1.md#crossings).
Bounded integral exterior vectors give attained rank minima, and saturation decreases or preserves volume.
Projection off one subspace contracts the quotient of the other by their intersection.
Saturating their sum gives log-volume submodularity.
Minimizing log volume minus rank times a parameter strictly between adjacent slopes singles out a vertex rank.
Closure under sum and intersection then gives uniqueness.
Comparing intersection at the lower parameter and sum at the higher gives nested vertices.
Lifting sublattices between adjacent vertices proves semistability of each quotient.
The lower polygon gives \(s\lambda_1\) as a lower bound for log volumes of rank \(s\) and \(s\lambda_b\) as an upper bound for rank-\(s\) quotient log volumes by subtraction at corank \(s\).
On a rational decomposable exterior line the wedge of a basis of the saturated plane lattice is primitive by basis extension.
In the dual the corresponding primitive lattice is dual to the quotient by its annihilator, giving the required opposite sign.

The two-flag decomposition works over \(\mathbb Q\) since \(H_{i-1,j}\cap H_{i,j-1}=H_{i-1,j-1}\), exactly the overlap of their two direct sums.
The resulting permutation crosses cut \(i\) upwards \(r_i\) times, so its total positive weight increase is \(D=\sum_i r_i(\lambda_{i+1}-\lambda_i)\).
Taking all \(k\) positive positions is the unique maximizing exterior choice, with \(k=0\) trivial.
Upper triangular factors can only lower weights, with equality only within each original block.
Thus even coincident total weights introduce no competing term.
The maximal component is rank one with decomposable rational vector and covector factors.
Its integral matrix in adapted lattice lifts forces a nonzero integer multiplier of the tensor of primitive generators, by basis extension in each factor.
Passing to orthogonal lifts preserves this component by the same weight argument and identity diagonal blocks.
Its norm is at least \(e^D\) by the primal and dual bounds and at most \(\|\wedge^k T\|\) by orthogonal compression.
Irreducibility forces each proper cut to contribute, and normality identifies \(E(T)\) with the [total logarithmic measure](../../tasks/Yin_T_G0002_v1.md#contract).
Thus \(\lambda_b-\lambda_1\le D\le E(T)=\mu\), including the single-slope case.

For (11), \(J\subseteq D_C\) is primitive and \(CD_C\subseteq qW\) since \(L\cap qL_p=qL\) and division by \(q\) preserves the rational image.
The projected domain has index \(I_C\) in \(L/J\), and the induced map has volume factor equal to the product of the nonzero singular values, using \((\ker C)^\perp\).
Thus \(s\log q+s\lambda_1\le\log\operatorname{vol}(CD_C)\le h(C)+s\lambda_b\).
Both slopes refer to the target copy alone.
This gives (11) also at full rank, with rank zero immediate.
No denominator away from \(p\) was discarded.

### Local precision and the contradiction

Squarefreeness gives the product of finite residue fields, so iterated Frobenius carries the original power basis to each indicated list modulo \(p\).
Their unit determinants give bases over \(\mathbb Z_p\) and full degree over \(\mathbb Q\) for these two powers.
For existence, the universal coefficient map has entries \(c_i^p+pH_i(c)\) with integral \(H_i\), by elementary symmetry and reduction in the formal roots, including the signs at two.
Inputs congruent modulo \(p^s\), \(s\ge1\), give outputs congruent modulo \(p^{s+1}\) by binomial expansion.
Starting with equality modulo \(p\) of input and output and iterating \(j\) times proves the companion congruence.
Identifying the two rational bases therefore gives a lift on the original order at \(p\).
No assertion of an integral basis away from \(p\) or degree preservation for every power is required.

For every admissible \(A\), the first basis expresses \(\alpha^i\) modulo \(q\) as \(f_i(\alpha^a)\) with integer coefficients.
Conjugating by the locally invertible \(A\) gives \(B_i\equiv f_i(T^{pa})\bmod q\), enough for all commutators to vanish modulo \(q\).
Only modulo \(p\) does the proof use \(f_i(T^{pa})\equiv f_i(T^a)^p\equiv T^{ip}\).
The [finite étale comparison](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) has the same discriminant condition.
Neither a chosen local lift nor a global Frobenius automorphism is a premise.

Since \(\alpha\) is a unit, normality on each copy gives \(h(T^\ell)=\ell\mu\) for \(\ell\ge0\).
Each product in the commutator costs at most \(2h(A)+(i+k)\mu\), and negation preserves height.
Thus (11) gives (13) with the single loss \(r_{ik}\log2\) and \(2(i+k)\le32d-4\).
Failure of (5) forces
\[
  0\le 4h(A)+32d\mu
   <\frac d8(\log q-\log2-(257-256)\mu).
\]
The coefficient of \(r_{ik}\) is then positive and \(r=\max r_{ik}<d/8\).
This checks the factors \(32\) and \(257\) without dividing by a possibly nonpositive number, including \(j=0\).

For each fixed \(i\), all \(N\) ranks needed for the first graph argument are available.
It yields \(z_i\ne0\) with error at most \(r\), and \(z_0=1\) by full rank of nonzero multiplication.
For \(i+k<N\) the product error costs at most \(2r\), so the difference of the two proposed multiplications has rank at most \(3r<d\) and must vanish.
Induction using \(k=1\) gives \(z_i=z_1^i\) throughout the interval.
The identity \((m_{z_i}-B_i)A=m_{z_1}^i A-AT^i\) gives the second graph hypothesis with the same \(r\) on the same interval since \(A\) is invertible.
In particular \(z=z_1\) is a conjugate, and the additional approximation of \(A\) by \(m_b\sigma\) is valid but dispensable.

The trace Gram determinant is the square of the Vandermonde determinant and is a \(p\)-unit.
The integral traces against the power basis therefore put every algebraic integer of \(K\), in particular \(z\), in \(L_p\).
All minors of order \(r+1\) of the \(p\)-integral matrix \(m_z-B_1\) vanish over \(\mathbb Q\) and remain zero on reduction.
Hence multiplication by \(\Delta=z-\alpha^p\) has residue rank at most \(r\).
The identity for \(\Xi\) follows by dividing the polynomial identity \(X^p-Y^p=(X-Y)^p\) in \(\mathbb F_p[X,Y]\) before evaluation.
Thus \(m_\Xi\) reduces to \(m_\Delta^{p-1}\), valid for zero divisors and for \(p=2\).
Each matrix separately admits invertible lifted row operations making at least \(d-r\) rows divisible by \(p\).
Their determinants are integral norms, giving the combined exponent \(2(d-r)\).

At v2 line 286 the implicit input is \(\mu>0\) for a nontorsion unit.
The \(d\) embeddings count multiplicities even if a power has smaller degree, and \(\sigma\) permutes those embeddings.
The sums \(p\mu\) and \(p^2\mu\) differ, so the norm of the product is nonzero.
The pointwise bound \(|x-y|\le2\max(1,|x|)\max(1,|y|)\) now gives
\[
 \tfrac74 d\log p<2(d-r)\log p
 \le\log|N_{K/\mathbb Q}(z^p-\alpha^{p^2})|
 \le d\log2+p(p+1)\mu,
\]
contradicting (4).
The two uses of the same low residue rank are legitimate even when the factors coincide modulo two.

### Examples and range of the obstruction

I checked the [Salem factor](../../claims/Yin_C_G0345_v286.md#salem) back through the negative completions.
The cubic \(f(Z)=Z^3-Z-1\) has discriminant \(-23\), real root \(1<\theta<4/3\) and other roots of modulus \(\theta^{-1/2}\).
For each \(n\ge8\), strict domination of \(t f^*\) by \(Z^n f\) on the circle for \(0<t<1\) gives \(Z^n f-tf^*\) exactly \(n+2\) interior roots with multiplicity.
Continuity leaves at most one exterior root at \(t=1\).
The derivative \(7-n<0\) at one and positivity at \(\theta\) give exactly one, simple, with only its reciprocal inside by anti-reciprocity.
The product of root moduli of each monic unit factor is one, forcing the pair into one irreducible factor and leaving only cyclotomic factors.
At this exterior root \(\gamma_n\), the next completion has value \((\gamma_n-1)\gamma_n^nf(\gamma_n)<0\), so the roots strictly increase.
Since \(\gamma_n\ge\gamma_8>1\) and \(\gamma_n<\theta\), the equation \(f(\gamma_n)=\gamma_n^{-n}f^*(\gamma_n)\to0\) gives the limit \(\theta\).
The family in v2 takes \(\beta_h=\gamma_{60h+2}\).

I checked the primitive substitutions \(\zeta^2,-\zeta,-\zeta^2\) for odd order, order divisible by four and twice odd order respectively.
In the last case the exponent for order \(2m\) is \(m+2\), coprime to \(2m\).
Exact polynomial expansion verified all three [eliminants](../../claims/Yin_C_G0345_v131.md#torsion) and zero remainders for delays \(1,2,4,6\) at orders \(3,5,12,30\) respectively.
Each class is unique since \(f(\zeta)\ne0\) and \(\zeta\) is primitive.
Only orders one and five survive at \(60h+2\).
The geometric quotient has values \(1-12h\) and \(1+12h(3\pm\sqrt5)/2\) there, so removal is exact and leaves the irreducible degree-\(60h\) Salem minimum.

With \(Q=Z^5-1\), \(a_0=Z^2f\) and \(B_h=(Z^{60h}-1)/Q\), differentiating \(P_h=1+a_0B_h\) gives \(QP_h'=B_h(a_0'Q-a_0Q')+60h\,a_0Z^{60h-1}\).
The bracket reduces to \(Z^2(Z^2+Z+1)^2\) at two and \(2Z(Z+1)^6\) at three.
At either prime \(P_h=1\) on the zeros of \(Q\) since \(12h=0\) in the residue field.
Zero is excluded by the constant term, and any remaining repeated root would have \(B_h\ne0\) and annihilate the bracket.
Its order would be three in characteristic two or two in characteristic three, in either case forcing \(B_h=0\).
These are uniform identities for all \(h\ge1\).

Here \(p(p+1)\le12\), \(d_h\ge60\), \(\mu_h<\log\theta<\log2\) and the threshold in (4) is at least \(\tfrac34\log2\).
Hence \(p(p+1)\mu_h/d_h<\tfrac15\log2\), and substitution in (2) and (5) gives the claimed uniform graph bound.
In general for fixed \(p\), bounded \(\mu\) and \(d,j\to\infty\), (4) eventually holds and both normalized costs \(h(A)/(d\log q)\) and \(H_g(A)/\log q\) have lower limit at least \(1/32\).
The Salem examples have positive limiting measure.
This leaves other lattices, repeated reduction and the saving below \(1/2\) in [v1's graph test](../../claims/Yin_C_G0926_v1.md#powers) undecided.

For the quadratic example the discriminant is five, the reduction \(Z^2+Z+1\) is separable, and \(3-\alpha-\alpha^2=4(1-\alpha)\).
Each squaring gains at least one binary digit because the sum of the two congruent elements is even.
Conjugation preserves \(L\) and intertwines the indicated powers modulo \(2^{j+1}\).
It is an isometry of the equally scaled embedding spaces with index one, giving \(h(A)=0\) and \(H_g(A)=\tfrac12\log2\).
The proposed lower bound diverges with \(j\), while \(3\log\alpha>\tfrac34\log2\) violates (4).
Thus deleting (4) altogether would make (5) false.
It does not establish optimality of the threshold.

### Source checks and review limits

[KP23](https://par.nsf.gov/servlets/purl/10521213#page=1), Theorems A and B(ii), pp. 1975–1976, concern an invariant collection and a finite Galois operator problem.
In [PR26 v1](https://arxiv.org/pdf/2612.00906v1#page=6), the proof of Theorem 3.1 on pp. 6–7 takes the greatest minimizer of a sum of symmetric rank distances (2.4) on the interval between the meet and join of a finite orbit.
For the list in v2 that sum is \(Nd-2F_{N/2}(W)\).
Both attributions are accurate.
The variable penalty and endpoint argument in v2 supply the finite-interval conclusion independently.
I checked the slope convention and filtration attribution against [Grayson, §1, pp. 605–610](https://pazuki.perso.math.cnrs.fr/index_fichiers/grayson1.pdf#page=7), especially 1.8–1.10, 1.12, 1.15–1.16 and 1.18–1.23.
Observation 1.22 is about isometries and supplies no expansion estimate here.

For the coefficient step I checked the integral and residue-field symmetric polynomial statements in [Keith Conrad, *Symmetric Polynomials*, Theorem 4.3 and preceding paragraph, p. 13](https://kconrad.math.uconn.edu/blurbs/galoistheory/symmfunction.pdf#page=13).
Uniqueness after reduction justifies the universal coefficient congruence.
For the disk comparison I checked [Sha23, Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) with its multiplicity convention.
At adoption the implicit positivity at line 286 should be linked to [Kronecker as recorded in Smy08, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) in the dependency list.
The irreducible nonzero case suffices both there and for each residual factor in the Salem argument.
Indeed at measure one the monic polynomials of all power lists have bounded integer coefficients, so a nonzero root has only finitely many distinct powers.
The premise is resolved.
I accepted these standard inputs at statement and applicability depth without auditing the original external proofs.

After the direct checks I compared the earlier findings on [coefficient powering](Yin_R_G1126_v1.md#finding), [symmetric coordinates](Yin_R_G0562_v1967.md#finding), [negative completions](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer), [Salem minima](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) and [small primes](Yin_R_G0562_v287.md#salem-unramified-prime-windows).
The [local comparison review](Yin_R_G0519_v1.md#current-prime-repetition-finding) is self-review.
None of these supplies a verdict for v2.
This is a mathematical proof review with exact polynomial identity checks, without proof-assistant verification or a whole-proof verdict on v1.
A decision relying on v1 should select its exact supporting sections below, independently of any later revision or broader verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Precision bound](../../claims/Yin_C_G0926_v2.md#statement) | All hypotheses, metrics, indices, (1)–(5), arbitrary lifts and growing-degree consequence. |
| [Finding](#finding) | [Finite interval](../../claims/Yin_C_G0926_v2.md#window) | Full lemma (6)–(7), attribution, endpoint shift, counts and dimension conclusion. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_G0926_v2.md#graphs) | Both applications of (8), (9), conjugacy and the semilinear approximation. |
| [Finding](#finding) | [Rational heights](../../claims/Yin_C_G0926_v2.md#height) | All of (10)–(11), quotient metrics, indices and rank extremes. |
| [Finding](#finding) | [Original order](../../claims/Yin_C_G0926_v2.md#local) | Power bases, existence, (12) for every lift and trace integrality. |
| [Finding](#finding) | [Precision proof](../../claims/Yin_C_G0926_v2.md#precision) | (13), both rank arguments, constants, two norm divisibilities, nonvanishing and contradiction. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0926_v2.md#salem) | Every positive index at two and three, uniform graph cost and limiting scope. |
| [Finding](#finding) | [Quadratic case](../../claims/Yin_C_G0926_v2.md#small-degree) | All precisions, both costs and failure without the size restriction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v2.md#scope) | Actual dependence and remaining graph and Lehmer questions. |
| [Finding](#finding) | [Companion inequalities](../../claims/Yin_C_G0926_v1.md#statement) | Exterior norms, normal expansion, simultaneous inequality and irreducible slope spread only. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Vertex chain, semistable layers, sublattice and quotient bounds, decomposable primal and dual bounds. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_G0926_v1.md#crossings) | Full proof of the simultaneous inequality through integral and orthogonal splittings. |
| [Finding](#finding) | [Graph formula](../../claims/Yin_C_G0926_v1.md#graph) | Domain and Gram formula (4) only. |
| [Finding](#finding) | [Power test](../../claims/Yin_C_G0926_v1.md#powers) | Comparison with the coefficient one half only. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) at the required prime powers for lift existence. |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Universal monic contraction and iteration including two. |
| [Finding](#finding) | [Local setting](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | Comparison of residue algebra and Frobenius only. |
| [Finding](#finding) | [Family statement](../../claims/Yin_C_G0345_v286.md#statement) | Polynomial (1), degree, Salem minimum and monotone limit. |
| [Finding](#finding) | [Family proof](../../claims/Yin_C_G0345_v286.md#salem) | Exact cofactor, multiplicity and identification of the Salem factor. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G0345_v131.md#minus) | Exterior pair, cyclotomic complement and increasing limit. |
| [Finding](#finding) | [Torsion table](../../claims/Yin_C_G0345_v131.md#torsion) | Primitive substitutions, eliminants and all possible residue classes. |
| [Finding](#finding) | [Cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Pisot seed and upper bound for its real root only. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0345_v287.md#derivative) | Polynomial identity (5) and repeated-root condition. |
| [Finding](#finding) | [Small characteristics](../../claims/Yin_C_G0345_v287.md#small-primes) | Squarefreeness at two and three for all positive indices. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict unit-circle inequality and multiplicity for the negative completion. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Positivity for the nontorsion unit and the residual irreducible factors of measure one. |
