---
author: Yin
---

# Three arbitrary algebraic lines in a pencil of bounded field degree

<a id="statement"></a>
## A gap for positive cost in a pencil

On 29 December 2026 UTC I investigated [the number of small directions](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [three-line theorem](Yin_C_G0972_v7.md#statement) bounds the degree of a field defining all three lines.
Here we bound only the degree of a field defining their span.
The individual lines can have unbounded degrees over that field.
We also give a lower bound for the cost of the other factors of a complete inverse image.

Let \(D\ge1\) be an integer, \(K\) a number field of degree at most \(D\), and \(W\subset K[z]\) a two-dimensional space with no common nonconstant factor.
A line means a one-dimensional subspace of \(\overline{\mathbb Q}W\) over \(\overline{\mathbb Q}\).
For a nonzero representative \(P\) its cost is
\[
                        w(P)=\sum_{P(\alpha)=0}h(\alpha)
\]
with multiplicity, using [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and \(h(0)=0\).
The cost vanishes exactly when all nonzero roots are roots of unity by [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001).
We call \(W\) exceptional if it has the form
\[
      W=\operatorname{span}_K\{1+\xi z^{2b},z^b\},\qquad
       b\ge1,\quad \xi\in K\text{ zero or a root of unity}.           \tag{1}
\]

There are \(c_D>0\) and an integer \(N_D\ge3\) with the following properties outside (1).
For every \(n\ge3\) distinct lines with representatives \(P_1,\ldots,P_n\),
\[
 \boxed{\quad \sum_{i=1}^n w(P_i)=0
       \quad\text{or}\quad \sum_{i=1}^n w(P_i)\ge c_D n .\quad}        \tag{2}
\]
The zero alternative requires \(n<N_D\).
Among **all** lines of cost less than \(c_D\), either every cost is zero or there are at most two lines.
In the latter case each such line is defined over \(K\) or the two form a conjugate pair over a quadratic extension of \(K\).

In (1) there are infinitely many zero lines and infinitely many lines of arbitrarily small positive cost.
In particular the exceptional pencils are exactly those with infinitely many zero lines, even for an individual number field of arbitrary degree.

<a id="proof"></a>
## Bounding the extension from the number of small lines

Use \(N_D\) and \(a_D>0\) from [the many-line bound of C976 v1](Yin_C_G0976_v1.md#statement), so the average cost of any \(n\ge N_D\) lines outside (1) is at least \(a_D\).
Consequently the entire set of lines with cost less than \(a_D\) has fewer than \(N_D\) elements.
It is stable under every automorphism of \(\overline{\mathbb Q}\) fixing \(K\), by invariance of \(W\) and of absolute height.
In fixed basis coordinates over \(K\), a projective ratio of such a line is infinity or an algebraic number of degree less than \(N_D\) over \(K\), by separability.

Take
\[
           c_D=N_D^{-1}\min\big(a_D,\epsilon_{D N_D^3}\big)
\]
with \(\epsilon\) from [C972 v7](Yin_C_G0972_v7.md#statement).
For \(3\le n<N_D\) suppose the sum in (2) is less than \(c_D n\).
Every line in the list has cost less than \(a_D\).
Any three are therefore defined over an extension of \(\mathbb Q\) of degree at most \(D N_D^3\), by adjoining their three ratios to \(K\).
We may scale representatives into that field.
Any two distinct lines span the extended pencil, so the three representatives have no common nonconstant factor by the Bézout identity for the original generators.
Their linear relation has no zero coefficient.
Their sum of costs is less than \(\epsilon_{D N_D^3}\), forcing all three costs to vanish.
This holds for every triple, proving (2).
For the assertions about all lines below \(c_D\), apply (2) to each triple and use the same orbit argument when the set has at most two elements.

In (1) take \(\beta\in\overline{\mathbb Q}^\times\).
Other than the line of \(z^b\), the nonconstant representatives with constant term one arise as
\[
   1-(\beta^{-1}+\xi\beta)z^b+\xi z^{2b}
                    =(1-\beta^{-1}z^b)(1-\xi\beta z^b).
\]
Indeed the parameter equation is linear or quadratic with nonzero constant term when written as \(1-y\beta+\xi\beta^2=0\), and each value attained has at most two preimages.
The value \(y=0\) for \(\xi=0\) is omitted by this parametrization and gives the constant one.
By \(h(x^b)=b h(x),\ h(1/x)=h(x)\) for \(x\ne0\) and invariance under multiplication by roots of unity, the displayed cost is \(h(\beta)\) for \(\xi=0\) and \(2h(\beta)\) otherwise.
Use roots of unity and the numbers \(2^{1/j}\) for \(j\to\infty\), respectively.
This extends [the integral zero construction](Yin_C_G0345_v991.md#scope).

<a id="products"></a>
## Complete inverse images and their complements

A product \(F=\prod_i P_i^{e_i}\) up to a nonzero algebraic scalar, with the distinct lines of (2) and arbitrary integer multiplicities \(e_i\ge1\), has
\[
           w(F)=\sum_i e_i w(P_i)
\]
by counting roots.
Thus outside (1), when at least three lines occur and \(w(F)>0\), for each nonzero polynomial factor \(P\) of \(F\) over \(\overline{\mathbb Q}\),
\[
                       w(F/P)\ge c_D n-w(P).                         \tag{3}
\]
This covers any nonzero binary form evaluated on a basis \(U,V\) of \(W\) if its linear factorization over \(\overline{\mathbb Q}\) has at least three distinct projective directions and the product has positive cost.
In fact independence of the generators makes distinct linear factors give distinct lines.
If \(F\) is primitive integral then \(w(F)=m(F)\) by the [primitive height formula](Yin_C_G0972_v7.md#inputs), where \(m\) denotes total logarithmic Mahler measure.
For integer factors of such an \(F\), primitivity follows since a prime dividing the coefficients of a factor divides all coefficients of \(F\).

For a single algebraic target \(\alpha\) of relative degree \(n\ge3\) over \(K\), the conjugate lines of \(U-\alpha V\) have equal cost.
Thus for a pencil outside (1),
\[
                w(U-\alpha V)>0\quad\Longrightarrow\quad
                w(U-\alpha V)\ge c_D .                              \tag{4}
\]
When \(n\ge N_D\) positivity is automatic.
This uses no condition on the height of \(\alpha\).
If \(R=U/V\) and \(\beta\) is nonzero and nontorsion with \(R(\beta)=\alpha\), let \(p_\beta\) be its monic minimum over \(K\), of degree \(d_\beta\).
Then \(p_\beta\) divides the product \(F\) of all \(n\) conjugate fibers, a polynomial over \(K\), and (3) gives
\[
                        w(F/p_\beta)\ge c_D n-d_\beta h(\beta).      \tag{5}
\]
Thus a single small preimage does not contradict (4).

<a id="records"></a>
## Application to a strict record and the boundary at two lines

Suppose there is a sequence of [strict degree records](Yin_C_G0933_v35.md#records) \(P\) of positive measures tending to zero.
On its tail let \(F\) be any multiple of \(P\) by a product of monomials and cyclotomic polynomials, up to a nonzero algebraic scalar.
Then the nonzero nontorsion roots of \(F\) are exactly those of \(P\), each with multiplicity one, and \(w(F)=m(P)\).
If \(F\) is a product of lines as above with at least three distinct directions over a pencil defined over a field of degree at most the fixed \(D\), eventually (2) forces (1).
Every polynomial in the extended pencil in (1) belongs to \(\overline{\mathbb Q}[z^b]\).
The same support constraint holds for \(F\), so any root of \(P\) gives a full orbit of \(b\)-th root rotations of nonzero nontorsion roots.
The [distinct powers property](Yin_C_G0901_v163.md#rows) forces \(b=1\).
If \(\xi\ne0\), any such root \(\beta\) belongs to a quadratic fiber whose other root is \(\xi^{-1}/\beta\), also nontorsion.
But \(1/\beta\) is a root of \(P\) by reciprocity.
The same distinct powers property forces \(\xi=1\).
Thus the only maps left for a product on at least three lines are, up to target changes over \(K\), the variable itself and \(z+z^{-1}\).

At two lines even conjugate directions can realize shrinking costs outside (1) if the unrestricted gap fails.
In [the construction of C345 v953](Yin_C_G0345_v953.md#rotations), each such late record of even degree \(d\) gives coprime \(U,V\in\mathbb Z[z]\) with \(U(0)=1,\ \deg U=2d\), and \(V\) nonzero and odd of degree less than \(2d\).
The product \((U+\sqrt2 V)(U-\sqrt2 V)\) is monic integral of measure \(4m(P)\), so the conjugate lines each cost \(2m(P)\).
The subspace of elements vanishing at zero is generated by \(V\).
If (1) held with \(\xi=0\), this generator would have the largest degree of the pencil.
With \(\xi\ne0\) it would be a multiple of \(z^d\), impossible by oddness.
This explains the boundary at two lines without providing a shrinking sequence or excluding the general trace representation.

## Assessment history

### Decision three

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:33 |
| status | proved |
| reason | I accept the trichotomy and the complement estimates. Outside the exceptional pencils the orbit size of every small line is uniformly bounded, allowing the use of the three-line theorem over the compositum. The two-line boundary uses a conditional construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers, (1)–(2), zero cases, small lines and their fields of definition. |
| argument | [Proof](#proof) | Uniform constants, orbit sizes, triples, coprimality, exceptional parametrization and both infinite families. |
| argument | [Products](#products) | Multiplicities, arbitrary divisors, binary forms, primitivity, relative conjugates and (3)–(5). |
| argument | [Records](#records) | Conditional tail at fixed degree bound, both exceptional maps and the two-line example. |
| dependency | [Many lines](Yin_C_G0976_v1.md#statement) | Uniform mean bound outside the same exceptional pencils for arbitrary algebraic lines. |
| dependency | [Three lines](Yin_C_G0972_v7.md#statement) | Nonzero relation over the common field, unrestricted polynomial degrees and the gap in (1). |
| dependency | [Primitive identity](Yin_C_G0972_v7.md#inputs) | Total logarithmic measure from primitive factors with all root multiplicities. |
| dependency | [Integral comparison](Yin_C_G0345_v991.md#scope) | Exceptional zero construction after translation and sign change of the parameter. |
| dependency | [Degree records](Yin_C_G0933_v35.md#records) | Strict decrease in (9), existence under gap failure, irreducibility, reciprocity, parity and norm descent. |
| dependency | [Distinct powers](Yin_C_G0901_v163.md#rows) | Singleton conjugate classes modulo torsion for each sufficiently small record. |
| dependency | [Rotations](Yin_C_G0345_v953.md#rotations) | Conditional construction, integrality, coprimality, parity, degree and measure of the four rotations. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimum, degree divisor, conjugation, powers, inversion, torsion, zero and radicals of two. |
| dependency | [Kronecker](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with the multiplicity qualification, applied to irreducible minima. |
| review | [R2649](../audits/reviews/Yin_R_G2649_v1.md#finding) | Isolated independent review of the thresholds, all algebraic directions, products, record application and the conditional example. |

## Current assessment

[Selected decision](#decision-three)
