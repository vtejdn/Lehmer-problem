---
author: Yin
---

# Explicit character bounds for varying equations

<a id="aas25-u002"></a>
<a id="bound"></a>
## Dependence on degree and length

On 28 December 2026 UTC I checked the [22 June 2025 preprint, arXiv:2502.10549v2](readme.md#edition) for Sheng Yin with two research delegates.
The individual checks concerned an application to two coprime equations.
For the [fixed-system use](Yin_U001.md#aas25-u001) only finiteness of the set of possible short characters was needed.

Let \(F_j\) be nonzero integral Laurent polynomials in \(n\) variables with common torus zero set \(V\).
Write \(D\) for the maximum projective degree of their individual hypersurfaces in the embedding \(x\mapsto(1:x)\), and let \(h=\max_j\log\|F_j\|_1+(n+13)\log(n+1)D\), with the sum of absolute coefficients as norm.
Suppose \(a\in\mathbb Z^n\setminus\{0\}\) and \(\xi\) is a nonzero algebraic number of infinite multiplicative order.
If \(\xi^a\) lies on a component of \(V\) of codimension \(k\ge2\), the estimate in [Théorème 1.2, (1.1), p. 2](../../../literature/pdf/AAS25--arxiv-v2.pdf#page=2) gives a nonzero \(b\in a^\perp\cap\mathbb Z^n\) with
\[
                   \|b\|_2\le(4n)^{17n} h D^{k-1}[\log(hD^k)]^{2n}.
\]
Neither a height bound on \(\xi\) nor primitivity of \(a\) occurs.
I checked the statement, degree convention and logarithm exponent against pp. 1–2, 4 and 18.
For the two-equation application I retain the specific inputs below and use a separate derivation of the bound.
The following reading does not certify the full proof, the additional algorithmic assertions or all values of \(k\).

<a id="inputs"></a>
## Inputs used in the two-equation proof

I checked [Lemmes 2.2–2.3, pp. 5–6](../../../literature/pdf/AAS25--arxiv-v2.pdf#page=5), including the use of an adapted basis to compare prefix degrees with successive minima.
For a saturated rank \(i\) character lattice \(\Lambda\) with associated subtorus \(T\), let \(A\) be the largest absolute \(i\)-rowed minor of a lattice basis.
The degree lies between \(A\) and \(\binom ni A\).
Both ratios between degree and Euclidean covolume are at most \(\binom ni^{1/2}\).
These inequalities use the cited degree comparison with the maximum and sum of absolute minors, which I accept at statement level.

In [§3, pp. 6–8](../../../literature/pdf/AAS25--arxiv-v2.pdf#page=7) I checked the normalization of the absolute logarithmic point height, additivity of projective height on cycles and formulas (3.2)–(3.7).
For a primitive homogeneous integral equation of a reduced hypersurface of degree \(e\), its projective height is the unit sphere mean of the log modulus plus \(e\sum_{i=1}^n\sum_{j=1}^i j^{-1}/2\).
In (3.3) I read the sphere as the unit sphere in the \(n+1\) homogeneous coordinates, consistently with the polynomial and \(S_{n+1}\) in that formula.
The adjacent description gives \(\mathbb C^n\) instead.
For an irreducible torus subvariety \(X\), normalized height differs from projective height by at most \(\frac72(\dim X+1)\log(n+1)\deg X\).
Normalized height vanishes on a subtorus and dominates degree times the essential minimum.
I use projective heights of effective cycles in the nonnegative normalization of this section.

I checked the field hypothesis, set-theoretic components and constant in [Théorème 4.1, pp. 8–9](../../../literature/pdf/AAS25--arxiv-v2.pdf#page=9).
For projective varieties irreducible over the same number field, the sum of intersection degrees is bounded by the degree product.
The sum of intersection heights is at most the two mixed height-degree terms plus \(c\) times the degree product, with \(c\le n\log2+(n+1)^2/2\) by the displayed double sum.
The underlying results of arithmetic intersection theory and the height inequalities are accepted as external inputs.
I did not recheck their proofs in the earlier references.

<a id="limits"></a>
## Points requiring care in the argument

I checked the projection and isogeny argument of [Lemme 5.1 and the deduction of Corollaire 5.2, pp. 11–12](../../../literature/pdf/AAS25--arxiv-v2.pdf#page=11) and the component choice and estimates in [§6, pp. 13–18](../../../literature/pdf/AAS25--arxiv-v2.pdf#page=13) at the following points.

* Corollaire 5.2 applies a [height theorem with ambient dimension at least two](../AV12/Yin_U003.md#minimum) in dimension \(t=\dim T\).
  The printed statement needs a restriction or a change at \(t=1\).
  For \(T=\mathbb G_m\times\{1\}\) and \(Y=\{(2,1)\}\), the smallest torsion variety containing \(Y\) is \(T\).
  Both \(\deg T\) and the relative rational obstruction index are one, so the expression contains a negative power of \(\log1\).
  I exclude that application, using an individual height bound in dimension one.
* In the torsion case on p. 13 one must choose a nonzero support difference in the annihilator lattice.
  The identity there need not hold for an arbitrary support difference.
  For example, take \(F_1=(X_1-1)(1+X_3)\), \(F_2=X_2-1\) and \(a=(0,0,1)\).
  The third coordinate vector is a support difference and is not orthogonal to \(a\).
  This example has identically zero specializations, which are excluded in our application.
* The minimum dimension in the argument for Scolie 6.2 on p. 14 does not by itself explain why a component remains a component after restriction.
  A smaller component can become contained in the restriction of a larger one.
  I use the maximum dimension through the given point to establish the common-component property needed here.
* On p. 17 the two occurrences of the essential minimum of \(V\) in the step using (6.7) need the essential minimum of \(Y\) for that deduction.
  I use the estimate for \(Y\) throughout.

These issues concern steps of the proof.
They do not give a counterexample to (1.1).
