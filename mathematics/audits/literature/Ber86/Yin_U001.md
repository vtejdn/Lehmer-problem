---
author: Yin
---

<a id="ber86-u001"></a>
<a id="fixed-classes"></a>
# Bertin's fixed-class limit-point assertion and the expansive Salem classes

On p. 21-02 Bertin defines a Pisot number as a real algebraic integer strictly greater than \(1\) whose other conjugates are strictly inside the unit disk.
On p. 21-03 she states that the only limit points of her fixed class \(\mathcal T_q=\Sigma_{q,1}\), \(q\ge2\), are Pisot numbers.
The printed assertion has no exception at \(1\).
She cites her April 1983 Algiers talk [3] there and later on the same page explains that an affirmative answer to her class-coverage question would imply the existence of a least Salem number.
Thus her assertion excludes a sequence of distinct members of any one \(\mathcal T_q\) tending to \(1\).
The exposé supplies neither a numerical separation from \(1\) nor the proof of the limit-point assertion from [3].
This source check adopts the passage as a historical statement. [Source edition](readme.md#edition) · [Pisot convention, p. 21-02](../../../literature/pdf/Ber86.pdf#page=3) · [Limit points, p. 21-03](../../../literature/pdf/Ber86.pdf#page=4) · [Reference 3, p. 21-07](../../../literature/pdf/Ber86.pdf#page=8)

<a id="two"></a>
## The complete comparison for \(q=2\)

Bertin's separation theorem for Salem members of \(\mathcal T_2\) has four cases according to the sign of the constant term of the expansive input and its degree parity.
They can be compared directly with the later [certificate for \(A_2\)](../GV15/Yin_U001.md#interlacing).
Write \(T\) for the Salem minimum, \(K_0\) for the cyclotomic product in Bertin's four formulas, and \(K\) for the product in the later certificate.
At \(q=2\) the later numerator \(L\) is monic integral with all roots on the circle, hence a cyclotomic product.

| Bertin's case | \(P(0)\) | \(\deg P\) | Later \(K\) | Later endpoint comparison \(L(1)\) with \(-(KT)(1)\) |
| --- | --- | --- | --- | --- |
| (a) | \(2\) | even | \(K_0\) | strictly greater |
| (b) | \(2\) | odd | \((X+1)K_0\) | strictly greater |
| (c) | \(-2\) | even | \((X+1)K_0\) | equal |
| (d) | \(-2\) | odd | \(K_0\) | equal |

In (a) and (d) the root \(-1\) belongs to \(L\).
In (b) and (c) it is the last upper semicircle root of \(KT\), accounting for the factor of two at \(1\).
The displayed strict angular inequalities agree in each pair of cases.
Conversely the later certificate falls into one of these four cases according to whether \(X+1\) divides \(K\) and whether its endpoint inequality is strict.
Consequently \(\mathcal T_2\) restricted to Salem numbers is \(A_2\), throughout its range.
The 1986 assertion about limit points therefore already implies a qualitative gap for the entire \(A_2\).
The examples and the separate finite list in the exposé are unnecessary for this implication. [Cases (a), (b), p. 21-04](../../../literature/pdf/Ber86.pdf#page=5) · [Cases (c), (d) and exhaustiveness, p. 21-05](../../../literature/pdf/Ber86.pdf#page=6)
The final corollary also places two of Boyd's small Salem numbers outside this class. [Examples on p. 21-07](../../../literature/pdf/Ber86.pdf#page=8)

<a id="general"></a>
## The fixed point for arbitrary \(q\) and the boundary at \(h=1\)

In describing Salem membership on p. 21-03, Bertin uses the equation \(z=\epsilon Q^*(z)/Q(z)\), with \(\epsilon Q^*(0)=1,\ Q(0)=q\), and \(Q\) free of roots in the closed disk.
Every witness \(P\) of the [later class \(A_q\)](../GV15/Yin_U001.md#expansive-class) gives precisely these data at the same \(q\).
Indeed let \(s=\operatorname{sgn}P(0)\) and set \(Q=sP,\ \epsilon=s\).
Then \(\epsilon Q^*=P^*\), \(Q(0)=q\), and \(zQ-\epsilon Q^*=s(zP-sP^*)\) vanishes at the Salem number and its reciprocal.
The quotient has modulus one on the circle and maps the disk into itself.
Its interior fixed point is simple and unique: the numerator and denominator have disjoint roots, its degree is \(\deg P\ge3\) since the Salem minimum divides a polynomial of degree \(\deg P+1\), and the Schwarz lemma after conjugating the fixed point to zero excludes a second interior fixed point or derivative one.
Thus the stated Salem representation gives \(A_q\subseteq\mathcal T_q\) on Bertin's description of membership, with no increase in \(q\).
On that reading the historical limit-point assertion gives a qualitative gap for each fixed \(A_q\) and hence for any finite union of such classes.

There is a boundary distinction in using this conclusion.
The preceding definition on the same page explicitly treats \(0<h<1\) and requires a unique simple zero in the **closed** disk of a fixed-point equation whose quotient has boundary modulus at most \(h\).
For \(h=1\) Bertin names the class, states that it contains Salem numbers, and supplies the Salem representation, without restating the uniqueness convention at boundary roots.
Indeed the circle conjugates of any Salem root also solve the same integral equation, and the denominator is nonzero there.
A closed-disk uniqueness requirement carried over literally would exclude those Salem numbers.
The all-\(q\) comparison uses the Salem representation printed for this borderline class.
The \(q=2\) comparison has the additional independent identification by the four-case theorem. [Definitions and Salem representation, p. 21-03](../../../literature/pdf/Ber86.pdf#page=4)
