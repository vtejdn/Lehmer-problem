---
author: Yin
---

# Review of the short character bound for two Laurent equations

## Finding

At 2026-12-28T10:46 UTC I completed an independent review for Sheng Yin of the full statement and proof in Yin_C_G0147_v287, before selection of an assessment.
The SHA-256 of the inspected file was `E1F6160F86EABD35792D62084E4CEEE42E34DB9CBF986E88C7F6B51A0E7971B2`.
I was a separate agent with no role in developing the proof.
I formed and reported my initial findings from the fixed text, including its attribution, and the mathematical inputs before reading the detailed source objections.
I then compared those objections and the cited source passages with the argument.
I saw no prior verdict on this proof or development discussion.

The argument establishes (1) for every \(n\ge2\), nonzero integral \(a\), nonzero algebraic \(\xi\) of infinite order and coprime pair over \(\mathbb Q\) of integral Laurent polynomials with the stated common zero and two nonzero specializations.
The character may depend on the data, with a uniform Euclidean bound in \(n,H,D\).
I found no unresolved mathematical or source dependency for this intermediate result.

### The flag and the common component

A common geometric factor would give a rational divisor by multiplying the distinct normalized conjugates.
Thus every component through \(\alpha\) has codimension two, since two equations impose at most two conditions.
On a torsion coset through \(\alpha\), every defining character takes the value one because \(\xi\) has infinite order.
The coset would contain the whole parametrized curve, contradicting nonzero specialization if the coset lay in \(V\).
This argument also works for imprimitive \(a\), since powering by the coordinate gcd is surjective on the multiplicative group.

Saturation divides the covolume by the finite index and preserves the rational span of each prefix.
The prefix minima dominate the corresponding ambient lattice minima, so the two sides of (2) follow from the minor comparison, Hadamard's inequality and the Euclidean ball form of Minkowski's second theorem.
The last torus meets \(V\) in a nonempty finite set.
At the first level attaining the maximum possible dimension, every component of \(V\cap T_m\) containing the chosen \(Y\) passes through \(\alpha\) and has dimension at most \(\dim Y=t-1\).
It must equal \(Y\).
This proves the component assertion also inside \(W\cap T_m\), and the conjugate orbit gives a component over \(\mathbb Q\) after taking closures.
The same reasoning covers \(m=0\).

### Heights and degrees

The primitive squarefree equation divides the homogenized polynomial over the integers and has the reduced degree.
For a linear factor \(z-u\) the circular logarithmic mean at radius \(r>0\) is \(\log\max(r,|u|)\).
Factoring each one-variable slice gives both the radial monotonicity and the leading coefficient inequality used in the proof.
Iteration bounds the phase mean below by the log modulus of a nonzero leading coefficient plus a sum of multiples of log radii, integrable on the sphere.
At unit radii the integral cofactor therefore has nonnegative mean.
This justifies using the original coefficient norm with the reduced degree even for repeated factors.

