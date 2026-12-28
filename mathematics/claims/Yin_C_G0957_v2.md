---
author: Yin
---

# Isometries of a lattice carrying a reciprocal unit with totally real trace

<a id="origin"></a>
## Which isometries can preserve the original order?

I developed this argument for Sheng Yin on 28 December 2026 UTC for the [common lattice test in S39](../strategies/Yin_S_G0039.md#allocation) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate's [strict descent](Yin_C_G0957_v1.md#strict) permits an integral characteristic polynomial without requiring an invariant lattice.
I use the [reduction on a trace line](Yin_C_G0926_v47.md#binary) for the isometry itself, then compare its square with the identity through [polar spectra](Yin_C_G0950_v1.md#polar).
This distinguishes changes of the trace operator available on a common lattice from the skew-adjoint perturbations in the [rational determinant test](Yin_C_G0957_v1.md#test).

<a id="statement"></a>
## The isometry group and the two dimensions of a splitting

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(2n\) and logarithmic Mahler measure \(\mu>0\).
Suppose each positive power of a root \(\alpha\) has degree \(2n\) and \(\tau=\alpha+\alpha^{-1}\) is totally real.
Write
\[
 K=\mathbb Q(\alpha),\qquad F=\mathbb Q(\tau),\qquad
 \delta=\alpha-\alpha^{-1},\qquad A=M_\alpha,\quad H=M_\tau ,
\]
where \(M_x\) denotes multiplication by \(x\) on \(K\).
Let \(J\) send \(\alpha\) to \(\alpha^{-1}\), so \(K=F\oplus\delta F\).
Use \(S\) for the monic minimal polynomial of \(\tau\).
Fix any full lattice \(L\subset K\) with \(AL=L\) and any Euclidean metric on \(K\otimes_{\mathbb Q}\mathbb R\) making \(A\) normal.
Write \(G\) for the group of all isometries preserving \(L\).
All its members are rational, and it is finite since the images of lattice basis vectors have prescribed lengths.
Set
\[
           k=\dim_{\mathbb F_2}\ker(H:L/2L\longrightarrow L/2L).
\]
Here \(H=A+A^{-1}\) preserves the lattice by inclusion.
For \(L=\mathbb Z[\alpha]\) we have \(k\le2\), by [multiplication by \(z^{-1}(z+1)^2\) modulo \(P\)](Yin_C_G0926_v47.md#binary).
The same bound holds on any lattice cyclic for \(A\) modulo two, since its reduction has dimension \(2n\) and is then the same cyclic module.

For every fixed bound on \(k\), all the following conclusions hold when \(\mu\) is sufficiently small in terms of that bound.
They require no minimality among polynomials.

1. \(G\) is an elementary abelian two-group.
   Its \(F\)-linear subgroup consists of \(I,-I\) and at most one pair \(\pm M_vJ\).
2. If any member is not \(F\)-linear, there is a single \(F\)-line \(X=sF\) with an orthogonal decomposition \(K=X\oplus\delta X\) after scalar extension.
   Up to an overall sign, every member fixes \(\delta X\) pointwise and acts on \(X\) by \(I-2E\) for an orthogonal rational projection \(E\).
   The projections commute.
   For \(\Lambda=L\cap X\),
   \[
                         2E\Lambda\subseteq\Lambda,\qquad
                         EH\Lambda\subseteq\Lambda.                  \tag{1}
   \]
3. For each such \(E\) of rank \(0<r<n\), the two compressions of \(H|_X\) to its image and kernel have integral characteristic polynomials.
   Their reciprocal lifts both have measure strictly below \(\mu\).
   For a [strict degree record](Yin_C_G0933_v35.md#records) both lifts have measure zero.
   Along any sequence with \(\mu\to0\) the minimum of \(r,n-r\) tends to infinity uniformly over these choices.
4. If \(S(0)\) is odd, every simultaneous eigenspace in \(X\) on which some normalized member acts by minus one can have its sign changed separately while fixing all other spaces and \(\delta X\).
   In particular the distinct nontrivial characters occurring on \(X\) are independent, and
   \[
                               \log |G|=o(n)                         \tag{2}
   \]
   along such a sequence, also if there are no members outside the \(F\)-linear subgroup.

Statements about orthogonality and eigenspaces of rational subspaces refer to their real extensions.
The reciprocal lift of a monic polynomial \(f\) of degree \(a\) is \(z^a f(z+z^{-1})\).

<a id="rank"></a>
## A bounded rank perturbation cannot give a different measure

Here is the analytic input, for arbitrary signatures.
Let \(A\) be normal with integral characteristic polynomial, \(|\det A|=1\), \(m(\chi_A)=\mu\), and let \(V\) be an isometry with \(\chi_{VA}\) integral and \(h=\operatorname{rank}(V-I)\).
For every fixed bound on \(h\) and sufficiently small \(\mu\),
\[
                                m(\chi_{VA})=\mu .                    \tag{3}
\]
To prove this, put \(F_B(z)=\det(I-zB)\).
For the unitary polar factor \(U\) of \(A\), that of \(VA\) is \(VU\).
Since both singular expansions equal \(\mu\), the [polar bound (1)](Yin_C_G0950_v1.md#polar) gives \(m(\chi_{VA})\le\mu\) and
\[
 \left\|\log|F_A|-\log|F_U|\right\|_1\le\mu,\qquad
 \left\|\log|F_{VA}|-\log|F_{VU}|\right\|_1\le2\mu .
\]
The norms use circle probability.

The eigenvalue counts of \(U,VU\) differ by at most \(2h\) on every arc.
Indeed an open arc with distinct endpoints consists of the circle points satisfying \(\Re(e^{-it}z)>a\) for suitable \(t,a\).
The corresponding Hermitian parts of \(U,VU\) differ by rank at most \(2h\).
Intersecting a positive subspace after subtraction of \(aI\) with the kernel of the difference loses at most \(2h\) dimensions, and we may interchange the two matrices.
Moving endpoints away from the finite spectra gives the half-open version, and inversion preserves the bound.

For the analytic logarithm of \(F_U/F_{VU}\) vanishing at zero the imaginary boundary part has oscillation at most \(2\pi h\) by the [argument of each projected root](Yin_C_G0934_v15.md#phase).
Indeed the slopes cancel and the sum of jumps on each arc is the signed count difference times \(\pi\).
The mean is zero, and positive Fourier frequencies give equal squared norms of the real and imaginary parts.
The boundary passage holds in \(L^2\) by square summability for the individual logarithms.
Thus the real part has \(L^1\) norm at most \(2\pi h\), giving
\[
                  \left\|\log|F_A/F_{VA}|\right\|_1\le3\mu+2\pi h.
\]
Both integral polynomials have constant term one, and their measures equal those of the characteristic polynomials by reversal.
For \(\mu\le1\) and fixed rank bound, the [logarithmic quotient theorem](Yin_C_G0147_v198.md#gap) makes the quotient a finite signed product of binomials once \(2\mu\) is sufficiently small.
Integrating the logarithm proves (3).
No common invariant lattice was used in (3).

<a id="square"></a>
## Bounding the rank of the square

As \(\mu\to0\), the degree tends to infinity by finiteness of the integral coefficient lists in bounded degree with bounded measure, using the elementary symmetric functions.
There is a real embedding because a nonreal root with real trace lies on the unit circle.
There is also a nonreal embedding for small \(\mu\), since if all roots were real then \(|x^2-1|<1\) for every root \(x\) when \(e^\mu<\sqrt2\), contradicting the nonzero integral norm of \(\alpha^2-1\).
Here reciprocity gives \(e^{-\mu}\le|x|\le e^\mu\).

Any \(F\)-linear member of \(G\) is \(M_a+M_bJ\).
At a nonreal inverse pair the two coordinates have equal metric weights.
The two columns of the block are \((a_x,\overline{b_x})\) and \((b_x,\overline{a_x})\) in the notation of [C957 v1](Yin_C_G0957_v1.md#degeneracy).
Orthogonality gives \(2\overline{a_x}b_x=0\), so one of \(a,b\) vanishes.
An isometric multiplication equals \(\pm I\) by the real embedding.
For \(M_bJ\) the square is multiplication by \(bJ(b)\), which at the nonreal pair has positive value, so the square is \(I\).
Two such maps differ by at most an overall sign.

Take any other member and choose its overall sign to have the [normal form of C957 v1](Yin_C_G0957_v1.md#real).
Call the result \(B\).
Then \(B\) acts by an orthogonal \(T\ne\pm I\) on \(X=sF\), and is the identity on the orthogonal complement \(\delta X\).
The weights after scaling by \(s\) agree within each inverse pair by that proof.
The intersection \(\Lambda=L\cap X\) spans \(X\) by clearing denominators and is primitive in \(L\).
For \(x\in\Lambda\) the identity \(2Ax=Hx+\delta x\) gives
\[
                (T-I)Hx=2(B-I)Ax\in2\Lambda .                       \tag{4}
\]
The inclusion uses \((B-I)L\subseteq L\cap X\).
Hence on \(\Lambda/2\Lambda\) the rank of \(T-I\) is at most the nullity of \(H\), at most \(k\) by primitivity.

Let \(a=\operatorname{rank}(T-I)\) and \(b=\operatorname{rank}(T^2-I)\).
The product of \(1-\lambda\) over all eigenvalues of \(T\) different from one, with multiplicity, is a nonzero integer divisible by \(2^{\max(0,a-k)}\).
Indeed the product is the sum of the principal minors of order \(a\) of \(I-T\).
Each minor has rank at most \(k\) modulo two, so integral row swaps and additions leave at least \(a-k\) even rows when \(a>k\).
This is the [minor argument for the trace line](Yin_C_G0926_v47.md#binary).

On removing both signs, the \(b\) remaining eigenvalues have \(\prod|1+\lambda|\ge1\), by dividing the integral characteristic polynomial by its monic sign factors and evaluating at minus one.
For \(b>0\) their mean of \(|1+\lambda|^2\) is therefore at least one.
Since \(|1+\lambda|^2+|1-\lambda|^2=4\), the product of \(|1-\lambda|\) on this list is at most \(3^{b/2}\).
Including the eigenvalues minus one gives
\[
               2^{a-k}\le 2^{a-b}3^{b/2},\qquad
               b\le\frac{k\log 2}{\log(2/\sqrt3)}.                  \tag{5}
\]
This holds also for \(b=0\).
Now \(V=B^2\) preserves the lattice and has \(\operatorname{rank}(V-I)=b\).
For bounded \(k\), (3) gives \(m(\chi_{VA})=\mu\) at sufficiently small \(\mu\).
If \(T^2\ne I\), the [strict inequality](Yin_C_G0957_v1.md#strict) applies to \(T^2\) in the same trace metric after conjugation by \(M_s\), a contradiction.
Thus \(B^2=I\).
Every element of \(G\) squares to \(I\), proving commutativity by applying this to products.

<a id="line"></a>
## One common line for the moving coordinates

For a non-\(F\)-linear member the choice of sign above is unique, since the minus eigenspace \(Y\) has dimension strictly between zero and \(n\), and the other eigenspace has dimension greater than \(n\).
The \(F\)-line containing \(Y\) is uniquely \(X\), as any nonzero vector determines its \(F\)-line.
The fixed space contains exactly one \(F\)-line, namely \(\delta X\), since two distinct such lines span \(K\).

Suppose two normalized members have different lines \(X_1,X_2\).
Their minus spaces meet trivially, so the two commuting orthogonal projections onto them have product zero.
The minus space of their product is therefore the sum of those two spaces and cannot be contained in an \(F\)-line.
Its fixed space is the intersection of the fixed spaces, so it contains no \(F\)-line since \(\delta X_1\ne\delta X_2\).
This is impossible for a non-\(F\)-linear element in either sign.
It is also impossible for an \(F\)-linear involution, whose two eigenspaces are \(F\)-subspaces and at least one contains a line.

If there is any non-\(F\)-linear member, every \(F\)-linear member preserves its minus space by commutativity, hence also the common line \(X\) and its orthogonal complement \(\delta X\).
Its restrictions are scalar signs on the two \(F\)-lines.
Normalizing by the sign on \(\delta X\) thus gives a subgroup \(G_0\) fixing \(\delta X\) pointwise and \(G=\{\pm I\}\times G_0\).
The orthogonal projections \(E=(I-T)/2\) on \(X\) commute.
They satisfy (1) by lattice preservation and (4), also for a scalar sign on \(X\).

<a id="compressions"></a>
## Why both complements matter

For \(0<r<n\) the projection \(I-E\) on \(X\) also satisfies (1).
The endomorphism \(EH\) of \(\Lambda\) has characteristic polynomial divisible by \(z^{n-r}\), with quotient the characteristic polynomial of the compression to \(EX\).
Indeed the range is contained in \(EX\), and the restriction there is the compression.
This proves integrality, and the same proof works for the complementary compression.

For either \(D=E\) or \(D=I-E\), put \(V_D=I-2D\) on \(X\) and \(V_D=I\) on \(\delta X\).
These are rational isometries, although the second need not have been supplied by \(G\).
After scaling by \(s\), the [determinant identity](Yin_C_G0957_v1.md#test) gives
\[
           \chi_{V_D A}(z)=(z^2-1)^{\operatorname{rank}D}
                          z^{\dim\ker D} f_{\ker D}(z+z^{-1}),        \tag{6}
\]
where the kernel is taken on \(X\), and \(f_{\ker D}\) denotes the characteristic polynomial of the compression there.
In particular both outputs are integral.
The strict comparison in [C957 v1](Yin_C_G0957_v1.md#strict) gives measure below \(\mu\) for each lift, hence zero for a strict record.
If either dimension stayed bounded along a subsequence, choosing \(D\) of that rank would contradict (3).
This proves the uniform dimension assertion.

Conversely, an orthogonal rational projection \(E\) on \(F\) satisfying (1) on an \(H\)-invariant full lattice \(\Lambda\subset F\) supplies a common lattice, provided the metric on \(F\) is diagonal in the embeddings.
Use \(L'=\Lambda\oplus\alpha\Lambda\), which is stable under \(A\) and \(A^{-1}\) by \(\alpha^2=\tau\alpha-1\).
Extend the positive weights equally to each pair of embeddings to make \(A\) normal.
Act by \(I-2E\) on \(F\) and by the identity on \(\delta F\).
In the coordinates \(a+\alpha b\) the change is addition of \(-2Ea-EHb\), which belongs to \(\Lambda\) by (1).
This is an involution, so it preserves \(L'\) in both directions.
No congruence bound on \(k\) is needed for this converse.

<a id="characters"></a>
## Separate changes of sign for odd constant trace term

Suppose \(S(0)\) is odd.
On \(\Lambda\), the operator \(H\) is invertible modulo two by its characteristic polynomial \(S\).
Writing \(x=Hy+2z\) for \(x,y,z\in\Lambda\) now gives \(Ex\in\Lambda\) by (1).
All the projections on \(X\), including their complements, preserve \(\Lambda\) by inclusion.

Take a basis of \(G_0\) over \(\mathbb F_2\), with respective minus projections \(E_i\) on \(X\).
The simultaneous eigenspace for a character \(\chi\) has orthogonal projection \(P_\chi\) on \(X\) equal to the product of \(E_i\) at the generators with negative sign and \(I-E_i\) at the others.
Extend \(P_\chi\) by zero on \(\delta X\).
If \(\chi\) is nontrivial, apply a factor \(E_i\) of the first type first, extended by zero as well.
Then \(2E_i L\subseteq\Lambda\) because this is the image of \(L\) by the identity minus the corresponding normalized isometry.
The other factors preserve \(\Lambda\), so \(2P_\chi L\subseteq\Lambda\).
Thus the sign change \(I-2P_\chi\) belongs to \(G_0\).

Evaluating any relation among the distinct nontrivial occurring characters at these separate sign changes proves independence.
Those characters also separate the members of \(G_0\), since their joint kernel acts as the identity on \(X\) and \(\delta X\).
Hence their number is \(\log_2 |G_0|\).
If their number exceeds one, the ranks of their projections tend uniformly to infinity by the dimension assertion, and their sum is at most \(n\).
Together with \(|G|\le4\) in the \(F\)-linear case, this proves (2).

The result excludes the skew-adjoint term in the rational compression test on the original order in this range, since an orthogonal involution is the identity on the complement of its minus space.
It gives no existence theorem for a nontrivial projection and leaves open the use of rational changes that preserve no common lattice.

## Assessment history

### Decision linear-isometry-group

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:51 |
| status | proved |
| reason | I accept the conclusions for linear isometries of the lattice. The reduction modulo two controls the rank of the square, and strict descent then makes every isometry an involution. The unique line in the second assertion is the one carrying the normalized action of the entire group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Group](#statement) | Linear lattice isometries, a common line realizing the normalized action, complementary dimensions and growth. |
| argument | [Bounded rank](#rank) | Polar spectra, arc counts and the logarithmic quotient theorem without a common lattice. |
| argument | [Square](#square) | Real and nonreal embeddings, rescaling, reduction at two and the rank bound (5). |
| argument | [Line](#line) | Commuting involutions and the unique line carrying all the normalized minus spaces. |
| argument | [Compressions](#compressions) | Integrality on both summands, measure, dimension growth and converse construction. |
| argument | [Characters](#characters) | Odd constant term, individual sign changes and the size of the group. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#selection) | Normal embedding metric. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#proof) | Singular expansion and multiplication in embedding coordinates. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#degeneracy) | Trace-linear blocks at a nonreal pair. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#real) | Rescaling and paired weights. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#strict) | Strict decrease for a nonidentity trace operator. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#test) | Determinant when the skew-adjoint part vanishes. |
| dependency | [C926 v47](Yin_C_G0926_v47.md#statement) | Common normality with fixed measure ceiling. |
| dependency | [C926 v47](Yin_C_G0926_v47.md#binary) | Cyclic reduction, primitive intersection and minor divisibility. |
| dependency | [C950 v1](Yin_C_G0950_v1.md#polar) | Two estimates for the logarithmic comparison to the polar factor. |
| dependency | [C934 v15](Yin_C_G0934_v15.md#phase) | Individual logarithms at the boundary. |
| dependency | [C147 v198](Yin_C_G0147_v198.md#gap) | Finite quotient conclusion with bounded logarithmic norm. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree condition for the two integral lifts. |
| review | [R2445](../audits/reviews/Yin_R_G2445_v1.md#finding) | Isolated independent review of the full statement and converse, (1) through (6), and the used mathematical passages of C957 v1 and its other inputs. |

## Current assessment

[Selected decision](#decision-linear-isometry-group)
