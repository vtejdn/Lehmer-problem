---
author: Yin
---

# Rational isometries when some trace conjugate is nonreal

<a id="origin"></a>
## Which changes survive without a common lattice?

On 28 December 2026 UTC a research delegate for Sheng Yin examined in working draft D57 [the nonreal trace case of S39](../strategies/Yin_S_G0039.md#returns) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether one can produce a noncommuting isometry with integral output of positive measure on a [strict record](Yin_C_G0933_v35.md#records), which would contradict minimality by the [strict comparison of C957 v1](Yin_C_G0957_v1.md#large).
The following obstructions use neither minimality of the input nor a lattice invariant under both operators.

<a id="statement"></a>
## The isometry acts on a small subfield and its orthogonal complement

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(d\) and logarithmic Mahler measure \(0<\mu<\log((1+\sqrt5)/2)\), with a root \(\alpha\) of full degree under every positive power.
Use
\[
  K=\mathbb Q(\alpha),\qquad A=M_\alpha,\qquad J(\alpha)=\alpha^{-1},
  \qquad F=K^J,
\]
where \(M_v\) denotes multiplication by \(v\) and \(J\) is the inversion automorphism.
Assume that some conjugate of \(\alpha+\alpha^{-1}\) is nonreal and that \(d\) is sufficiently large.
Let \(U\) be a rational isometry of a Euclidean metric making \(A\) normal and suppose \(U\) is not \(F\)-linear.
Write \(Q(z)=\det(I-zUA)\), so reversing gives the characteristic polynomial with the same integrality and measure.

Take the [classes of C926 v45](Yin_C_G0926_v45.md#lifts).
With \(u\) blocks of inverse pairs there are \(q=u\) classes if all even flips are available and \(q=2u\) classes in the case of two orientations.
Each class contains \(n=d/q\) roots and \(q\ll(\log(3d))^{212}\).
Write \(L\subset K\) for the [fixed field of the class stabilizer](Yin_C_G0345_v277.md#lattice) through \(\alpha\), so that the classes are the fibers of restriction of embeddings to \(L\).
Inversion preserves \(L\) and induces the identity on it precisely when \(q=u\).
Denote the image of a class \(I\) under inversion by \(JI\) and under complex conjugation by \(cI\).
Put \(\Pi=\operatorname{Tr}_{K/L}/n\) with image in \(L\).

After conjugating \(U\) by a multiplication \(M_s\) and pulling back the metric by the same map, the weights in embedding coordinates are constant within each class.
In these coordinates
\[
 \boxed{\quad U=D(I-\Pi)+T\Pi,\qquad
       D=M_a+M_bJ,\quad a,b\in L,\qquad
       T\in\operatorname{GL}_{\mathbb Q}(L).\quad}                     \tag{1}
\]
Here \(D\) is an isometry on \(K\), \(T\) is an isometry on \(L\), and \(\Pi\) is orthogonal projection.
Thus \(h=\operatorname{rank}(U-D)=\operatorname{rank}(T-D|_L)\) lies between one and \(q\).
Conversely these data with class weights positive and equal at conjugate classes give a rational isometry, and \(h>0\) implies failure of \(F\)-linearity.
Conjugation has not changed \(A\) or \(Q\).

<a id="normalization"></a>
## Passing from two diagonal factors to diagonal similarity

Use the embedding coordinates and permutation matrices of [C926 v45](Yin_C_G0926_v45.md#proof), with positive diagonal Gram matrix \(W\) for the given metric.
In the [diagonal equivalence argument](Yin_C_G0926_v45.md#diagonal) the two weight matrices are now equal, so
\[
                      P_cUP_c^{-1}=W^{-1}U^{-t}W .
\]
This is a diagonal similarity over the splitting field.
Indeed on occupied entries the required ratios of diagonal factors lie in that field.
Within each connected component of the undirected graph on the coordinates with an edge for each occupied entry, normalize one factor to one and recover the others along paths by these ratios.
Consistency follows from the original solution \(W\).
Apply field automorphisms to this new identity and use the covariance of \(U\) from C926 v45 (4).
As inverse transpose takes diagonally similar matrices to diagonally similar matrices, every product \(\pi\) of an even number of conjugates of \(c\) satisfies
\[
                          P_\pi UP_\pi^{-1}=H_\pi^{-1}UH_\pi
\]
for an invertible diagonal \(H_\pi\).

By the [unique completion](Yin_C_G0926_v45.md#completion) and its [rational descent](Yin_C_G0926_v45.md#descent), write \(U=D+R\) with \(D\) supported on equal inverse pairs and \(R\) of rank at most one on the rows of each class.
The same diagonal similarity holds separately for \(D\) and \(R\) by uniqueness, since both transformations preserve the rank and support conventions of the completion.
Here \(R\ne0\) by failure of \(F\)-linearity.
Take \(0\ne s\in R(K)\) and conjugate all maps by \(M_s\), replacing \(U\) by \(M_s^{-1}UM_s\) and likewise for \(D,R\).
Each class projection of the image of \(R\) is now the line of constant vectors on that class, since it contains the projection of \(1\).
Diagonal similarity still holds with adjusted diagonal factors.

Use only the [supported permutations of C926 v45](Yin_C_G0926_v45.md#lifts) fixing each class and moving at most three labels.
They are transitive within each class in the sense that any specified point can be sent to any other point there by one such permutation.
As \(P_\pi RP_\pi^{-1}=H_\pi^{-1}RH_\pi\), the class projection of the image forces \(H_\pi\) to be constant on each class.
In \(D\) the diagonal entries are therefore constant on each class.
For the entries at \((x,x^{-1})\) in a fixed row class the transformation multiplies them by one common scalar.
They are either all zero or all nonzero by transitivity.
In the latter case a fixed label outside the support of \(\pi\) forces the scalar to be one.
The same argument applies to \(R\) on each rectangle of a row class and a column class, using the constant rows and a fixed column outside the support.
Thus \(D\) is constant on each indicated type of entry, \(R\) is constant on every such rectangle and \(U\) commutes with the supported permutations.

Write \(W'\) for the pulled back Gram matrix.
The matrix \(P_\pi W'P_\pi^{-1}\) also makes \(U\) isometric, so its ratio to \(W'\) commutes with \(U\).
For a moved coordinate \(x\) there is an occupied entry \(U_{xy}\) outside its own inverse pair with \(y\) fixed by \(\pi\).
Indeed the row of \(R\) is nonzero and constant on some full column class.
Commutation makes the two diagonal ratios at \(x,y\) equal, and at \(y\) the ratio is one.
This proves constancy of the weights on every class.

By rationality the common diagonal and inverse entries of \(D\) are the images of two elements \(a,b\) of \(L\), since the stabilizer of the class through \(\alpha\) fixes each entry value there.
The class averages are precisely \(\Pi\) and \(R=\Pi R\Pi\).
Also \(D\) commutes with \(\Pi\), so \(U\) preserves the orthogonal decomposition into \(L\) and \(\ker\Pi\).
The action of \(D\) on \(\ker\Pi\) is isometric.
For any inverse pair put arbitrary values at the two coordinates and their negatives at a second inverse pair in the same block, matching the classes.
This vector lies in \(\ker\Pi\), and the two pairs have identical weights and matrices.
It follows that each two-by-two matrix is isometric, proving (1).
Conversely \(D\) commutes with the orthogonal projection, and a nonzero rectangle of \(U-D\) contains an entry outside equal labels.

<a id="alternatives"></a>
## Which main terms can occur?

By [C345 v612](Yin_C_G0345_v612.md#compatibility), \(J\) agrees with canonical conjugation on every totally real or CM subfield of \(K\).
In particular an element of \(F\) whose images all have modulus one equals \(\pm1\).
Indeed the field generated by an element of modulus one at all embeddings is totally real or CM, since inversion of that element realizes complex conjugation at every embedding.
More generally, if \(Jv=\pm\bar v\) at all embeddings with one common sign, then the field generated by \(v,Jv\) has conjugation at every embedding, sending \(v\) to \(\pm Jv\) and \(Jv\) to \(\pm v\).
It is totally real if this action is trivial and otherwise is quadratic totally imaginary over the totally real fixed field.
Thus the negative sign forces \(v=0\).

* If \(q=u\), each inverse pair has equal weights and \(D\) has eigenvalues \(a+b,a-b\) evaluated on its class.
  Both elements of \(L\subset F\) have all conjugates of modulus one, so \(D=\pm I\) or \(\pm J\).
* If \(q=2u\), put \(E=L^J\).
  The determinant \(aJ(a)-bJ(b)\in E\) has all images of modulus one, hence is \(\epsilon=\pm1\).
  The inverse matrix for an isometric pair gives \(J(a)=\epsilon\bar a\) at all embeddings.
  If \(a\ne0\) then \(\epsilon=1\), and \(|a_\sigma|\le1\) for every image, strictly if \(b\ne0\).
  If \(cI=JI\) for even one class, its two weights agree and its pair matrix has rows \((a_I,b_I)\), \((\bar b_I,\bar a_I)\).
  Orthogonality then forces \(a=0\) or \(b=0\).
  In particular this applies if a root lies on the unit circle.
  If \(L\) is CM then \(J\) acts as its conjugation, so the same restriction applies.

<a id="estimates"></a>
## Two bounds for a single class

For any class \(I\) write
\[
 f_I(z)=\prod_{x\in I}(1-xz),\qquad \rho=e^{-1/n},\qquad
 \beta_x=x/\max(1,|x|)^2 .
\]
The [sum of reflected energies in C345 v628](Yin_C_G0345_v628.md#energy) only needs the partition into conjugate factors, simplicity and the integral product of discriminants.
Applying that calculation to these \(q\) classes gives
\[
 \sum_I\sum_{j\ge1}\frac{\rho^{2j}}j
                  \left|\sum_{x\in I}\beta_x^j\right|^2
       \le 2(n-1)\mu+q\left[n-1+n\log\frac1{1-\rho^2}\right]
       \ll d\log(3d).
\]
The first term and the radial correction \(\sum_x|x-\beta_x|\le2e^\mu\mu\) give
\[
 \delta:=\max_I\left|\frac1n\sum_{x\in I}x\right|
               \ll q\sqrt{\log(3d)/d}.                                \tag{2}
\]
Also
\[
                  \max_{I,j}|[z^j]f_I|\le
                              \exp(O(\sqrt d\log(3d))).              \tag{3}
\]
Indeed on \(|z|=1\) each exterior root satisfies \(|1-xz|=|x||1-\beta_x z|\).
For \(|w|\le1\) the identity \(|1-\rho w|^2-\rho|1-w|^2=(1-\rho)(1-\rho|w|^2)\) allows replacing each \(\beta_x\) by \(\rho\beta_x\) for a total logarithmic cost at most \(1/2\).
Truncate the logarithmic series after \(N=\lceil 2n\log(3d)\rceil\) terms.
Cauchy–Schwarz bounds the initial sum using the displayed energy and \(\sum_{j\le N}1/j=O(\log(3d))\).
The tail has absolute value at most \(\sum_{j>N}\rho^j n/j\le\rho^N/(1-\rho)=O(1)\).
The ordinary Fourier coefficient bound proves (3).

<a id="inversion"></a>
## Reversing the pairs cannot give positive measure

Suppose \(D=M_bJ\).
For all sufficiently large \(d\), integrality of \(Q\) implies \(m(Q)=0\), uniformly in \(U\), the weights and \(q\).
Put \(B=DA\), \(V=UD^{-1}\), \(V_0=V|_L\), \(C=B^2=M_{bJ(b)}\).
Then \(C=D^2\) is isometric and preserves \(L\), and \(V\) acts as the identity on \(\ker\Pi\).
The rational space \(L+BL\) is a direct sum of dimension \(2q\), as \(D\) preserves \(L\) and \(L\cap AL=0\) by \(\alpha\notin L\).
It is invariant under \(VB=UA\), which on the quotient induces \(B\).
The square on the quotient is induced by \(C\) and all its eigenvalues have modulus one.

Use the coordinates \((v,w)\mapsto v+Bw\) on this sum and equip the domain with the orthogonal sum of two copies of the metric on \(L\).
The matrix representing \(VB\) is
\[
              \begin{pmatrix}
                    (V_0-I)\Pi B|_L& V_0 C|_L\\ I&0
              \end{pmatrix}.
\]
As \(\Pi B|_L=D|_L\,\Pi A|_L\), the norm of this compression is \(\delta\) from (2).
Deleting the top left block gives an isometry, so the logarithmic measure of the restriction is at most \(2q\log(1+2\delta)\).
Its monic characteristic polynomial is rational and divides the integral characteristic polynomial of \(UA\), so is integral.
A rational exterior root would contribute at least \(\log2\).
An exterior root of degree between two and \(2q\) contributes through its entire minimal polynomial more than \(2/\log^3(6q)\) by [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height).
Both alternatives contradict (2) for large \(d\), since \(q\) grows at most as a fixed power of \(\log(3d)\).

<a id="torsion"></a>
## A torsion multiplier needs many dimensions

For sufficiently small \(\mu>0\), if \(D=M_a\) with \(a\) torsion and \(Q\) integral then
\[
                   q\ge h\gg\mu^{-1/3}.                               \tag{4}
\]
Indeed \(a\alpha\) is a unit with inverse \(J(a\alpha)\) by [compatibility](#alternatives).
No two conjugates of \(\alpha\) have torsion quotient, so \(a\alpha\) and all its positive powers have degree \(d\).
Its minimal polynomial \(P_a\) is monic integral and reciprocal of the same degree and measure as \(P\).
If \(P_a\) divides \(Q\), equality of degrees and constant terms gives \(Q=P_a\).
The squared absolute values of the eigenvalues of \(UA\) then sum to those of \(A\), so the [triangularization argument of C957 v1](Yin_C_G0957_v1.md#proof) gives normality of \(UA\).
Thus \(U\) commutes with \(AA^*\), and \(U_{xy}\ne0\) implies \(|x|=|y|\).
Rationality transports the nonzero entry to \((gx,gy)\) for every splitting-field automorphism \(g\), making all conjugates of the algebraic unit \(x/y\) have modulus one.
Its powers have bounded integral minimal polynomial coefficients and bounded degree, so \(x/y\) is torsion.
Full degree under powers forces \(x=y\), contrary to failure of \(F\)-linearity.
Consequently \(P_a\) does not divide \(Q\).
Apply [C933 v183 (18)](Yin_C_G0933_v183.md#separation) to \(Q,P_a\) with span at most \(d\).
The [polar and arc estimate in C957 v2](Yin_C_G0957_v2.md#rank) before the bounded rank specialization applies to \(DA\) and \(UD^{-1}\), giving
\[
 c\mu^{-1/3}\le\int\log^+|Q/P_a|\,d\nu
       \le\|\log|Q/P_a|\|_1\le 3\mu+2\pi h
\]
for circle probability \(\nu\) and an absolute \(c>0\).
This proves (4).

<a id="denominators"></a>
## Eliminating nonintegral multipliers in the two basic actions on the smaller field

Let \(q=2u\), \(E=L^J\), \(D=M_a\), and \(V_0=T(D|_L)^{-1}\).
We prove that \(a\) is torsion whenever \(Q\) is integral and one of the following holds.

1. \(V_0=M_t\) on \(L\).
2. \(V_0=M_tJ\) on \(L\) with \(tJ(t)=1\).

If \(cI=JI\) for some class and \(T\) is \(E\)-linear, these two alternatives exhaust the possibilities.
Indeed an \(E\)-linear map on \(L\) is a sum \(M_t+M_vJ\) by evaluation on \(1\) and a nonzero element anti-invariant under \(J\).
The orthogonality argument at that class in [the main term classification](#alternatives) forces one of the two terms to vanish.
In the reversing case \(tJ(t)\) takes the positive value one at this class, so is one.

Write
\[
 f(z)=N_{K/L}(1-\alpha z)=\sum_{j=0}^n f_j z^j,\quad
 F_1(z)=f(az),\quad F_2(z)=J(f)(z/a).
\]
Here \(J(a)=1/a\) by isometry and the main term classification, and \(J(f)(z)=z^n f(1/z)/f_n\) by inversion of the roots.
The coefficients \(f_j\) are in \(\mathcal O_L\) and \(f_n\) is a unit.
The class polynomials for \(DA\) at the base class and its inverse are \(F_1,F_2\).

More generally let \(G_I(z)=f_I(a_I z)\) and \(X_I=zG'_I/(nG_I)\).
In class coordinates the determinant identity is
\[
        Q=\left(\prod_I G_I\right)
                    \det\left(I+(V_0-I)\operatorname{diag}(X_I)\right).   \tag{5}
\]
Indeed \(UA=(I+(V_0-I)\Pi)DA\), with inclusion of \(L\) understood.
Factor \(I-zDA\) and cyclically interchange the two rectangular maps in the remaining determinant.
Compression of \(-zDA(I-zDA)^{-1}\) to \(L\) has entry \(X_I\) by averaging over that class.

Suppose \(a\) is nonintegral, so that \(v(a)\le-1\) for the integral valuation \(v\) at some prime \(\mathfrak p\) of \(L\).
For \(1\le k\le n\), \(v(k)\le q\log_2 n\), by the norm of the ideal \((k)\).
In both actions we will show
\[
                    v(f_j)\ge j-O(q\log(3n))\qquad(0<j<n),             \tag{6}
\]
allowing valuation \(+\infty\).

In the first case each class factor in (5) has coefficients that are algebraic integers, since it is a polynomial with constant term one whose reciprocal roots belong to the integral characteristic polynomial.
For the base class its coefficient at \(j\) is
\[
                       f_j a^j(n-j+jt)/n .
\]
At \(j=n\) integrality gives \(v(t)\ge n\), so for \(0<j<n\) one has \(v(n-j+jt)=v(n-j)\) for sufficiently large \(d\).
This gives (6).

In the second case the two-class determinant on the base pair is \(1-X_I-X_{JI}\) since \(tJ(t)=1\).
Thus the paired polynomial factor is
\[
                        F_1F_2-\frac zn(F_1F_2)' .
\]
Its coefficients are algebraic integers by the same reciprocal-root argument.
All coefficients of \(F_1F_2\) of degrees \(j<n\) consequently have valuation at least \(-q\log_2 n\) by multiplication by \(n/(n-j)\).
Since \(F_2\) has coefficients integral at \(\mathfrak p\) and constant term one, its formal inverse is integral there too.
Multiplication by this inverse gives (6) for the coefficients of \(f\).

For every \(n/2\le j<n\), a nonzero \(f_j\) would satisfy
\[
 (n/2-O(q\log(3n)))\log2\le \log|N_{L/\mathbb Q}f_j|
                         \ll q\sqrt d\log(3d)
\]
by (6) and (3).
This is impossible for large \(d\) since \(n=d/q\) and \(q\ll(\log(3d))^{212}\).
The reciprocal identity forces all intermediate coefficients to vanish.
The remaining binomial would put two distinct roots of \(P\) in torsion ratio.
Thus \(a\) is integral, and its powers have bounded coefficients in their minimal polynomials because every conjugate has absolute value one.
It is torsion.

<a id="scope"></a>
## Scope of the obstruction

For a single block of inverse pairs and sufficiently small positive measure, every non-\(F\)-linear isometry in (1) giving integral output has \(m(Q)=0\).
Indeed for \(q=1\) the only main terms are \(\pm I,\pm J\).
For \(q=2\) the [orientation field is imaginary quadratic](Yin_C_G0345_v274.md#statement), so \(cI=JI\) and \(E=\mathbb Q\).
The [denominator test](#denominators) leaves only torsion among multipliers.
In both cases (4) excludes the multiplier and the [restriction to twice the small degree](#inversion) excludes positive measure for the reversing main term.

For arbitrary \(u\) the reversing main term remains excluded.
In the even flip case the only remaining possibility for this construction has \(D=\pm I\) and \(h\gg\mu^{-1/3}\).
In the oriented case the same rank threshold holds for every torsion multiplier, including all multipliers covered by the denominator test.
When classes mix in (5), the individual factors used in (6) need not be integral by that argument.
If \(cI\ne JI\) for all classes, the mixed case \(ab\ne0\) in (1) is also unresolved.
These tests do not supply a contradiction on every shrinking sequence.

## Assessment history

### Decision nonreal-trace

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:16 |
| status | proved |
| reason | I accept the representation and the exclusions after checking the action on the small field and the isolated review. The one-block conclusion concerns isometries failing trace-field linearity. General mixing across several classes remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Normal form](#statement) | Both classes of actions and the converse, assuming a nonreal trace conjugate. |
| argument | [Weights](#normalization) | Similarity, constant rows, orthogonal decomposition and descent. |
| argument | [Main terms](#alternatives) | Inversion and the cases where pair mixing is excluded. |
| argument | [Class estimates](#estimates) | The mean root and all coefficients of a class polynomial. |
| argument | [Reversal](#inversion) | A restriction of dimension twice the small degree and the integral height test. |
| argument | [Torsion](#torsion) | Nondivisibility and the rank obstruction. |
| argument | [Valuations](#denominators) | Two actions on the smaller field, integrality at a finite place and elimination of intermediate coefficients. |
| argument | [Scope](#scope) | Single block conclusion and remaining cases. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree record comparison in the motivation. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#large) | Strict descent in the motivating application. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#proof) | Triangularization and covariance in the normal case. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#statement) | Common normality for a moved trace label. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#proof) | Embedding coordinates and covariance. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#diagonal) | Even products of conjugates of complex conjugation. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#lifts) | Class actions and permutations of small support. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#completion) | Uniqueness of the row completion. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#descent) | Rationality and support of the two summands. |
| dependency | [C345 v277](Yin_C_G0345_v277.md#lattice) | Stabilizer field and its embeddings. |
| dependency | [C345 v612](Yin_C_G0345_v612.md#compatibility) | Canonical conjugation in totally real and CM subfields. |
| dependency | [C345 v628](Yin_C_G0345_v628.md#energy) | Reflected energy estimate for the conjugate factors. |
| support | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Degree bound on the measure of an exterior root through its minimal polynomial. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#records) | Assumptions of the linear span theorem. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#separation) | Separation from the torsion multiple. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#rank) | Upper estimate before fixing the rank. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | The imaginary quadratic field in the oriented single block case. |
| review | [R2447](../audits/reviews/Yin_R_G2447_v1.md#finding) | Isolated independent review of (1) through (6), the scope of the single-block conclusion and the required inputs. |

## Current assessment

[Selected decision](#decision-nonreal-trace)
