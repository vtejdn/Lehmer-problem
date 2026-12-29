---
author: Yin
---

# Relative norms below a degree minimum and the signs of logarithms in each fiber

On 29 December 2026 UTC I investigated the [relative norm question](../strategies/Yin_S_G0056.md#relative) in draft D170 as a delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [substitution test](../strategies/Yin_S_G0001.md#adaptive-allocation) asks how a factor with smaller positive measure would have to split above the field of a record.
The [normal orbit product in C901 v81](Yin_C_G0901_v81.md#norm) and the [tower threshold in C901 v87](Yin_C_G0901_v87.md#filtration) together answer the question even for products and radicals from different factors.
The [proper-subfield argument for a strict record](Yin_C_G0345_v588.md#norm) gives a related height bound when the coefficient already lies in the field of the record.

<a id="threshold"></a>
## The first step size that can introduce a smaller measure

Use [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(m(z)=(\deg z)h(z)\) for nonzero algebraic numbers, with absolute logarithmic height \(h\).
Write \(u_d\) for the [minimum positive measure](Yin_C_G0933_v35.md#records) of a nonzero integer polynomial of degree at most \(d\).
In particular \(u_d\le\log 2\).
In a fixed algebraic closure of \(\mathbb Q\), put
\[
 S_d=\{y\in\overline{\mathbb Q}^{\,\times}:0<m(y)<u_d\},\qquad
 D_d=\{x\in\overline{\mathbb Q}^{\,\times}:x^n\in\langle S_d,\mu_\infty\rangle
                 \text{ for some integer }n\ge1\}.
\]
Both sets are stable under rational conjugation.
Elements of \(S_d\) are units since the absolute leading and constant coefficients of their primitive minima are positive integers less than two.
All elements of \(D_d\) are units as well, since a positive power and its inverse are integral.
There is no bound on the height, degree or total measure of a product in this definition.

Fix \(M>0\) and take \(d\) sufficiently large in terms of \(M\), with \(u_d\le M\).
This permits every sufficiently large \(d\) if \(u_d\to0\), or unconditionally if \(M\ge\log2\).
For a nontorsion \(z\) write \(\gamma_z\) for the [product of the rational conjugates whose quotients by \(z\) are roots of unity](Yin_C_G0345_v264.md#labels), \(d_z=\deg\gamma_z\) and \(L_z\) for the rational splitting field of \(z\).
Use the normal base of C901 v87,
\[
              K_{\le d}=\prod_{0<m(z)\le M,\ d_z\le d}L_z ,
\]
where the product denotes a compositum.
Every \(y\in S_d\) has \(d_y>d\), since \(m(\gamma_y)=m(y)\).
Thus its [canonical block size](Yin_C_G0345_v270.md#statement) \(b_y\) is defined.
Put
\[
 B_d=\min_{y\in S_d} b_y,\qquad
 B_d^{\rm all}=\min_{0<m(z)\le M,\ d_z>d}b_z
\]
with empty minima \(+\infty\).
By the [uniform bound and exact threshold](Yin_C_G0901_v87.md#filtration),
\[
             B_d\ge B_d^{\rm all}\gg_M d/(\log(3d))^{212}.
\]
The larger bound \(B_d\) concerns improvement of the minimum alone.
The smaller bound \(B_d^{\rm all}\) protects the entire bounded spectrum.

Let \(F\) be the union of all finite towers over \(K_{\le d}\) allowing at each step either degree strictly less than \(B_d\) or any finite extension whose normal closure over the preceding field has solvable Galois group.
The alternatives may be mixed in any order.
Base change does not increase a degree and preserves solvability of a normal closure, so these towers are directed by containment.
Rational conjugation preserves the base and the allowed steps, hence \(F/\mathbb Q\) is normal even though individual towers need not be.
For each \(y\in S_d\) every such degree step is strictly below \(b_y\).
The [individual lower bound over \(K_{\le d}\)](Yin_C_G0901_v87.md#filtration) therefore gives
\[
                             F^\times\cap S_d=\varnothing.                \tag{1}
\]
If \(S_d\ne\varnothing\), the tower reaching a minimizing \(y\) with steps of degree at most \(B_d\) and solvable steps exists by the [upper bound](Yin_C_G0901_v87.md#degree).
Thus \(B_d\) is sharp for (1) even if \(B_d^{\rm all}\) is smaller.

The field \(F\) is closed under the same steps.
For a step of degree below \(B_d\) descend a defining polynomial to a tower containing its coefficients.
For a finite solvable normal closure over \(F\), take a separable polynomial defining it as a splitting field and descend the coefficients to one tower \(T\).
In its finite splitting field over \(T\), the intersection with \(F\) is generated over \(T\) by finitely many elements, all contained in a larger tower \(T'\).
The splitting groups over \(T'\) and \(F\) then coincide by restriction, so the step is already allowed over \(T'\).
This also covers towers continued by unions at limit stages, since a step over a subfield of \(F\) can be extended to \(F\) by base change.
An infinite solvable Galois extension is covered by its finite Galois subextensions.

<a id="norm"></a>
## From the missing measures to all relative norms

For every \(\mathbb Q\subseteq E\subseteq F\), every \(x\in D_d\), and every finite extension \(H/E\) containing \(x\), one has
\[
                              N_{H/E}x\in\mu_\infty.                      \tag{2}
\]
In fact (1) and (2) are equivalent for any algebraic \(F\) normal over \(\mathbb Q\).
The reverse implication takes \(E=H=F\) and \(x\in S_d\cap F\).

For the forward implication take \(y\in S_d\) and \(v=N_{F(y)/F}y\).
Apply the [orbit product argument](Yin_C_G0901_v81.md#norm) to the normal subgroup \(\operatorname{Gal}(\overline{\mathbb Q}/F)\) acting on the rational conjugates of \(y\).
Equivalently one can work in \(L_y\) with the normal fixed field \(F\cap L_y\).
Every orbit has size \(e=[F(y):F]\), and every rational conjugate of \(v\) is the product over one orbit.
Consequently
\[
             \deg v\le(\deg y)/e,\qquad h(v)\le e h(y),\qquad
             m(v)\le m(y)<u_d .
\]
By (1) the unit \(v\in F\) is torsion.
This uses normality for the partition into orbits of equal size.
It avoids any need to analyze the separate constituents in the [small-unit descent](Yin_C_G0901_v93.md#descent).

For \(x\in D_d\), take a common finite extension of \(F\) containing \(x\) and the finitely many generators and twists in a relation for \(x^n\).
The norm of each generator to \(F\) from this extension is a power of its norm just computed.
Multiplicativity and transitivity of norms imply that a positive power of \(N_{F(x)/F}x\) is torsion, so the norm itself is torsion.
For arbitrary \(E\subseteq F\), the orbit of \(x\) over \(E\) is a disjoint union of orbits over \(F\).
Every orbit product is torsion by the same result for a rational conjugate of \(x\).
Their product is \(N_{E(x)/E}x\), and a further power gives (2).
No normality of \(E\) or inclusion between \(F\) and \(H\) is needed.
Thus \(D_d\cap F^\times=F\cap\mu_\infty\) for any such normal field satisfying (1).
For the field of towers this intersection is all of \(\mu_\infty\), since the cyclotomic extensions are abelian.

<a id="fibers"></a>
## Weighted signs above each embedding

Fix an embedding \(\tau:E\to\mathbb C\), and average uniformly over its \([H:E]\) extensions \(\sigma:H\to\mathbb C\).
For \(X(\sigma)=\log|\sigma x|\) this gives
\[
          \mathbb E_\tau X
          =\frac{\log|\tau(N_{H/E}x)|}{[H:E]}=0.                          \tag{3}
\]
Conversely, (3) for every \(\tau\) implies (2), since the norm is a unit with every rational conjugate of modulus one.
Indeed every embedding of its number field extends to \(E\), and [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) applies.
The unit condition matters in this converse.
In a common finite extension the mean is likewise zero for any real linear combination of logs of a finite tuple from \(D_d\), even with coefficients depending on \(\tau\).

Each fiber is either entirely neutral or has both strict signs.
Writing \(t_+=\max(t,0)\), one has
\[
             \mathbb E_\tau X_+=\mathbb E_\tau(-X)_+
                    =\tfrac12\mathbb E_\tau |X|.                        \tag{4}
\]
Let \(w=w(\tau)\ge0\) be any weight and \(s=s(\tau)\in\{-1,0,1\}\) any proposed sign from the base.
With \(\operatorname{sgn}(0)=0\), (4) gives
\[
 \mathbb E_\tau\!\left[w|X|\,\mathbf1_{\operatorname{sgn}X\ne s}\right]
     =\tfrac12 w(1+\mathbf1_{s=0})\,\mathbb E_\tau|X| .                   \tag{5}
\]
The two signs have equal total absolute logarithm even after any such weighting of the fibers.
One can also condition on the finer embeddings of any larger subfield of \(F\) by using (2) over that subfield.

For global averages \(\mathbb E\) take the uniform embeddings of a common number field containing the finitely many elements in use.
Equations (3)–(5) apply with arbitrary weights and signs determined by the restriction to any number field in \(F\) included in that common field.
With \(w=1\), the global weighted disagreement in (5) is at least \(h(x)\), since \(\mathbb E|X|=2h(x)\).
In particular no base sign agrees everywhere with a nontorsion \(x\), even if it is allowed to be zero.
If a factor has roots given by the conjugates of \(y\in S_d\), weighting each conjugate by its absolute logarithm gives total mass \(2m(y)\).
When a sign is prescribed over a base field, count the common embeddings with their multiplicities and divide by the number extending each embedding of \(\mathbb Q(y)\).
Then at least \(m(y)\) of that mass has the wrong sign.

The equality in (4) concerns logarithmic mass.
Already for the normal field \(\mathbb Q\) and cutoff \(\log 2\), the real root in \((1,2)\) of \(T^3-T-1\) has one positive log and two negative logs among its conjugates.
Indeed the cubic has no rational root, both its local extrema are negative and the nonreal pair has modulus the inverse square root of the real root.
Thus the spectral exclusion (1) alone does not give equality of sign counts.

Nor does (1) alone force a nonneutral root in every fiber.
For the same cutoff, \(E_0=\mathbb Q(\sqrt{13})\) has no element of positive measure below \(\log 2\).
A quadratic unit there of such measure would have, after a possible sign change, a real conjugate \(1<r<2\) and integral trace \(r+1/r\) or \(r-1/r\).
The first lies strictly between 2 and 3, and the second would have to be 1, giving \(\mathbb Q(\sqrt5)\).
For \(t=(1+\sqrt{13})/2\), the roots of \(T^2-tT+1\) over \(E_0\) are reciprocal with the larger in \((1,2)\).
Over the other embedding they are nonreal and neutral, proving irreducibility over the totally real field \(E_0\).
Since a root determines \(t\), its degree is four and its measure lies in \((0,\log 2)\).
These examples test the normal-field implication separately from the additional tower hypotheses.

<a id="height"></a>
## Height and total measure after multiplication

Let \(a\in F^\times\), \(x\in D_d\), \(A(\sigma)=\log|\sigma a|\) and \(X(\sigma)=\log|\sigma x|\).
Use the base \(\mathbb Q(a)\) and let \(s_A=1\) for \(A\ge0\) and \(-1\) otherwise.
The finite-place contributions to \(h(ax)\) and \(h(a)\) coincide because \(x\) is a unit.
On each fiber with \(A\ge0\), subtracting \(A\) from the mean of \((A+X)_+\) leaves the mean of \((-A-X)_+\) by (3).
For \(A<0\) the original positive part is zero.
Hence
\[
 \begin{aligned}
 h(ax)-h(a)&=\mathbb E\bigl(-s_A(A+X)\bigr)_+,\\
 h(ax)&\ge\max\{h(a),h(x)-h(a)\}\ge \tfrac12 h(x).
 \end{aligned}                                                          \tag{6}
\]
The second lower bound inside the maximum uses \(x=(ax)/a\).
Equality \(h(ax)=h(a)\) holds exactly when \(A(A+X)\ge0\) at every nonzero \(A\) and \(X=0\) whenever \(A=0\).
For the latter condition use (3) on each zero fiber.
In particular \(h(a x^n)\ge\max\{h(a),|n|h(x)-h(a)\}\) for all integers \(n\), and arbitrary products and radicals may replace \(x\).

Return to the field \(F\) of towers and suppose that both \(a\) and \(x\) are nontorsion.
For every rational automorphism \(g\) fixing \(ax\),
\[
                 \frac{g(a)}a=\frac{x}{g(x)}\in F^\times\cap D_d
                        =\mu_\infty .
\]
Thus \(g\) preserves the torsion class of \(a\) and fixes its product \(\gamma_a\), so \(\mathbb Q(\gamma_a)\subseteq\mathbb Q(ax)\).
Since \(\gamma_a\in F\), extension of scalars gives
\[
 \begin{aligned}
 \deg(ax)&\ge d_a[F(ax):F]=d_a[F(x):F]\ge d_a B_d,\\
 m(ax)&\ge d_a B_d\,h(a)=B_d\frac{d_a}{\deg a}m(a).
 \end{aligned}                                                          \tag{7}
\]
Indeed \(x\notin F\) and \(F\) is closed under steps of degree less than \(B_d\).
For a root \(a\) of a strict degree-\(d\) record of measure \(u_d\), compression would contradict strictness if \(d_a<d\), and \(a\in K_{\le d}\).
Therefore \(m(ax)\ge B_d u_d\) for every nontorsion \(x\in D_d\).
This separates such multiplicative perturbations of a record from factors improving it.
The argument supplies no absolute lower bound for \(u_d\) itself.

## Assessment history

### Decision fibers

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:57 |
| status | proved |
| reason | I accept the tower, norm, sign and height conclusions. Normality gives a genuine partition into equal orbits, and the degree-sensitive bound survives the use of the whole divisible group. The examples distinguish logarithmic mass from counts. The secondary locator clarified in R2630 leaves the direct proof of matching intact. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Threshold](#threshold) | The two thresholds, the normal tower field and all conclusions (1)–(7) including equality and sharpness. |
| argument | [Norms](#norm) | Equivalence of (1) and (2) for every normal algebraic field, arbitrary intermediate bases, mixed products, radicals and intersection. |
| argument | [Fibers](#fibers) | Equations (3)–(5), converse, real combinations, all base weights and signs, multiplicities and both examples. |
| argument | [Height](#height) | Equation (6), equality and powers, degree and measure in (7) for nontorsion inputs and the strict record consequence. |
| dependency | [Normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimum, root product, all places, embedding weights and Kronecker for units. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Attainment, integer polynomial competitors, strict decrease and irreducibility. |
| dependency | [Compression](Yin_C_G0345_v264.md#labels) | Torsion classes, product stabilizers, degree and total measure including nonunits. |
| dependency | [Canonical blocks](Yin_C_G0345_v270.md#statement) | Uniform large compressed degree at fixed positive measure bound, label count and block size. |
| dependency | [Tower theorem](Yin_C_G0901_v87.md#statement) | Individual target, permitted steps and intermediate normal bases. |
| dependency | [Matching](Yin_C_G0901_v87.md#small) | Equal compressed degrees on a match and reduction to finitely many compressed orbits. |
| dependency | [Exclusion](Yin_C_G0901_v87.md#independence) | Survival of the target alternating factors over towers of smaller steps. |
| dependency | [Sharpness](Yin_C_G0901_v87.md#degree) | Realizing the original target by the stabilizer chain and a solvable step after base change. |
| dependency | [Filtration](Yin_C_G0901_v87.md#filtration) | Exact threshold for each target above the cutoff degree, uniform exponent and distinction from the full spectrum. |
| dependency | [Orbit product](Yin_C_G0901_v81.md#norm) | Equal orbit sizes for normal subgroups, conjugate count and height inequality only. |
| dependency | [Record comparison](Yin_C_G0345_v588.md#norm) | Height bound for a coefficient of smaller degree in the record field, for comparison only. |
| dependency | [Descent comparison](Yin_C_G0901_v93.md#descent) | Decomposition through successive products for a sufficiently small unit, for comparison only. |
| review | [R2630](../audits/reviews/Yin_R_G2630_v1.md#finding) | Isolated independent review including all degree thresholds, arbitrary intermediate fields, equality in the height bound, the examples and direct evidence. |

## Current assessment

[Selected decision](#decision-fibers)
