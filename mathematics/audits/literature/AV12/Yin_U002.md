---
author: Yin
---

# Products of absolute heights of multiplicatively independent numbers

<a id="product"></a>
## Amoroso and Viada, Corollary 1.6

Take \(t\ge2\) nonzero algebraic numbers \(z_1,\ldots,z_t\) in a number field \(K\) of absolute degree \(D=[K:\mathbb Q]\).
Suppose they are multiplicatively independent, meaning \(\prod_i z_i^{a_i}=1\) for integral \(a_i\) only when every \(a_i\) is zero.
Equivalently the classes in the multiplicative group modulo torsion are independent over \(\mathbb Z\), since a product that is a root of unity becomes one after taking a positive power.
For the absolute logarithmic Weil height \(h(z)=h(1:z)\), [Corollary 1.6, p. 359, PDF p. 5](../../../literature/pdf/AV12--published.pdf#page=5) gives
\[
       \prod_{i=1}^{t}h(z_i)
          \ \ge\ D^{-1}\big(1050t^5\log(3D)\big)^{-t^2(t+1)^2}.
\]
Here \(t\) is the paper's \(n\), and all logarithms are natural.
There is no requirement that the numbers generate \(K\).
One can take their joint field, of degree the cardinality of the Galois orbit of the ordered tuple, or a containing number field.
An upper bound for \(D\) can be used on the right since that expression decreases with \(D\).
For conjugates of equal height \(h>0\), this gives
\[
       t\log(1/h)\le \log D+t^2(t+1)^2\log(1050t^5\log(3D)).
\]
The product uses the individual absolute heights, whereas the [hyperplane estimate](Yin_U001.md#av12-u001) concerns a projective vector.

<a id="argument"></a>
## Source argument and inspection limits

I read the statement in the [published edition](readme.md#published) and the [height conventions on pp. 355–356](../../../literature/pdf/AV12--published.pdf#page=1).
I also read Corollary 1.5 on p. 359, [Definition 2.1 on p. 360](../../../literature/pdf/AV12--published.pdf#page=6) and [the deductions of Corollaries 1.5 and 1.6 on pp. 378–379](../../../literature/pdf/AV12--published.pdf#page=24).
Corollary 1.5 concerns a variety irreducible over the rationals that is contained in no finite union of proper torsion varieties.
It bounds the essential minimum from below in terms of the obstruction index, the least degree of a hypersurface containing the variety.
The essential minimum is the infimum of the positive height bounds for which the corresponding points are Zariski dense.
On a finite conjugacy orbit it equals the common projective height.

For Corollary 1.6 the authors order the heights increasingly and take roots of orders \(\lfloor2h(z_i)/h(z_1)\rfloor\) to compare the joint projective height with \(t h(z_1)\).
The orbit of the tuple of roots is rationally irreducible.
Independence prevents membership in any proper torsion translate of a subtorus, as every such translate imposes a nontrivial multiplicative relation up to torsion.
They compare its obstruction index to its degree, apply Corollary 1.5 and use a one-number lower estimate to simplify the logarithmic factor.
The exponent in the product bound includes taking a \(t\)-th power in the final passage.
I checked the statement, conventions, applicability to a joint field of conjugates and the displayed logarithmic conversion.
The description of the source proof traces its steps only.
I did not audit the general geometric estimates, the cited one-number bound or the full proof with constants.
No erratum for this statement was recorded in the existing source notes.
