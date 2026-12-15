---
author: Yin
---

# Integral plane rotations of a diagonal matrix with small Mahler measure

A real rotation on a two-dimensional subspace keeps all singular values of a diagonal matrix unchanged under right multiplication.
Its characteristic polynomial therefore has logarithmic Mahler measure bounded by the original sum of positive logarithms, even after integration in the rotation angle.
We determine exactly which nonconstant dependences on that angle can have integer coefficients below an absolute threshold.
They come from two copies of a complete set of roots of \(t^k=1\) or \(t^k=-1\).

A comparison of two lists of real traces gives an inverse construction of such a rotation.
It applies to consecutive powers with a congruence modulo four, including the case of different cyclotomic factors on the two lists.

<a id="statement"></a>
## The dependence on the angle

Let \(D=\operatorname{diag}(\alpha_1,\ldots,\alpha_N)\) with \(\alpha_j\in\mathbb C^\times\), \(N\ge2\), and assume
\[
    B(X)=\det(I-XD)=\prod_{j=1}^N(1-\alpha_j X)\in\mathbb Z[X].
\]
Write \(m\) for the integral of the natural log modulus over the unit torus of **all** the independent variables, with Haar probability.
Thus \(m(B)=\sum_j\log^+|\alpha_j|\) by the [one-variable formula of Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Set \(\gamma=\log(11/4)/12\).

**Definition.**
For real orthonormal columns \(u,v\in\mathbb R^N\) let \(R(z)\) act on this ordered plane as
\[
    O(z)=\begin{pmatrix}c&-s\\s&c\end{pmatrix},\qquad
       c=(z+z^{-1})/2,\quad s=(z-z^{-1})/(2\mathrm i),
\]
and on the orthogonal complement as the identity, extending complex linearly.
Define
\[
 F(X,z)=\det(I-XDR(z)),\qquad
 H(X)=\frac X2\sum_{i<j}(u_iv_j-u_jv_i)^2(\alpha_i+\alpha_j)
                          \prod_{\ell\ne i,j}(1-\alpha_\ell X).
\]
Call the rotation integral here when \(F\) has integer Laurent coefficients.
No integrality of a matrix entry or of a plane coordinate is required.

**Theorem.**
For all these planes
\[
 F(X,z)=B(X)+(2-z-z^{-1})H(X),\qquad m(F)\le m(B).                     \tag{1}
\]
If \(m(B)<\gamma\), the nonzero \(H\) arising from integral rotations are exactly
\[
          \boxed{H(X)=\frac{\epsilon X^k B(X)}{(1-\epsilon X^k)^2},
                \qquad
             k\ge1,\quad\epsilon\in\{1,-1\},\quad
                    (1-\epsilon X^k)^2\mid B(X)\ \text{in }\mathbb Z[X].}       \tag{2}
\]
For each such choice
\[
           F(X,z)=\frac{B(X)}{(1-\epsilon X^k)^2}
                    (1-\epsilon zX^k)(1-\epsilon z^{-1}X^k).         \tag{3}
\]
In particular every nontorsion factor of \(B\) retains its full multiplicity in the part independent of \(z\).
No assertion of existence of a plane with \(H=0\) is needed.

<a id="trace"></a>
### Trace lists with two added endpoints

For a monic polynomial \(S\) of degree \(n\), write
\[
                     B_S(X)=X^n S(X+X^{-1}).
\]
Take monic real-rooted \(S,T\in\mathbb Z[y]\) of the same degree \(n\ge1\).
Let \(N_S(y)\) and \(N_T(y)\) count roots at most \(y\) with multiplicity.
Assume
\[
  0\le N_S(y)+{\bf1}_{y\ge-2}+{\bf1}_{y\ge2}-N_T(y)\le2
                      \qquad(y\in\mathbb R).                         \tag{4}
\]
Use the roots of \(S^+=(y^2-4)S\), each lifted to the two inverse roots of the corresponding quadratic, as the list for \(D\).
In particular each endpoint added contributes two equal entries.
There is a real plane giving
\[
 \boxed{
 F(X,z)=(1-X^2)^2\left(B_S(X)+\frac{2-z-z^{-1}}4
                                  (B_T(X)-B_S(X))\right).}           \tag{5}
\]
It is integral precisely when \(S\equiv T\bmod4\).
In this case, if \(B_S,B_T\) have different nontorsion parts, including multiplicities, then \(m(B_S)\ge\gamma\).
In particular, when \(S,T\) each have one root greater than two and the others in \([-2,2]\), with the larger exterior root belonging to \(S\), condition (4) reduces to
\[
                    |N_S(y)-N_T(y)|\le1\qquad(-2\le y<2).            \tag{6}
\]

<a id="plane"></a>
## Compressing a diagonal rational matrix to the plane

Put \(E=(u,v)\) and \(K=E^{\mathsf T}\operatorname{diag}(k_j)E\), where
\(k_j=(1+\alpha_j X)/(1-\alpha_j X)\).
Since \(R=I+E(O-I)E^{\mathsf T}\),
\[
 \frac F B=\det\left(I_2+\frac{K-I_2}{2}(I_2-O)\right)
           =1+\frac{1-c}{2}(\det K-1).                              \tag{7}
\]
For the first equality factor out \(I-XD\) and use \(\det(I+LM)=\det(I+ML)\), obtained by eliminating either identity block in the block matrix with off-diagonal entries \(L,-M\).
For the second, the trace of the product of a symmetric and a skew-symmetric matrix vanishes.
Thus for \(G=(K-I_2)/2\) the determinant expands as \(1+(1-c)\operatorname{tr}G+2(1-c)\det G\), giving (7).

Direct expansion gives
\[
              \det K=\sum_{i<j}(u_iv_j-u_jv_i)^2 k_i k_j.
\]
At \(X=0\) this gives one.
Use \(k_i k_j-1=2X(\alpha_i+\alpha_j)/((1-\alpha_iX)(1-\alpha_jX))\) to obtain the identity in (1), so integrality is equivalent to \(H\in\mathbb Z[X]\).
On \(|z|=1\), \(R(z)\) is unitary.
The product of the moduli of the expanding eigenvalues of \(DR(z)\), counting multiplicity, is bounded by the product of the singular values of \(D\) greater than one.
Indeed if there are \(h\) expanding eigenvalues their product occurs on the diagonal of the \(h\)-th exterior power in a triangularizing basis.
Triangularization follows inductively by using an eigenvector and passing to the quotient.
The operator norm of that power of \(DR\) is the largest product of \(h\) singular values of \(D\), by orthonormal exterior bases as in [C926 v1](Yin_C_G0926_v1.md#statement), equally over the complex numbers.
Use the empty product for \(h=0\).
The root formula in \(X\) now gives the bound for every such \(z\), and integration gives (1).
The integrals are legitimate by [logarithmic integrability in v1](Yin_C_G0934_v1.md#scalar).

<a id="classification"></a>
## Integer coefficients below the scalar threshold

Suppose \(H\ne0\) and \(F\) is integral with \(m(B)<\gamma\).
By (1), \(m(F)<\gamma<\log\theta_0\) where \(\theta_0\) is the real root of \(Y^3-Y-1\).
For instance \(\theta_0>6/5\) and \((6/5)^{12}>11/4\).
The [reciprocity argument of v1](Yin_C_G0934_v1.md#reciprocity) shows that inverting both variables preserves \(F\) up to a signed monomial.
Since the extreme \(z\) exponents are \(-1,1\), this monomial is independent of \(z\).
Comparison of the coefficients at \(z\) and at \(z^0\) in (1) shows that \(H(X^{-1})\) and \(B(X^{-1})\) are the same signed monomial times \(H(X)\) and \(B(X)\), respectively.
In particular \(f=2+B/H\) is invariant under inversion.

Now \(zF=-H(1+z^2-zf)\).
The quadratic calculation and the [scalar lemma of v1, (5)](Yin_C_G0934_v1.md#scalar), including [the rational identity case](Yin_C_G0934_v1.md#identity), apply with \(p=11\) and \(V=H\).
In fact \(m(H)+\int a(f)=m(F)<\gamma\), where \(a(y)=0\) for real \(|y|\le2\) and \(a(y)=\operatorname{arcosh}(|y|/2)\) otherwise.
Consequently \(f\) is an integral Laurent polynomial bounded in modulus by two on the circle.
It is nonconstant because \(H(0)=0\), \(B(0)=1\).

Write \(k>0\) for its highest exponent and \(b\in\mathbb Z\setminus\{0\}\) for the corresponding coefficient.
At the \(2k\) points \(x_j=e^{\pi\mathrm i j/k}\), the mean of \((-1)^j f(x_j)\) equals \(2b\), since the only contributing powers are \(k,-k\) and their coefficients coincide.
Each summand is real in \([-2,2]\).
Thus \(b=\epsilon\in\{1,-1\}\) and all those summands equal \(2\epsilon\).
The difference \(f-\epsilon(X^k+X^{-k})\) vanishes at all \(2k\) points and has exponents strictly between \(-k\) and \(k\), hence is zero by the polynomial degree bound.
Solving for \(H\) gives (2), including divisibility since \(X^k\) is coprime to \(1-\epsilon X^k\) and the divisor is monic after squaring.
Substitution gives (3).

Conversely, if the indicated square divides \(B\), allocate disjoint copies of the full list of roots of \(\alpha^k=\epsilon\) to two sets of coordinates of \(D\).
On one set let \(u\) have all entries \(1/\sqrt k\) and vanish elsewhere, and likewise define \(v\) on the other set.
Then \(K\) in (7) is diagonal and both diagonal entries equal
\((1+\epsilon X^k)/(1-\epsilon X^k)\) by summing the geometric series and using root-of-unity orthogonality.
Equation (7) gives the desired \(H\), proving attainability.

<a id="inverse"></a>
## Constructing the plane from the trace lists

Regard the roots of \(S^+\) as arrivals and those of \(T\) as departures.
The net count in (4) starts at zero and ends at two.
Even at ties we can order the simultaneous individual changes to keep every intermediate count between zero and two.
If both signs remain, use a positive change at zero, a negative one at two and either at one.
If only one sign remains, the final count at that point guarantees feasibility.

Use two colors, both initially free.
At each arrival occupy any free color, and at each departure release an occupied one.
There is always a permitted choice by the count bounds.
Both colors finish occupied.
Thus for each color its arrival list \(a_1\le\cdots\le a_l\) and departure list \(b_1\le\cdots\le b_{l-1}\) obey \(a_i\le b_i\le a_{i+1}\) and \(l\ge1\).
The consequent identity
\[
      \frac{\prod_{i=1}^{l-1}(y-b_i)}{\prod_{i=1}^{l}(y-a_i)}
                      =\sum_{i=1}^l\frac{w_i}{y-a_i},\qquad
              w_i\ge0,\quad\sum_i w_i=1                              \tag{8}
\]
holds even with ties.
In the strictly increasing merged list it follows by taking residues, positive since there are equally many negative factors in the numerator and in the derivative of the denominator at each \(a_i\).
The sum follows at infinity.
For a weak ordering, add increasing positive multiples of a parameter to the successive members of the merged list, then send the parameter to zero and take a convergent subsequence of weight vectors in the closed simplex.
Clearing denominators gives (8) in the limit.

Assign each arrival its own inverse pair of coordinates, even at repeated traces.
Use the first color for \(u\) and the other for \(v\), with entries \(\sqrt{w_i/2}\) on both coordinates for that arrival, zero on the opposite color.
These columns are real orthonormal, and \(K\) in (7) is diagonal.
For \(y=X+X^{-1}\) we have
\[
 \frac12\left(\frac{1+\alpha X}{1-\alpha X}
      +\frac{1+\alpha^{-1}X}{1-\alpha^{-1}X}\right)
                 =\frac{X^{-1}-X}{y-(\alpha+\alpha^{-1})}.
\]
Each diagonal entry of \(K\) is therefore \(X^{-1}-X\) times the left side in (8) for its color.
Multiplying gives
\[
                 \det K=(y^2-4)\frac{T(y)}{S^+(y)}=\frac{T(y)}{S(y)}.
\]
Using \(B_{S^+}=(1-X^2)^2B_S\) in (7) proves (5).

The coefficient of \(z\) in (5) is integral precisely when \((1-X^2)^2(B_T-B_S)\) has coefficients divisible by four.
Cancel the monic factor modulo four by its leading coefficient.
The map \(U(y)\mapsto X^n U(X+X^{-1})\) on degree at most \(n\) polynomials is injective modulo four, by the distinct highest exponents \(n+j\) on the basis \(y^j\).
Thus the condition is precisely \(S\equiv T\bmod4\), which also suffices for integrality of all the coefficients.
Under \(m(B_S)<\gamma\), (2)–(3) or \(H=0\) then imply that \(F(X,1)\) and \(F(X,-1)\) have identical nontorsion parts.
The evaluations are \((1-X^2)^2B_S\) and \((1-X^2)^2B_T\), respectively.
This proves the claimed lower bound.
In the case with one exterior root on each list, the count in (4) vanishes below \(-2\) and the expression between the inequalities equals \(1+N_S-N_T\) on \([-2,2)\).
From \(2\) onwards it equals two until the smaller exterior root, one until the larger and then two.
This verifies the reduction to (6).

<a id="powers"></a>
## Application to two consecutive powers

Let \(P\) be a Salem minimum of degree \(2g\ge4\), with one positive exterior root \(\lambda>1\), its inverse and all other roots on the circle.
For this application assume every positive power of \(\lambda\) retains full degree.
Write
\[
           P_{[4]}=B_{S_4},\qquad P_{[2]}=B_{S_2}
\]
for the full polynomials of fourth and second powers, respectively.
The trace polynomials are monic integral by reciprocity and triangular subtraction of the trace basis.
Their exterior roots are \(\lambda^4+\lambda^{-4}>\lambda^2+\lambda^{-2}>2\) and the other roots are all in \((-2,2)\), since no original root is a root of unity.
They are irreducible since a factorization would lift to one of the powered minima.
They are coprime by the different exterior roots.
By [the power polynomial congruence in C911 v1, (3)](Yin_C_G0911_v1.md#digits) we have \(S_4\equiv S_2\bmod4\).

Take any monic integral \(C,D_0\) of the same degree, with \(B_C,B_{D_0}\) products of cyclotomic polynomials, including the empty product.
If \(C\equiv D_0\bmod4\) and
\[
        |N_{S_4C}(y)-N_{S_2D_0}(y)|\le1\qquad(-2\le y<2),
\]
apply (5)–(6) to \(S=S_4C,\ T=S_2D_0\).
The nontorsion parts differ, and \(m(B_S)=4\log\lambda\).
We obtain
\[
                         \log\lambda\ \ge\ \frac{\log(11/4)}{48}.       \tag{9}
\]
Without any correction the root count condition says precisely that every successive disjoint pair in the increasing merged list of \(S_4,S_2\) has opposite labels.
Indeed the cumulative difference changes by one in absolute step size and must vanish after each even number of entries.
The case of the two exterior entries is included.
The [earlier ordering defect in C917 v10](Yin_C_G0917_v10.md#ordering) counts failures of this pairing without a correction.

<a id="origin"></a>
## Scope and provenance

This is a deduction by the coordinating researcher for Sheng Yin on 2026-12-15T18:10 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [independent-variable question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The strategy delegate investigating that question proposed the real plane rotation, the squared minors in \(H\), the exterior power estimate and the scalar comparison for a reciprocal \(H\).
Here the reciprocity follows from the small measure and we determine the complete list of nonzero \(H\) and construct the trace comparison planes.

For the weak inequalities between consecutive roots compare Marcus, Spielman and Srivastava, [*Interlacing families II*, p. 332](https://www.cs.yale.edu/homes/spielman/PAPERS/Marcus_Spielman_Srivastava_IFII.pdf#page=6).
Definition 3.1 uses weak inequalities for real-rooted polynomials.
Positive leading coefficients occur explicitly in Lemma 3.2 and Definition 3.3.
All the polynomials in the interlacing construction here are monic.
For the strict residue identity compare [McKee and Smyth, Lemma 4, (1)–(2), p. 3](../literature/pdf/MS05.pdf#page=3).
The two-column minor sum is a case of [Cauchy–Binet as stated by Knill, (1), p. 1](https://arxiv.org/pdf/1306.0062#page=1), and [Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16) gives the determinant identity after exchanging the rectangular factors.
The singular product estimate is the forward Weyl inequality in [Bozkurt, Tam and Yan, Theorem 1.1, p. 94](https://ftp.gwdg.de/pub/misc/EMIS/journals/AFA/AFA-tex_v5_n1_a11.pdf#page=1).
For the extremal property compare the [monic Chebyshev bound of DLMF §18.38(i)](https://dlmf.nist.gov/18.38.i).
These references identify the classical statements in the [source checks of R1943](../audits/reviews/Yin_R_G1943_v1.md#finding).
The calculations above prove the needed cases directly.
The two-color argument and (8) are proved above and do not require a selection theorem.
For comparison the [arcsine pencil in C917 v9](Yin_C_G0917_v9.md#pencil) uses the same range of convex parameters.
Here the integrality of the whole Laurent determinant permits the scalar threshold and exact classification.
The [reciprocity and scalar results of v1](Yin_C_G0934_v1.md#decision-laurent-matrix-gap) are used at their selected scope.

Every input coefficient occurs at \(z=1\).
The classification requires the full integral Laurent coefficients of the output, in keeping with the [rank restriction for linear observations in C910 v16](Yin_C_G0910_v16.md#statement).
It supplies no plane changing the nontorsion part below the threshold.
In particular (9) does not give the needed ordering or congruent cyclotomic factors on an arbitrary Salem minimum.
Salem minima are only one class of the unrestricted problem.

## Assessment history

### Decision integral-plane-rotations

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:28 |
| status | proved |
| reason | The scalar threshold forces a signed Laurent trace and the two complete lists that realize the only permitted nonzero variations. The two-color construction produces an actual plane, leaving its ordering test as an additional hypothesis for the Salem bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rotation theorem](#statement) | The full rotation identity and classification of nonzero integral dependence, the [inverse construction for traces](#trace) and [the lower bound for two powers](#powers) with its ordering and congruence hypotheses. |
| argument | [Trace theorem](#trace) | All multiplicities, (4)–(6), exact congruence, different nontorsion parts and exterior ordering. |
| argument | [Plane calculation](#plane) | Both determinant identities, minors, exterior norm, all fibers and integration in (1) and (7). |
| argument | [Classification](#classification) | Signed reversal, rational scalar estimate, equality at the sampling points, divisibility and all realizations. |
| argument | [Inverse construction](#inverse) | Coloring, ties, simplex limit, (8), inverse pairs, cancellation, integrality, evaluations and endpoint counts. |
| argument | [Powers](#powers) | Full hypothesis and proof of (9), dyadic exponent pair, all allowed corrections and the uncorrected equivalence. |
| argument | [Scope](#origin) | Attributions, comparisons, full arithmetic observation and limits of the implication. |
| dependency | [Scalar lemma](Yin_C_G0934_v1.md#scalar) | Logarithmic integrability, real quadratic fibers, (4) and (5) with one variable, prime 11 and denominator \(H\). |
| dependency | [Identity case](Yin_C_G0934_v1.md#identity) | Zero integral, reduced denominator, support and continuity in the rational identity. |
| dependency | [Reciprocity](Yin_C_G0934_v1.md#reciprocity) | Signed reversal of a fixed two-variable polynomial by specialization, including the strict cutoff. |
| dependency | [Scalar selection](Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Exact scalar and reversal arguments and the evidence selected for them. |
| dependency | [Exterior powers](Yin_C_G0926_v1.md#statement) | Singular products in orthonormal exterior bases and degree zero, with the complex case checked here. |
| dependency | [Power congruence](Yin_C_G0911_v1.md#digits) | Equation (3) for the full list at prime two and exponent two, regardless of residue coincidences. |
| dependency | [Coefficient contraction](Yin_C_G0904_v244.md#digits) | Integral symmetric coefficient polynomials, signs, contraction and iteration. |
| dependency | [Haar and Jensen](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, one-variable root product and unit-circle zeros. |
| dependency | [Lawton limit](../audits/literature/Den09/Yin_U002.md#den09-u002) | Theorem 14, fixed Laurent polynomial with zeros allowed and least relation in supremum norm. |
| dependency | [Smyth](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict inequality and the exclusions of zero and one. |
| dependency | [Boundary zeros](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered formula (1.2) with monomials removed. |
| dependency | [Root product](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading scalar, multiplicity and additivity including constants. |
| dependency | [Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative measurable parts on finite product spaces. |
| dependency | [Factorization](../literature/pdf/Hun74.pdf#page=188) | III.6, pp. 162–164, content and primitive irreducibility, Lemmas 6.11–6.13. |
| dependency | [Polynomial domain](../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14, unique factorization before localization. |
| dependency | [Symmetric functions](../literature/pdf/Hun74.pdf#page=280) | V.2, pp. 254–255, Proposition 2.20 and the monic reductions underlying the integral coefficient map. |
| support | [Trace ordering](Yin_C_G0917_v10.md#ordering) | Definition of the defect in the all-real case and the initial pairing convention. |
| support | [Arcsine pencil](Yin_C_G0917_v9.md#pencil) | Full-degree trace convention and parameter range after changing the circle variable by a sign. |
| support | [Rank domain](Yin_C_G0910_v16.md#statement) | Scope for monic reciprocal degree twice the trace degree. |
| support | [Residue precedent](../audits/literature/MS05/Yin_U001.md#ms05-circular-interlacing) | Location of the strict real partial fractions in Lemma 4, separate from circular interlacing. |
| support | [Strict residues](../literature/pdf/MS05.pdf#page=3) | Preprint v2, Lemma 4, (1)–(2) with numerator multiplier one and an upper bound on the last pole, before the local limit to ties. |
| support | [Determinant attribution](#plane) | [Knill v3, (1), p. 1](https://arxiv.org/pdf/1306.0062#page=1) for the two-column minor sum and [Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16) for the equal expansions after exchanging the rectangular factors. |
| support | [Product attribution](#plane) | [Bozkurt, Tam and Yan, p. 94, Theorem 1.1, (1.1)–(1.2)](https://ftp.gwdg.de/pub/misc/EMIS/journals/AFA/AFA-tex_v5_n1_a11.pdf#page=1) for decreasing moduli and singular products at the expanding count, including equality at full size. |
| support | [Extremal comparison](#classification) | [DLMF §18.38(i)](https://dlmf.nist.gov/18.38.i) for the monic minimax property on \([-1,1]\), with equality rigidity checked locally. |
| support | [Interlacing attribution](#origin) | [MSS15b, §3.1, pp. 331–332](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p08-p.pdf#page=6) for Definition 3.1, common interlacing and the scope of the leading sign convention. |
| review | [R1943](../audits/reviews/Yin_R_G1943_v1.md#finding) | Independent whole-proof review including a direct check of the exterior norm and the case of ties. The subsequent attribution notes specify the scope of the leading-sign convention and the other classical statements without changing the proof. |

## Current assessment

[Selected decision](#decision-integral-plane-rotations)
