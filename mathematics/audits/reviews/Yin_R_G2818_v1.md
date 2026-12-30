---
author: Yin
---

# Independent review of the residue bound for products of substitutions

<a id="finding"></a>
## Discriminants, shared roots and uniformity

At 2026-12-30T02:39 UTC I found the full argument of [C933 v231](../../claims/Yin_C_G0933_v231.md#statement) valid under its stated hypotheses, including the strict record application with a reduced fraction.
I reviewed the text with SHA-256 `DB39BE1C684C202CD4119C84FB0199AE144947281C5BCA4B5B1130070FD515E1` as a separate agent for Yin with no role in its development.
I formed and reported my initial findings from this text before consulting dependency decisions or prior conclusions.
I then checked the mathematical inputs and the retained source evidence below.

**Domain and residues.**
Condition (1) excludes torsion and prevents intersections of distinct substituted factors by comparing the two powers of a putative common root.
The roots are simple units, and each set of \(m\) radicals divides one logarithmic radius by \(m\) and repeats it \(m\) times.
If a base polynomial had zero logarithmic measure, its roots would all have modulus one since their product has modulus one.
The integral polynomials on their powers would then have bounded coefficients and fixed degree, contradicting (1) by finiteness.
This is the unit case of Kronecker's theorem identified below.
The positive and negative logarithms each have total magnitude \(\lambda\), so bounding the sum for each sign separately gives \(r\le1/2\).
For every coprime integral numerator the product of the \(D\) absolute residues is \(\lvert\operatorname{Res}(T,F)\rvert/\Delta(T)>0\).
Taking the arithmetic mean gives the first bound of (2) even for an improper fraction.

For strict records, each base measure is at most \(\lambda\), so the small-measure hypotheses apply simultaneously even for a growing family.
If powering decreased the degree, the norm to the smaller field would have smaller degree and positive measure at most the record measure, since embeddings above one embedding of that field give the same modulus.
Thus equal powers force equal base degrees, hence the same polynomial by the distinct-degree assumption.
The measures of those powers force equal exponents, and full degree then forces equal roots.
For an \(m\)-th radical of relative degree \(e\), its norm to the base field has measure at most \(e/m\) times the base measure and is a nontorsion unit.
Minimality forces \(e=m\), proving irreducibility for every substitution.
Consequently cancellation of the full common divisor leaves integral data with a coprime numerator, and any nonempty remaining product satisfies (1) on its bases with measure at most the original \(\lambda\).
The residue conclusion always requires this coprimality.

**Prime images and intersections.**
Frobenius applied to elementary symmetric functions gives the congruence before each substitution.
The factor \(m^{md}\) in the substituted discriminant follows by the chain rule, since the product of the moduli of all radicals is one.
For distinct factors the map \(x\mapsto x^n\) on the \(m\)-th radicals has fibers of size \(\gcd(m,n)\), giving exactly the mixed product displayed in the claim.
In both the individual and mixed ratios, dividing each difference of powers by the original difference gives an algebraic integer.
Their product is Galois invariant and nonzero by (1) even for distinct substitutions of the same base.
Multiplication with the mixed resultants squared gives (3).
For a shared root, \(pn=qm\) and \(\alpha=\beta\) imply that \(x^{m/p}/\alpha\) has both \(p\)-th and \(q\)-th powers one, including \(q=1\).
For fixed \(\alpha,m\) the resulting equation is independent of \(q\), so the union in (4) costs at most \(m/p\) roots if \(p\mid m\) and none otherwise.

**Weights and radii.**
Subtracting the pointwise minimum leaves disjoint supports, which gives (5) with the factor two for ordered pairs.
Every residual cross term grouped by two distinct Galois orbits is a nonnegative multiple of a log absolute integral resultant.
The first list remains one on \(T\) and positive exactly on the accumulated union.
Thus one may retain \(1-c_p\) on \(T\) and \(c_p\) on the new orbits, where the product of \((T-U_p)/p\) is a nonzero integer.
This proves (6), including the vacuous contribution at \(c_p=1\), while preserving both the total list and the sum of squared weights.

The kernel decomposition in C147 v272 (7) is valid for arbitrary real logarithmic radii and angles.
At depth \(v>0\) each frequency gives a nonnegative form and absolute convergence permits summation.
With \(h=e^{-2v}\) the off-diagonal comparison follows from \(\lvert1-h\xi\rvert^2-h\lvert1-\xi\rvert^2=(1-h)(1-h\lvert\xi\rvert^2)\ge0\).
The diagonal costs at most \(\log(2/v)\) per squared weight for \(v\le1\).
Each orbit consists of conjugate units, so both the linear and squared weight sums against \(s_x\) vanish, including the correction for removing the diagonal.
After (7) all omitted cross terms in the mass and absolute-difference sums are nonnegative.
The combined list has mass \(DC\) and weighted absolute logarithm sum \(2\lambda H\).
Subtracting \(J\) and keeping only the prime pairs gives the saving in (8) by \(J(px,qy)\ge\min(p,q)J(x,y)\), including equal primes.

**Limit and sources.**
Theorem 2 of C147 v277 takes arbitrary real \(\mu\) tending to zero through positive values and allows varying \(r\) on the full closed interval.
The common bound on the rescaled supports, positive lower bound for the optimum and coordinate equation give \(p=O(Z)\) and \(c_p=O(\tau)\) uniformly for positive prime weights.
The interval count gives \(O(\tau^{-2})\) primes there, hence the three claimed sum bounds.
For the limiting profile the endpoint derivatives give the angle \(\arccos(1-2r)\), and the equation at zero gives the stated \(K(r)\), including the linear limit at zero.
The loss on the left of (8) is \(O(L+1/\tau)\) since \(\log p=O(L)\) on the support and \((\log p)/p\) is bounded.
The base contribution is \(2\lambda(C+H-1)=O(L)\), while \(Dv=\lambda/L\) makes the two remaining errors \(O(L)\) together.
Dividing by \(NM\) with \(N\ge1\) leaves a uniform \(o(1)\) independent of all substitution data.

The cited conventions and mathematical comparisons agree with the inspected inputs.
I used the retained source inspections at statement scope, including the prime number theorem at modulus one, without rechecking original source proofs.
I checked the needed parts of earlier claims and the mathematical comparisons in the origin section, excluding development history and unrelated results.
This review establishes no signed cancellation estimate, existence of shrinking families or completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Residue bound](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Residue bound](#finding) | [Origin](../../claims/Yin_C_G0933_v231.md#origin) | Mathematical roles of the common-root comparison, radial saving and prime optimization. |
| [Residue bound](#finding) | [Statement](../../claims/Yin_C_G0933_v231.md#statement) | All assumptions, both bounds of (2), strict records and reduction to a nonempty denominator. |
| [Residue bound](#finding) | [Images](../../claims/Yin_C_G0933_v231.md#images) | Congruence, both types of discriminant factors and union bound (4). |
| [Residue bound](#finding) | [Weights](../../claims/Yin_C_G0933_v231.md#weights) | Orbit contributions, maximum and minimum splitting, retained prime factors and (6). |
| [Residue bound](#finding) | [Radii](../../claims/Yin_C_G0933_v231.md#radial) | Kernel, diagonal, vanishing moments and combined saving in (7)–(8). |
| [Residue bound](#finding) | [Limit](../../claims/Yin_C_G0933_v231.md#limit) | Uniform support, size and error estimates and identification of the score. |
| [Residue bound](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure including circle roots. |
| [Residue bound](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker's theorem for an irreducible unit on printed p. 322. |
| [Residue bound](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant with absolute value taken after the product. |
| [Residue bound](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant evaluated on roots of a monic polynomial. |
| [Residue bound](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minimum through the given degree and reduction to irreducible units. |
| [Residue bound](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#inputs) | Degree and total measure of all positive powers on the record tail. |
| [Residue bound](#finding) | [C345 v574](../../claims/Yin_C_G0345_v574.md#lifts) | Norm proof of irreducibility for every positive substitution exponent. |
| [Residue bound](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) at exponent one. |
| [Residue bound](#finding) | [C933 v223](../../claims/Yin_C_G0933_v223.md#gcd) | Comparison with the common factor and residual resultant in (5) only. |
| [Residue bound](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#statement) | Bounded-coefficient proof of positivity for a nontorsion unit. |
| [Residue bound](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#energy) | Ordered radial saving as a comparison. |
| [Residue bound](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#proof) | Positive kernel (7) and logarithmic comparison at common depth. |
| [Residue bound](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for prime counts at modulus one. |
| [Residue bound](#finding) | [C147 v274](../../claims/Yin_C_G0147_v274.md#density) | Scaled prime counts on bounded intervals including the origin. |
| [Residue bound](#finding) | [C147 v277](../../claims/Yin_C_G0147_v277.md#statement) | Definitions of the statistic and coefficient at both endpoints and in the interior. |
| [Residue bound](#finding) | [C147 v277](../../claims/Yin_C_G0147_v277.md#score) | Theorem 2 with arbitrary real parameter and uniform maximum in (2)–(3). |
| [Residue bound](#finding) | [C147 v277](../../claims/Yin_C_G0147_v277.md#proof) | Rescaling, lower bound and compact support of maximizers. |
| [Residue bound](#finding) | [C147 v277](../../claims/Yin_C_G0147_v277.md#variation) | Uniform coordinate bound (7) and normalized limiting equation. |
| [Residue bound](#finding) | [C147 v277](../../claims/Yin_C_G0147_v277.md#profile) | Identification of the uniform limiting coefficient. |
| [Residue bound](#finding) | [C147 v277](../../claims/Yin_C_G0147_v277.md#application) | Three weight sums and prime pair saving. |
