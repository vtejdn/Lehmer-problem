---
author: Yin
---

# Independent review of strict degree records under unitary Laurent substitution

<a id="finding"></a>
## What the determinant can split

On 2026-12-29T09:40 UTC I reviewed the full statement and argument of C970 v1 for Yin as an isolated agent with no role in developing the proof.
The inspected file before assessment had SHA-256 `0E56F3B6331C812AC92C287EAEA36CAF750A181E9722288573AF4A150434535E`.
I formed and reported my initial findings from the claim before consulting its sources and comparison passages.
I received no prior verdict or development discussion.

I find the argument valid at its stated scope.
Let \(P\) be any monic irreducible strict record unit polynomial with \(0<\mu<\log 2\).
For any rational Laurent matrix unitary on the circle with uniform averaged eigenvalue distribution, every nonzero root \(y\) of \(D=\det P(A)\) satisfies \(m(y)\ge\mu\), even for rational \(D\) and unbounded degree of \(y\).
An integral \(D\) therefore has at most \(r\) nonmonomial irreducible factors counted with multiplicity.
The example \(A=zI\) gives \(D=P^r\).
This rules out the proposed descent in this class and leaves the unrestricted gap undecided.

### The degree window and the sign test

The coefficient bound in C933 gives attainment, and below \(\log 2\) an irreducible factor of positive measure of a minimizer also attains the minimum.
It has nonzero nontorsion roots, so Theorem 1.6 of Amoroso and David applies in rank one with \(\kappa(1)=3\).
Multiplication by the factor degree \(j\le n\) converts absolute height into total measure and gives the lower bound with \(\log(3n)\).
The weighted minimum on each integer tail exists because the weighted values diverge.
Starting at a strict drop makes the minimizer a strict record even if it is the left endpoint.
Comparison with every later index gives (1) simultaneously.
For a common upper cutoff \(d\exp(o(\log d))\), the logarithmic ratio tends uniformly to one.
Thus the sum over \((1+\delta)r\) factors exceeds \(r\mu\) eventually for each fixed \(\delta>0\), regardless of growth of \(r\).

The Galois action permutes the sign classes, and within each class taking the positive part of the sum of logarithms preserves the sum of positive parts.
The polynomial of class products counted with repetitions has Galois-invariant algebraic integer coefficients.
It would therefore give the same positive measure in smaller degree if any class were nonsingleton.
In a common normal closure the stabilizer of \(y\) then fixes \(x\) by (2), even for reversed signs.
If \(m(y)<\mu\), the leading and constant coefficients of its primitive minimum force \(y\) to be a unit.
The norm to \(K\) has no cancellation within each embedding fiber, including those with all logarithms zero.
Both signs occur for the record unit, so dividing \(m(y)\) by the embedding multiplicity \([K:\mathbb Q(v)]\) gives a positive measure below \(u_d\) in degree at most \(d\).

### From eigenvalues to signs

For polynomial \(A\) vanishing at zero, each positive power has trace with zero constant term, and conjugation and uniform trigonometric approximation determine the circle law.
For any matrix with that law, Jensen's formula for one linear factor gives \(m_zF(t,z)=r\log^+|t|\) after averaging, including the integrable circle singularity.
Multiplying over all roots of the monic \(P\) gives \(D\) up to sign and yields \(m(D)=r\mu\).
At \(t=0\) the linear factor has constant boundary modulus one.
No constant eigenvalue can occur since it would contribute an atom.

At the real transcendental parameter the exterior product times the leading coefficient is real of modulus one.
The leading coefficient belongs to the base field, so the Galois action preserves the product.
A maximizing submultiset must include every exterior occurrence and no interior occurrence.
Primitivity and transcendence identify the irreducible factors in \(z\) without degree loss at that parameter.
Rouché's theorem keeps the interior count constant throughout the open parameter disk, including zeros at zero after the Laurent shift.
A full interior count precludes any degree loss, while a zero interior count allows loss without producing an interior root.

Each factor has positive \(T\)-degree by monicity of \(F\) after removing Laurent units.
On generic circle fibers complex conjugation gives a common root with its simultaneous reciprocal.
A Bézout identity over \(\mathbb Q(z)\) would exclude all but finitely many such fibers.
Irreducibility and primitivity give association in the Laurent ring, hence reversal of sides outside the parameter disk.
A small closed disk around a nonzero off-circle root, avoiding zero and the circle and with zero-free boundary, would preserve a positive count on both sides of a boundary parameter.
This proves the neutral case and gives a single choice of sign on every conjugate pair belonging to the rational factor.
The sign proof uses only the single indicated zero mean and absence of constant eigenvalues in addition to the Laurent and unitarity hypotheses.
The count uses the total cost in (3) and nonnegative integral content cost.

### Denominators

For \(q=1\), subtracting the logarithm from a uniform upper bound justifies the iterated integral even at zeros.
The resulting measure one in multiplicative notation permits Boyd's characterization after a monomial shift.
Monicity excludes a pure \(z\) component and absence of atoms excludes a pure \(T\) component.

