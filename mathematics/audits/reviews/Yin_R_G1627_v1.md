---
author: Yin
---

# Independent review of polynomial graph comparisons and the half-degree Hankel determinant

<a id="finding"></a>
## Finding on Yin_C_G0926_v13

At 2026-12-13T03:58 UTC I completed this whole-proof review for Sheng Yin of [C926 v13](../../claims/Yin_C_G0926_v13.md#statement), lines 1–283, SHA-256 `4D7A72199CE6439CB5FC9BB65A0641E5F45A41DFDED98CAC5ABD75B7B635BF48`.
I was the independent Codex reviewer in a separate context and took no part in development or repair.
I received the fixed input and the review assignment without proposer discussion, defense or an earlier verdict on this candidate.
I examined the statements, proofs, necessary earlier arguments and source passages and formed my findings before consulting the earlier project review findings.

**I recommend a proved assessment of the whole argument with \(u\in\{1,\ldots,n\}\) in (10).**
Line 241 leaves the domain implicit, and lines 249–252 use \(u\) as a polynomial multiplicity.
Make the integer restriction explicit in any selection of this result.
I reject the real-interval interpretation of (10) by the example below.
The coalescence result needs only \(u=1\), and the graph bounds and final implication hold independently of (10).
I found no other mathematical gap or unresolved necessary input.
This finding makes no adoption or Task decision.

### The displacement and the degree bound

On the space of maps from the first space to the second, left multiplication by \(Y\) commutes with right multiplication by \(X\).
The numerator of the divided difference vanishes on \(z=w\), and division reduces each separate degree bound to \(n-1\).
Applying the cleared identity to \(A\) therefore gives exactly the sum in (3), with no division by a spectral difference.
Factoring the displacement through \(r\) coordinates gives the displayed matrices with ordinary transposes, even for rank zero.
Each outer matrix has size \(d\) since \(rn=d\).
Simultaneously regrouping rows and columns turns the middle matrix into \(r\) copies of \(B\).
For \(z^n,1\) the coefficients are one precisely on \(i+j=n-1\) and zero elsewhere.
Thus the product of the outer determinant moduli is \(|\det D_{A,n}|\), even if it is zero.
In particular no cancellation of a singular factor is needed.

For \(F\) of degree \(n\), leading coefficient \(c\) and distinct roots \(x_i\), the evaluation matrix \(V=(x_i^j)_{1\le i\le n,\,0\le j<n}\) gives
\[
 V B V^t=\operatorname{diag}(F'(x_i)G(x_i)),\qquad
 \prod_i|F'(x_i)|=|c|^n|\det V|^2 .
\]
Using \(1,\ldots,z^{n-1},F,\ldots,z^{n-1}F\) as the target basis for the Sylvester columns costs \(|c|^n\) by triangularity.
The \(F\)-columns then leave the determinant of multiplication by \(G\) modulo \(F\), whose eigenvalues are \(G(x_i)\).
Both moduli are therefore \(|c|^n\prod_i|G(x_i)|\), including a zero value.
Density in the first coefficient vector with \(G\) fixed proves the equality everywhere.
At fixed degree \(n\) the root product also persists with roots counted with multiplicity, by perturbing the roots in the factorization of \(F\).

This checks the use of C147 v96 beyond its coprime setting and of the quotient calculation in C917 v79 beyond its particular numerator.
C917 v77 takes the actual maximum degree of two nonzero polynomials.
Here the prescribed bound stays fixed.
For \(0\le\deg G=b<n=\deg F\) the factor relative to the ordinary absolute resultant is \(|c|^{n-b}\).
If both degrees are smaller, the last Sylvester row is zero and \(B\) has zero last row and column.
A zero polynomial gives zero directly since \(n>0\).
Consequently (1) holds for every pair, with the stated simultaneous nonvanishing implication.
The lower-degree singularity concerns **both** degrees below \(n\).
One shorter entry is allowed even in the reversal test.
A displacement of rank strictly less than \(r\) makes the outer blocks singular by padding.
No invertibility, diagonalizability or normality is used here.

### Two blocks at \(d=2m\)

On powers in increasing order \(A_h z^j=\sum_{i=0}^j h_i z^{j-i}\), so the map is unit triangular.
Monic division for \(1\le l\le d\) gives a quotient of degree less than \(l\).
On subtracting \(A_hp_0\) from \(z^l A_hp\) modulo \(R\), the nonnegative part of \(z^lh(1/z)p\) cancels.
The tail contributes \(-[z^lv]_+\) of degree less than \(l\), and the quotient contributes \(+[Qh(1/z)b]_+\).
The common degree gives \(Qh(1/z)=R\widetilde h(1/z)\).
This proves (4) and the rank bound \(2l\) by adding the two image bounds, without requiring disjoint images.

At \(l=m\) a column \(z^j\) with \(j<m\) has quotient zero.
In the low rows of decreasing degree its entry at row \(i\) is \(-h_{i+j+1}\) and all high entries vanish.
For \(z^{m+j}\) the quotient is \(z^j\) plus lower powers, so using the quotient as high input coordinates has determinant one.
Writing \(1/R(z)=z^{-2m}(1+O(z^{-1}))\) formally shows that the \(i\)-th high functional has leading coordinate \(w_{2m-1-i}\) plus earlier reversed high coordinates.
It ignores every low polynomial and every multiple of \(R\).
The discarded negative tail divided by \(R\) has no power above \(z^{-2m-1}\).
Hence in quotient coordinates the high block has entries \(\widetilde h_{i+j+1}\).
The two row reversals have cancelling signs, leaving determinant \((-1)^m\Delta_m(h)\Delta_m(\widetilde h)\) in increasing power bases.
This verifies (5) for arbitrary monic \(Q,R\), including coincident polynomials, singular blocks and \(m=1\).

In the multiplication matrix modulo \(t^{2m}\) the lower left block has entries \(h_{m+i-j}\).
The same column reversal on it and on the corresponding inverse block gives \(\Delta_m(1/h)=(-1)^m\Delta_m(h)\) since \(\det T=1\).
Reversing the length-\(d\) coefficients in v10 (1) gives precisely \(A_h=C\) with \(h=1/f\), hence \(\widetilde h=f\).
In particular \(\det D_{C,m}=\Delta_m(f)^2\) in the two power bases.
Equation (4) at \(l=1\) supplies rank at most two, and (1) with \(r=2,\ n=m\) proves (2).

### Integral seed, theta membership and all lifting depths

Full degree makes each powered conjugate list a complete simple orbit.
If all original conjugates had modulus at most one, the full monic integral power polynomials would have bounded coefficients, forcing the powers into a finite set.
Thus \(\mu=m(\alpha)>0\).
Inversion pairs the conjugates with no fixed point, also at each power, giving even degree and constant term one.
The measures \(a\mu\) and \(2a\mu\) distinguish the irreducibles \(Q,R\), so their roots are disjoint.
For the seed \(\alpha^{a/2}\) all powers still have degree \(d\), its measure is \(a\mu/2\), and the two products \(A,B\) of C858 v8 are exactly \(Q^\star,R^\star\).
They equal \(Q,R\) as polynomials by reciprocity.
The germ, coefficient shift, discriminant and good-prime convention therefore agree.

For \(a=2^j\) the coefficient operation for squaring the roots is coordinatewise squaring plus twice an integral polynomial vector, by symmetric functions modulo two.
It fixes integral inputs modulo two and gains a digit on congruent inputs modulo \(2^s\) for \(s\ge1\).
Iterating gives \(R^\star-Q^\star=2aD\) with \(D\in t\mathbb Z[t]\), as in C911 v1 (3).
Substitution of \(h=1+av\) gives \(v+(a/2)v^2=D/Q^\star\).
Since \(v(0)=0\), the recursion gives integral coefficients at every positive order, including when \(a=2\).
Inversion preserves \(1+at\mathbb Z[[t]]\).
Every row in \(\Delta_m(f)\) thus contributes a factor \(a\).
The same triangular calculation gives an integral isomorphism on the entire order.
The coefficient pairing in v10 (6) extracts degree \(d-1\) of the product of the two reversed arguments divided by \(P^\star\), by interpolation or the coefficient of \(z^{-1}\) at infinity.
Truncation preserves this coefficient and \(h^2/R^\star=1/Q^\star\) gives the trace isometry.

On the model \(y^2=AB\) of C858 v8 the two base coordinates \(1,e\) satisfy \(y\cdot1=Be,\ y\cdot e=A\).
After twisting, the sections are \(U+Ve\) with both degrees below \(m\).
The truncated map \(e\mapsto f,\ y\mapsto Bf\) respects these equations and its target is free on the first \(2m\) powers of the base coordinate.
The kernel sheaf therefore reduces compatibly at all depths.
On the smooth bases \(e=y/B\) describes \(\mathcal O(D_B)\), using \(A/y\) near \(B=0\).
There \(A\) is a unit and \(y\) is a nonzerodivisor since its square is monic in the base variable and the chart is free over the base polynomial ring.
At zero \(2Bf\) is a unit on the good bases and the chosen factor selects \(2mQ_+\).
The kernel is then \(\mathcal L_m=\mathcal O((m-1)H+D_B-2mQ_+)\) of degree \(d-2=g-1\).
Since \(H\sim Q_++Q_-\) and \(2D_B\sim dH\) by the divisors of the base coordinate and of \(B\), its class is
\[
 [D_B-(d/2)H]+[(d/2-1)H]+m[Q_--Q_+] .
\]
The section map \(J_m\) sends \((U,V)\) to \(U+fV\) modulo \(t^{2m}\) in the local base variable \(t\).
Its identity columns leave \(f_{m+i-j}\), giving \(\det J_m=(-1)^{m(m-1)/2}\Delta_m(f)\).
Left exactness identifies the section kernel, and matrix rank is unchanged on extending the field.
This is exactly theta membership over characteristic zero and on good residue fields, with no assertion of theta multiplicity.

For every prime use the image of the depth-\(s\) kernel in the depth-one kernel, with \(\mathcal K_{m,s}\) at bad primes, including two.
Over \(\mathbb Z_p\) the invertible Smith basis changes reduce at every depth.
An exponent \(e_i<s\) forces the corresponding coordinate into \(p^{s-e_i}\) and hence to zero on reduction.
Each \(e_i\ge s\) permits a full residue coordinate.
Thus the image dimension \(b_{p,s}(m)\) counts those exponents with multiplicity and
\[
 v_p(\det D_{C,m})=2v_p(\Delta_m(f))
   =2\sum_i e_i=2\sum_{s\ge1}b_{p,s}(m),\qquad v_p(p)=1 .
\]
A zero Smith entry contributes at every depth.
Neither surjectivity of reduction on kernel sections nor a smooth model at a bad prime is required.
The valuation assertion concerns \(z^m,1\), without imposing arithmetic on the general complex pair.

### Graph volume and the supremum

A common zero annihilates all Sylvester columns under evaluation, so a positive \(R_n\) makes every pointwise maximum positive.
The reversal pair gives \(R_n=1\) and cost \(-nM_Z\).
For (7) take orthonormal eigenbases and write \(W=\binom{I}{A}\).
If \(F(X)\) is invertible, the Schur complement of \(F(X)\) in the two graph blocks satisfies
\[
 \big(G(Y)A-F(Y)A F(X)^{-1}G(X)\big)F(X)=-D_A(F,G).
\]
Its determinant after this multiplication is the original block determinant.
Replacing \(F\) by \(F+\lambda\) makes the top left block invertible outside a finite set of scalars.
Continuity at \(\lambda=0\) gives the block determinant \((-1)^d\det D_A(F,G)\) also for singular \(F(X)\).

In the expansion by the first \(d\) columns each row contributes one evaluation factor.
After extracting the product of maxima, Cauchy–Schwarz and complementation bound the remaining sum by
\(\sum_{|I|=d}|\det W_{I,:}|^2=\det(W^*W)=e^{2v(A)}\).
Indeed the identity rows reduce each maximal minor up to sign to the minor of \(A\) in the selected lower rows and the omitted upper columns.
Every minor occurs once, including the empty one.
This checks the use of the all-minors formula of v10 without an extra binomial factor.
Divide by the positive product, apply (1) and take the supremum, finite by (9).
This also works for \(\det D_{A,n}=0\) and requires no maximizing pair.

For \(P=Q,R\) the canonical evaluation determinant has squared modulus
\(\prod_{i<j}|\beta_i-\beta_j|^2/\prod_i|P'(\beta_i)|=1\).
Multiplication is diagonal and a weighted conjugate pair has real orthonormal coordinates given by \((1,1)/\sqrt2,(i,-i)/\sqrt2\) in the normalized evaluation plane.
These become a unitary basis on complexification, so the real graph volume is counted once.
The two changes of basis preserve the determinant modulus, and the domain index is one, regardless of intersection with the congruence lattice.
All \(2d\) roots enter \(Z\), including circle and interior roots.
Consequently \(v(C)\) in orthonormal coordinates equals the unnormalized \(\mathcal V_{\rm can}(C)\) and (7) gives (8).

### Partitions, cluster cost and the domain of (10)

Evaluation on each \(Z_j\) multiplies the Sylvester modulus by its nonzero Vandermonde modulus.
Grouping the shifts by polynomial, each term of the expansion has both internal Vandermondes, one for each side of the cut.
After bounding the evaluations and dividing, every crossing distance remains exactly once in the denominator.
There are \(\binom{2n}{n}\) terms, with both orientations allowed.
Summing the \(r\) logarithms counts each node once and the log resultant \(r\) times, proving (9) for every partition and the finiteness in (6).
When \(r=1\) the monic polynomials on opposite sides have resultant modulus equal to the crossing product \(P\) and product of maxima \(P^2\).
They give \(-\log P=H\) on a maximizing cut, and bounding all terms in (9) by \(e^H\) proves the stated upper error.

For integer \(1\le u\le n\), the choice \(L=1\) at \(u=n\) works.
Otherwise choose \(\eta\) opposite to \(x^{n-u}\) in phase when nonzero and arbitrary of modulus one at zero.
Then \(G\) is monic of degree \(n\), and the root product over its \(n\) roots with multiplicity gives
\(R_n(F,G)=|G(x)|^u=\varepsilon^{u^2}|L(x)|^u\ge\varepsilon^{u^2}>0\).
With \(s_y=\max(1,|y|)\) one has \(|L(y)|\le2s_y^{n-u}\).
Both distances to \(x,x+\varepsilon\) are at most \((2+|x|)s_y\) globally and \(2\varepsilon\) on the chosen \(k\) points.
Thus the product of maxima is at most
\[
  2^{2d}(2+|x|)^{2du}e^{nM_Z}\varepsilon^{ku}.
\]
Subtracting its logarithm gives exactly (10), including the factor \(u(k-ru)\) and the endpoint \(\varepsilon=1\).

**The distinction at line 241 is necessary.**
Take \(r=1,\ n=d=2,\ x=0,\ k=3,\ \varepsilon=2^{-80}\) and \(Z=\{-\varepsilon,0,\varepsilon,1\}\).
Here \(M_Z=0\).
Every two-against-two cut has two crossing distances among the first three points of size at least \(\varepsilon\), and two to \(1\) of size at least \(1/2\).
Equation (9) gives
\[
 \mathcal A_{1,2}(Z)\le\log(24/\varepsilon^2)<165\log 2 .
\]
At \(u=3/2\) the right side of (10) would be \((9/4)\log(1/\varepsilon)-10\log 2=170\log 2\).
The integer interpretation inherent in the polynomial construction is the full range supported by this review.

For fixed \(r,n\), a group of \(k>r\) labels converging to \(x\) has a positive enclosing radius tending to zero.
Use (10) with \(u=1\), since the penalty stays bounded.
If every group has size at most \(r\), consecutive cyclic assignment gives \(2n\) labels per set and never repeats a group within a set.
All distances within each set then have a common positive lower bound eventually.
Equation (9) and the monomial lower bound control both signs.
This proves the stated dichotomy, including the rank-two example, without a uniform assertion as the degree grows.

### The consequence of v12

When \(\Delta_m(f)\ne0\), integrality and divisibility give \(\log|\Delta_m(f)|\ge m\log a\).
Taking logs in (8) gives \(2\mathcal V_{\rm can}(C)\ge d\log a+\mathcal A_{2,m}(Z)\).
For v12 (1) the budget is \(M=M_Z=3a\mu\le B\), the exterior set contains just the roots of modulus greater than one, and \(D^+(P)=(d\log d-\log|\operatorname{disc}P|)_+\) uses the polynomial discriminant.
The upper side of that estimate, doubled, yields precisely \(d(d-1)L(F_{\rm ext})/2\), the coefficient \(1/2\) on the sum of the two positive parts and an \(O_B(d)\) error.

I checked the uniformity of this substitution in v12.
In its row bound (11) at \(s=1/(2d)\), the two energy terms cost at most \((\mathcal E+\mathcal G)/4\) by nonnegativity and \(2\mathcal G_I\le\mathcal G\).
Equation (9) of v12 bounds this by \((D(P)+d(\log 2+2B+1/2))/4\).
The remaining terms cost at most \(d/16+dB/2\) and the row count adds at most \(d(\log2)/2\).
Thus the expansion of each \(W_P\) or its inverse costs at most \(D^+(P)/4+dC_B\), with \(C_B=B+3(\log 2)/4+3/16\).
In v12 (12) the symbols multiply to \(1/f\), since \(w^2=e^{-M}Q^\star R^\star/(Q^\flat R^\flat)\) and the constants fix the sign.
The determinant-one quotient factor costs at most \(d\,m(Q)\) by the norm of its inverse, and the scalar costs \(dM/2\).
The full row estimate of C858 v21 (2) at \(N=d\) bounds the middle expansion by \(\log J_d(w)\le d(d-1)L(F_{\rm ext})/4+d(\log 2)/2\).
Passing from the expansion of the canonical matrix of \(C\) to graph volume adds at most \(d(\log2)/2\).
Thus even \(2d(2C_B+5B/6+\log 2)\) suffices for the one-sided error after doubling.

The full row estimate controls a Gram determinant for the normalized exterior germ.
It supplies no comparable lower bound for the selected square minor.
The simple zeros of \(Q^\star\) preclude rationality of \(f\), and the shifted field criterion applied to \((f-1)/t\) gives arbitrarily large nonzero sizes for fixed input.
It does not prescribe \(m=d/2\).
When that determinant vanishes, (8) gives no logarithmic lower bound.
The growing-degree cost in (10) also remains.
Neither conclusion of the unrestricted Lehmer contract follows from these estimates alone.

### Source completeness and prior evidence

I checked [Beckermann and Townsend, BT17, arXiv:1609.09494v1, pp. 4–5, proof of Theorem 2.1, (2.1)](https://arxiv.org/pdf/1609.09494#page=4).
Their \(A,B,X,M,N^*\) correspond to \(Y,X,A,U,V\) here.
For monomials of degrees \(s\ge t\) their sum uses left and right exponents \(t+j,s-1-j\) for \(0\le j<s-t\).
These are the divided-difference coefficients in (3).
The rank argument is algebraic.
Their singular-value conclusion has extra hypotheses and is unused.
The determinant comparison in v13 follows from the square factors and the Bezout determinant.

The candidate cites local calculations for the resultant.
For explicit classical attribution I checked the [Heinig–Rost preprint HR08, pp. 11–12, (2.2)–(2.4)](https://www.tu-chemnitz.de/mathematik/preprint/2008/PREPRINT_09.pdf#page=11) and [pp. 23–24, Proposition 3.3](https://www.tu-chemnitz.de/mathematik/preprint/2008/PREPRINT_09.pdf#page=23).
Their Hankel Bezoutian has the same numerator and denominator, and their resultant matrix is the transpose of the grouped coefficient matrix.
With the first polynomial of degree \(n\) and the other of degree at most \(n\), the two outer determinants in the proposition have modulus one by cancellation of the triangular determinant with its inverse and by block permutation.
Also [HR08, pp. 37–38, Theorem 6.2, (6.3)](https://www.tu-chemnitz.de/mathematik/preprint/2008/PREPRINT_09.pdf#page=37) uses the monic companion.
Normalize \(F\) by \(c\) there, use the unit anti-diagonal in (2.2), and restore \(c^n\) in the determinant.
This recovers the root product even with multiplicities.
Degree loss in both inputs is settled directly above.
These passages supply attribution for an identity proved locally.

As a sign check, [Syn26, the Sylvester columns](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix) for \(z,z+1\) give determinant \(-1\), whereas its divided difference is \(1\).
Thus the [display at UResultantre](../../literature/pdf/Syn26/bezout-20261010.html#UResultantre) cannot be used with its printed sign for these conventions.
This separate comparison affects no modulus in v13 and supplies no premise.
For the Gram calculation I checked [Knill, Kni14, arXiv:1306.0062v3, Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16) with \(\bar A,A\) since the source uses transpose.

After the direct checks I compared the scoped findings and bindings in [R1349](Yin_R_G1349_v1.md#finding), [R1607](Yin_R_G1607_v1.md#finding) and [R1609](Yin_R_G1609_v1.md#finding) for the determinant conventions, [R1126](Yin_R_G1126_v1.md#finding) for powering, [R1497](Yin_R_G1497_v1.md#finding) and [R1521](Yin_R_G1521_v1.md#finding) for the integral series, shifted index and section lifts.
The rank-one identity at exponent \(d\) in [C926 v1](../../claims/Yin_C_G0926_v1.md#transverse) and [R1491](Yin_R_G1491_v1.md#finding) is a comparison only.
I compared my checks of the present v10 interfaces with [R1620](Yin_R_G1620_v1.md#finding) and the applicable v10 checks in [R1625](Yin_R_G1625_v1.md#finding), without assuming byte identity with the earlier v10 draft.
The first 17,294 bytes of C858 v8, 26,744 bytes of C858 v21 and 19,879 bytes of C926 v12 respectively match the candidate hashes in R1521, [R1619](Yin_R_G1619_v1.md#finding) and R1625.
I rely on the reviewed finite capacity and evaluation estimates within those scopes, without a new full audit of the Green function construction, the strong Szegő theorem or unrelated results in those versions.
No step needs v13 as an earlier premise.
The HR08 locators above supplement the candidate's local references at lines 91–94 for attribution.
I found no missing source input at the scope used.
This is a mathematical review of the fixed text, without proof-assistant verification, external priority claims or a completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v13 statement](../../claims/Yin_C_G0926_v13.md#statement) | Entire fixed input through line 283, (1)–(10), all additional conclusions, integer range in (10), counterexample to its real extension and exact nonvanishing hypothesis. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0926_v13.md#comparison) | Two spaces, degree bound, rank allowance, polynomial and monomial maps, padded absolute determinant and degenerate cases. |
| [Finding](#finding) | [Bezout calculation](../../claims/Yin_C_G0926_v13.md#bezout) | (3), displacement source, reversal, both resultant calculations, continuity, singular factors and (1). |
| [Finding](#finding) | [Two blocks](../../claims/Yin_C_G0926_v13.md#triangular) | All monic pairs and unit-constant germs, (4) for all indicated powers, both coordinate changes, rank and (5). |
| [Finding](#finding) | [Trace application](../../claims/Yin_C_G0926_v13.md#square) | Inverse block, (2), integral divisibility, full powers of the seed, membership and every valuation including infinity. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0926_v13.md#optimization) | (6)–(8), Schur complement, singular case, complementary expansion, Hermitian metrics, real covolume and graph domain. |
| [Finding](#finding) | [Gain](../../claims/Yin_C_G0926_v13.md#gain) | Positive resultant, complex coefficients, all distinct nodes, finite supremum and monomial test. |
| [Finding](#finding) | [Partitions and clusters](../../claims/Yin_C_G0926_v13.md#partition) | (9) for every partition, rank-one bounds, (10) for integers only, rejection for real parameters and fixed-size asymptotics. |
| [Finding](#finding) | [Consequence](../../claims/Yin_C_G0926_v13.md#limits) | Both coefficients, total measure, uniform error, nonzero half-degree index and limits for growing degrees. |
| [Finding](#finding) | [C917 v77](../../claims/Yin_C_G0917_v77.md#statement) | Column order and actual maximum degree convention, extended locally to a prescribed bound. |
| [Finding](#finding) | [C147 v96](../../claims/Yin_C_G0147_v96.md#projection) | Double evaluation and leading coefficient for the unweighted determinant only. |
| [Finding](#finding) | [C917 v79](../../claims/Yin_C_G0917_v79.md#resultant) | Quotient basis for the equal-degree Sylvester matrix with shorter multiplier allowed. |
| [Finding](#finding) | [C926 v10 data](../../claims/Yin_C_G0926_v10.md#statement) | Full-degree reciprocal unit, dyadic pair, distinct orbits, measures and exterior set. |
| [Finding](#finding) | [C926 v10 metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Canonical weights and real conjugation convention. |
| [Finding](#finding) | [C926 v10 lift](../../claims/Yin_C_G0926_v10.md#lift) | (1), reversal and inverse germ. |
| [Finding](#finding) | [C926 v10 graph](../../claims/Yin_C_G0926_v10.md#volumes) | Full integral domain and log volume without division by degree. |
| [Finding](#finding) | [C926 v10 bounds](../../claims/Yin_C_G0926_v10.md#bounds) | Integral trace isometry and congruence modulo \(a\) only. |
| [Finding](#finding) | [C926 v10 trace](../../claims/Yin_C_G0926_v10.md#trace) | (6)–(7), coefficient pairing, diagonalization and unit covolume. |
| [Finding](#finding) | [C926 v10 integrality](../../claims/Yin_C_G0926_v10.md#congruence) | (8), recursion at all orders including \(a=2\), unimodularity. |
| [Finding](#finding) | [C926 v10 minors](../../claims/Yin_C_G0926_v10.md#minimization) | Sum of all squared minors and graph Gram determinant. |
| [Finding](#finding) | [C926 v10 expansion](../../claims/Yin_C_G0926_v10.md#evaluation) | Expansion, inversion and Gram bounds in (12) used via v12. |
| [Finding](#finding) | [C926 v10 germ](../../claims/Yin_C_G0926_v10.md#capacity) | Exterior normalization (14), coefficient compression and the two reversals in (15). |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) at two for full dyadic lists. |
| [Finding](#finding) | [C858 v8 window](../../claims/Yin_C_G0858_v8.md#statement) | Substitution of the half power, \(P_2,P_4\), shifted square index, (1) and (2) with field and prime qualifications. |
| [Finding](#finding) | [C858 v8 model](../../claims/Yin_C_G0858_v8.md#model) | Integral base frame, good-fibre divisor and degree. |
| [Finding](#finding) | [C858 v8 jets](../../claims/Yin_C_G0858_v8.md#jets) | Truncation, flat target, reduction and good versus bad kernel sheaf. |
| [Finding](#finding) | [C858 v8 lifts](../../claims/Yin_C_G0858_v8.md#lifting) | Sign of (3), geometric membership, Smith coordinates and dimensions of images at every depth. |
| [Finding](#finding) | [C858 v4 construction](../../claims/Yin_C_G0858_v4.md#construction) | First two nontrivial dyadic levels for the new seed and integral inverse. |
| [Finding](#finding) | [C858 v4 rank criterion](../../claims/Yin_C_G0858_v4.md#rank-proof) | Leading blocks of the shifted series at unbounded sizes only. |
| [Finding](#finding) | [C926 v12 estimate](../../claims/Yin_C_G0926_v12.md#statement) | Upper direction of (1) for the identical graph and total budget \(M\le B\). |
| [Finding](#finding) | [C926 v12 error](../../claims/Yin_C_G0926_v12.md#discriminant-error) | Total discriminant difference, positive part and ordered-pair normalization. |
| [Finding](#finding) | [C926 v12 evaluation](../../claims/Yin_C_G0926_v12.md#evaluation) | Expansion upper estimate in (4) and inverse at unit determinant modulus. |
| [Finding](#finding) | [C926 v12 energy](../../claims/Yin_C_G0926_v12.md#kernel) | Uniform constants from (9)–(11) for the required upper bound. |
| [Finding](#finding) | [C926 v12 graph](../../claims/Yin_C_G0926_v12.md#graph) | Germ factors (12), (13), Gram conversion and upper error in (1). |
| [Finding](#finding) | [C858 v21 germ](../../claims/Yin_C_G0858_v21.md#exterior-germ) | Branch set, normalization and sign. |
| [Finding](#finding) | [C858 v21 volume](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Square root of the full row Gram determinant and its singular values. |
| [Finding](#finding) | [C858 v21 determinant](../../claims/Yin_C_G0858_v21.md#determinant) | Full row volume at \(N=d\), upper error in (2) via v12 and distinction from the selected minor. |
| [Finding](#finding) | [C926 v1 comparison](../../claims/Yin_C_G0926_v1.md#transverse) | Rank one at exponent \(d\) as context only. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison to the original question only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total measure and limits of the implication only. |
