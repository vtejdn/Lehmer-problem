---
author: Yin
---
# Finite interpolation and integral bases of polynomial multiples in C986 v17

<a id="finding"></a>

## Independent review of the basis bound and the generation criterion

On 2026-12-29T19:21 UTC I found the full argument of [C986 v17](../../claims/Yin_C_G0986_v17.md#statement) valid for the stated lengths and polynomial classes.
As a separate agent for Yin I reviewed the working file with SHA-256 B0E27C8441817AEF9C41B8E8F43E052B7E4907AD6EEB8C58443CDC07FEE0DD40.
I took no part in developing the proof and received no development discussion or prior verdict.
I formed and reported my first findings from the fixed text before checking the cited inputs, their assessments and the earlier review of v16.

### Interpolation and quotient volumes

Multiplication by nonzero \(P\) gives a positive definite metric, and the constant polynomial shows that evaluation never vanishes as a functional.
For the evaluation row \(e\) in orthonormal coordinates, \(e^*/\|e\|_2^2\) realizes the minimum \(1/\|e\|_2\) by Cauchy–Schwarz.
Increasing \(r\) enlarges the admissible space and decreases or preserves \(b^{1-r}\).
For (2) a single cofactor \(f\) avoiding \(Q\) is nonzero at every root of \(Q\) by irreducibility.
Multiplying the normalized tests gives
\[
 A_r(Q)^q\le \frac{b^{1-r+\deg f}\|Pf\|_2^q}
                 {|\operatorname{Res}(Q,f)|}\le \|Pf\|_2^q.
\]
This includes constant \(f\), nonmonic \(Q\) and \(Q\mid P\), since the resultant involves only \(Q,f\).

Primitivity identifies the kernel lattice for the rational space of multiples even when \(c>1\).
At distinct roots, \(j\ge r+g-1\ge g\) gives full evaluation rank, and the monomial columns of degrees below \(g\) project to a basis of the orthogonal complement of the kernel.
The determinant of their evaluation is unchanged by projection.
Complexification preserves their real Gram volume, so dividing by the product of the nonzero singular values of \(E_j\) gives the projected volume without a conjugate-pair factor.
The triangular change of columns contributes \(c^{j-g}\) to the full volume, giving its reciprocal in (4), also when \(j=g\).

The sum of shifts has degree at most \(r+g-2\), and Cauchy–Schwarz bounds the operator norm by \(\sqrt g\).
Thus the upper comparison for the Gram determinants costs \(g^{g/2}\) after taking square roots.
Projecting the first tensor coordinate away from the earlier rows of \(D\) kills all earlier rows of \(B\).
The remaining length is the corresponding row distance for \(D\) divided by \(p_r(\beta_i)\), a lower bound for the row distance for \(B\).
Multiplication cancels the entire Vandermonde factor in (4), even if \(E_r\) has fewer columns than rows.
The bound \(c^{-(j-g)}\le c^{1-r}\) uses \(c\ge1\) and \(j-g\ge r-1\).
The determinant calculation and this inequality survive real perturbations at fixed leading coefficient without any integral lattice assertion for the perturbed kernels.
Both original Gram volumes stay positive by injectivity of multiplication, and evaluation norms are continuous.
This proves (3) at repeated roots before factoring the original primitive \(G\), whose leading coefficient and root product both count the full multiplicities.

### Choice of subspace and lifting a basis

Bounded integral exterior vectors give attainment at each rank.
Projection contracts the volume after quotienting by the intersection, and saturation can only decrease the volume of the sum.
Subtracting \((\dim W)\log H\) preserves the resulting inequality since dimensions satisfy equality.
Consequently a minimizer of largest rank contains every minimizer.
Adjoining a lattice vector of length at most \(H\) outside that subspace and saturating would increase the volume by a factor at most \(H\), contradicting maximal rank even at equality.
For each primitive isometric embedding, the intersection with the next largest minimizer has cost at least that of the embedded minimizer within the image.
The sum then has cost at most the global minimum, proving both inclusions in (4a).

For \(j>k\) the \(j-k\) shifts of \(G_0\) are independent and include a polynomial of degree \(j-1\).
Shifting this last polynomial forces dimension growth, so the nonnegative codimension cannot strictly decrease at all \(k+1\) indices from \(r+k\) through \(r+2k\).
At a tie, \(W_j+tW_j\) gains exactly one dimension.
The inverse image of the intersection under multiplication by \(t\) then has dimension \(\dim W_j-1\), and together with its shift it exhausts \(W_j\) whenever this dimension is positive.
Induction from a line gives the asserted consecutive multiples, with primitive generator \(G\) dividing \(G_0\) and degree \(g=c_j\) by the top degree.
For \(g>0\) one has \(g\le k\) and \(j\ge r+k\), so (3) bounds the quotient volume by \(g^{g/2}(H/\sqrt k)^g\le H^g\).
Even equality forces the full space to be a minimizer, contradicting properness.
For \(k=0\) the shifts alone span the rational space, and in all cases (4a) propagates fullness through every required length.

Comparing the full space with a primitive kernel bounds the covolume of its orthogonal quotient by \(H^a\) in rank \(a\).
The mean number of lattice points in translates of the side-\(2H\) cube is at least \(2^a\), so at positive rank a difference gives the claimed \(2\sqrt a\,H\) bound.
A shortest nonzero projected vector is primitive, so its lift preserves primitivity of the enlarged sublattice and the final full-rank lattice has index one.
Reverse reduction changes no later orthogonal coordinate and bounds each earlier coefficient by \(1/2\) in absolute value.
The squared length is at most \(4jH^2(1+(j-1)/4)\le4j^2H^2\), including \(j=1\).

### The finite test

For the monic irreducible reciprocal \(P\) of v1, the coefficient columns of the \(d\) shifts of \(P\) are precisely the recurrence normals at length \(2d\).
Their first \(d\) rows have determinant one since \(P(0)=1\).
The unimodular completion therefore gives the entire perpendicular integer lattice through its last \(d\) dual columns.
The projected last columns of the completion have covolume reciprocal to \(V(P,d)\), so their dual lattice of integral solutions has covolume \(V(P,d)\).
The evaluation estimate in v2 applies since the roots are distinct and the absolute discriminant is at least one.
It gives \(V(P,d)^{1/d}\le\sqrt{2d}\exp((2d-1)\mu/d)\le\sqrt{2d}\,e^2\) for \(0<\mu\le1\).
The cube bound in rank \(d\) proves (5), and dividing by the content preserves the bound.

I checked (6) with all of v7 (2), hence \(d\to\infty\), \(\mu\to0\), \(N/(d\log d)\to\infty\), \(N\le d(\log d)^2\) and \(N\mu/d=o(\log d)\).
For every permitted \(N\le D=d^{O(1)}\) and any choice of \(G_0\) satisfying (5), the constants are uniform along the sequence.
From condition 2 of v16 take \(r=1+\max_f\deg f\) for each polynomial.
The bound on the product degrees gives \(r=O(D)\) and a loss of only \(O(\sqrt D)\) in passing from coefficient height to Euclidean norm.
Equation (2) then works with this same \(r\) for every \(Q\), even without a degree restriction.
Conversely (5) and (6) give polynomial \(H\) even for an empty factor set.
At \(j=r+2k=O(D)\) the products have degree below \(d+j=O(D)\) and polynomial height by (1).
The integral basis spans \(1\) additively, which suffices for condition 3 of v16 without estimating the coefficients expressing \(1\).
Testing all \(Q\) through degree \(d\) also suffices because every irreducible factor of \(G_0\) has degree less than \(d\).
The test on \(G_0\) needs at most \(k<d\) distinct factors, whereas the degree restriction alone allows infinitely many \(Q\).

The accepted equivalence in v16 supplies a common list of bounded size for all solutions in its entry ball of radius \(d^2\), with \(O(D)\) shifts and polynomial integer coefficient bounds.
Its rounding and block argument and its converse via relations and maximal minors use the same eventual hypotheses and do not assume v17.
I relied on the adopted independent coverage of that equivalence without repeating its underlying covering, sampling or sieve proofs.
No assertion that (6) holds on all shrinking records or that a Task is complete follows from this review.

### Source checks

C147 v245 supplies the comparison with degree allowance \(r-1\) and the primitive division argument.
The present metric replaces its coefficient length, and no asymptotic formula from that work is needed.
The JT26 convention agrees with the determinant computation for the integral resultant in C147 v245.
The fundamental cell averaging in C917 v156 works for any full Euclidean lattice by tiling, with the strict volume ratio here sufficient for both applications.
I used the recorded Fuk19 attribution at that scope.
The lower determinant estimate for \(BB^*=(DD^*)\circ(E_rE_r^*)\) is Oppenheim's inequality.
I checked [Akira Yamada, Theorem 1.1(ii), p. 711](https://files.ele-math.com/articles/oam-18-43.pdf#page=1) for the two complex positive semidefinite matrices, including a singular second factor.
This identification supplements the local row argument and adds no premise.
I found no unresolved mathematical or source input in this scope and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Basis and converse](../../claims/Yin_C_G0986_v17.md#statement) | All nonzero integral inputs, norms, monotonicity, every indicated length in (1), and (2) for every normalized irreducible. |
| [Finding](#finding) | [Quotient volume](../../claims/Yin_C_G0986_v17.md#volume) | Equations (3) and (4), leading coefficients, both determinant comparisons, repeated roots and multiplicities. |
| [Finding](#finding) | [Minimizing space](../../claims/Yin_C_G0986_v17.md#cut) | Attainment, maximality, both inclusions in (4a), the entire index interval, consecutive multiples and fullness. |
| [Finding](#finding) | [Integral basis](../../claims/Yin_C_G0986_v17.md#basis) | All primitive quotients, cube, shortest lifts, reverse reduction and the constant in (1). |
| [Finding](#finding) | [Finite criterion](../../claims/Yin_C_G0986_v17.md#finite) | Both lattice volumes, (5), all choices in (6), both directions, common generators, alternative test and row computation. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v245.md#statement) | Comparison only with the degree convention, leading power and complex minimization in (3). |
| [Finding](#finding) | [Polynomial facts](../../claims/Yin_C_G0147_v245.md#proof) | Primitive products, integral division, factorization and resultant integrality including a constant second polynomial. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 root product and leading coefficient of the first polynomial. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Exterior vectors, primitive minima, projection, saturation and the volume inequality (3). |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0917_v156.md#fiber) | Fundamental cell mean and differences of translated lattice points. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Recorded Blichfeldt and Minkowski attribution in §1.3, Theorems 1.3.1–1.3.2. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Polynomial hypotheses, total logarithmic measure, recurrence normals and full solution lattice. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Upper covolume bound in (1) at length twice the degree. |
| [Finding](#finding) | [Evaluation estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with the absolute discriminant and all conjugates for the bound used in v2. |
| [Finding](#finding) | [Sequence](../../claims/Yin_C_G0986_v7.md#setting) | Real and integral solutions, shift, polynomial assumptions and full length regime (2). |
| [Finding](#finding) | [Three conditions](../../claims/Yin_C_G0986_v16.md#statement) | The accepted equivalence for every allowed \(D\), including the common list and the distinction between rational gcd and integral unit ideal. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0986_v16.md#multiples) | Dependence of length and height in (3) on product bounds and the rational gcd. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0986_v16.md#blocks) | Common list and integral generation at block length \(N\). |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0986_v16.md#relations) | Representation of the whole ball and generation of the kernel with bounds (6). |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0986_v16.md#minors) | The ideal equality and the bounded-size case of (8) yielding condition 3. |
| [Finding](#finding) | [Earlier independent review](Yin_R_G2734_v1.md#finding) | Adopted coverage of the three equivalent conditions of v16 and their input limits. |