For \(p^h\Vert q\) with \(h>0\), the selected endpoint coefficients, with scalar and repetitions, have polynomial product equal to a sign by evaluation at the transcendental parameter.
This bounds every specialized Gauss norm below by one.
Multiplicativity and integrality of \(D\) force equality separately for all roots \(x\).
Consequently the nonzero reduction of \(p^hF\) vanishes at each residue of \(x\).
In the extension of the Gauss valuation the exterior eigenvalues contribute total valuation \(-h\) to \(F(x,z)\) by monicity in \(T\).
Since \(x\) is a unit, only unit eigenvalues can supply the compensating positive valuation \(h\), forcing a residue match.

The Laurent determinant identity makes the two extreme \(T\)-coefficients units.
Any denominator must occur between them, so removing them and dividing by \(T\) gives the asserted degree bound without changing the valuation test at a unit.
Choose a coefficient in \(z\) attaining the denominator at \(p\) and scale by \(p^h\).
Then \(f\) has Gauss norm one and \(v_p(f(x))\ge h\) at each record root by the specialized integrality just proved.
The discarded roots of \(f\) contribute constant absolute values there, whose product with the absolute leading coefficient is one by Gauss multiplicativity.
Thus \(v_p(W(x))\ge h\), so \(W\) has positive degree at most \(r-2\), excluding \(r\le2\).
The monic triangular change of columns preserves the Vandermonde determinant, and each column contributes at least \(h\lfloor i/k\rfloor\) to its valuation.
For \(d=ak+b\) the excess in twice the floor sum over \(d^2/k-d\) is \(b(1-b/k)\).
Summing the prime contributions and bounding the determinant by the product of the Euclidean row lengths gives the displayed discriminant bounds.
Using \(\log q\ge\log 2\) in the rearranged inequality \(d/(r-2)\le 1+(\log d+2\mu)/\log q\) proves the size restriction without asserting existence.

### Source coverage and limits

I found the cited source evidence sufficient for these uses.
I checked the recorded statements and normalizations in the four source units below and read [Boyd, §5, printed p. 459](../../literature/pdf/Boy81--published.pdf#page=7) directly.
I accepted the cited established results at statement and applicability level without auditing the original proofs.
I checked the comparison passages for the indicated distinctions only.
This review covers neither the other routes' proofs nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C970 v1, degree window](../../claims/Yin_C_G0970_v1.md#window) | Conditional sequence, all later degrees, uniform cutoff and proposed contradiction. |
| [Finding](#finding) | [C970 v1, signs](../../claims/Yin_C_G0970_v1.md#signs) | Every strict record unit below the threshold and every algebraic nonzero partner satisfying (2). |
| [Finding](#finding) | [C970 v1, matrix](../../claims/Yin_C_G0970_v1.md#matrix) | Distribution, specialization, reciprocal factors, all embeddings, cost and sharp count. |
| [Finding](#finding) | [C970 v1, finite places](../../claims/Yin_C_G0970_v1.md#finite) | Both denominator cases, residue and valuation assertions, discriminant and size bounds. |
| [Finding](#finding) | [C970 v1, scope](../../claims/Yin_C_G0970_v1.md#scope) | Single-parameter sign hypothesis and limits of the obstruction. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and meaning of gap failure only. |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the investigation only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict record reduction and comparison with equal-modulus descent. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 in rank one with the degree normalization. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integer minimum, root product and total logarithmic measure. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary perturbation and multiplicities on both kinds of disks. |
| [Finding](#finding) | [C917 v36](../../claims/Yin_C_G0917_v36.md#half-plane) | Boyd's integral measure-one characterization and Laurent shift only. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#content) | Gauss multiplicativity by reduction over a residue field. |
| [Finding](#finding) | [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) | Comparison with three rational lines in a pencil. |
| [Finding](#finding) | [S55](../../strategies/Yin_S_G0055.md#odd) | Comparison with the cost of odd orders after removing a square. |
| [Finding](#finding) | [C969 v1](../../claims/Yin_C_G0969_v1.md#rank) | Comparison with coefficient rank under simultaneous divisibility conditions. |
| [Finding](#finding) | [C345 v920](../../claims/Yin_C_G0345_v920.md#selection) | A scalar preimage determines its image. |
| [Finding](#finding) | [S39, endpoints](../../strategies/Yin_S_G0039.md#endpoints) | Isometry and integral output comparison. |
| [Finding](#finding) | [S39, operator](../../strategies/Yin_S_G0039.md#mechanism) | Multiplication on the original degree-\(d\) space. |
| [Finding](#finding) | [S46](../../strategies/Yin_S_G0046.md#classes) | Radical tower restriction in the indicated test. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#comparison) | Comparison with a second integral polynomial. |
| [Finding](#finding) | [C147 v290](../../claims/Yin_C_G0147_v290.md#partners) | Joint height in that comparison only. |
| [Finding](#finding) | [C65 v1](../../claims/Yin_C_G0065_v1.md#statement) | Original order and row width assumptions only. |
| [Finding](#finding) | [C430 v1](../../claims/Yin_C_G0430_v1.md#statement) | Prescribed unit residues in the quartic example only. |