The first Bézout estimate sums over pairs of rational components, using additivity and nonnegativity to retain \(W\).
The second applies to \(W,T_m\) over the same field and retains \(Y'\).
Both apply to set-theoretic components even for an improper intersection.
The successive coefficients of \(n^2D^2\), after removing \(D_m\) where present, are \(2+2+3=7\), \(7+4+3=14\) and \(14+4=18\) after the normalized height comparison.
The conjugates have the same essential minimum by Galois invariance.
Thus \(E\nu(Y)\le(2HD+18n^2D^2)D_m\), sufficient for (3).

### Projection and the lower estimate

Primitivity fixes the absolute proportionality factor of the complementary exterior products at one.
The largest minor therefore gives \(D_{m+1}\le 2^n\Delta\), and the signed adjugate has absolute determinant \(\Delta^{t-1}\).
The finite étale pullback is pure of dimension \(t-1\), so each component maps onto \(Y\).
The image of a proper closed subset of \(Z\) has smaller dimension than \(Y\).
Consequently lifting a dense set preserves density here, and projection of the Weil height gives \(\Delta\nu(Z)\le\nu(Y)\).

For \(t\ge2\) the boundary and singular locus of the reduced pullback have images of dimension at most \(t-2\) under the finite projective power map.
A general line misses them and meets the hypersurface images transversely, giving simple intersections because powering is étale on the torus.
The \(t-1\) hyperplane pullbacks each have degree \(\Delta\).
On the other side the coordinate section is finite on the torus, and successive linear sections bound its isolated points by \(E\) even if an extra component lies at infinity.
The two counts cancel exactly the factor \(\Delta^{t-1}\).

The union of the conjugates of \(Z\) is irreducible over \(\mathbb Q\), with essential minimum \(\nu(Z)\) and obstruction index at most \(E\).
Containment in a finite union of proper torsion cosets would put \(Z\) in one of them, hence make it equal to that coset by dimension.
Its image would contradict the exclusion through \(\alpha\).
Corollary 1.5 therefore applies with codimension one and exponent \(2(t+1)\le2n\).
For \(t=1\) the isogeny \(\psi\) is an isomorphism over \(\mathbb Q\), so the nontorsion point has degree \(d\le E\).
For \(d\ge2\), \(\log(3d)\le\log(n^2E)\) makes Voutier's bound sufficient.
For \(d=1\) the height is at least \(\log 2\).
Both cases give (4), including \(n=2\).

### Constants

The cube volume bound and \(\binom ni\le2^n\) give the stated degree ratio, with the empty prefix product equal to one.
Taking \(2n\)-th roots gives the coefficient \(5610=935\cdot2\cdot3\), since \(20n^2\le9^n\) holds at \(n=2\) and persists by induction.
At \(X_0\) the logarithm is at most \((2+2\cdot19)n^2\log B\), using \(D\ge1\) and \(B\ge n+13\).
The ratio of the right side to \(X_0\) is at most \(224400/(4^{17/2}n^{5/4})<1\).
For \(X\ge X_0\) the logarithm exceeds \(2n^2\), so the ratio decreases.
Raising the resulting bound to \(2n\) and using \(\lambda_1\le\lambda_{m+1}\) gives (1), whose right side increases with \(D\).

### Source scope

I checked the cited editions against the source units and the relevant passages in AAS25 v2, pp. 2, 4–9 and 11–18, AV12, pp. 355–361 and 378, and the Vou96 author edition, pp. 1 and 3–4.
AAS25 (1.1) identifies the estimate being derived locally.
The argument avoids the arbitrary support difference, minimum-dimension selection and dimension-one application in the source discussion and consistently estimates \(\nu(Y)\).
In (3.3) the sphere for the homogeneous equation has \(n+1\) complex coordinates, as required by the displayed variables.
AV12 Corollary 2.3 identifies the geometric and rational obstruction indices for the rational union used here.
I accept the cited external degree, height, intersection and lower bounds at statement level.
I did not re-audit their full proofs, certify the general AAS25 theorem or its algorithms, or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v287.md#origin) | Attribution and scope of the local derivation. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v287.md#statement) | All hypotheses, reduced degrees, norm and uniform bound. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_G0147_v287.md#flag) | Geometric factors, torsion exclusion, saturated prefixes and common component. |
| [Finding](#finding) | [Upper bounds](../../claims/Yin_C_G0147_v287.md#upper) | Reduced equation, two applications of arithmetic Bézout and (3). |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0147_v287.md#lower) | Isogenies, density, degree comparison and both dimension cases in (4). |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0147_v287.md#constants) | Degree ratio, logarithmic inequality and recovery of (1). |
| [Finding](#finding) | [AAS25 estimate](../literature/AAS25/Yin_U002.md#bound) | Comparison with Théorème 1.2 for codimension two. |
| [Finding](#finding) | [AAS25 inputs](../literature/AAS25/Yin_U002.md#inputs) | Lemmes 2.2–2.3, height conventions and inequalities, Théorème 4.1. |
| [Finding](#finding) | [AAS25 limitations](../literature/AAS25/Yin_U002.md#limits) | Comparison of the four source issues with the local argument. |
| [Finding](#finding) | [AV12 minimum](../literature/AV12/Yin_U003.md#minimum) | Corollaries 1.5 and 2.3 for a union of conjugate hypersurfaces in ambient dimension at least two. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nontorsion algebraic number of degree at least two. |
