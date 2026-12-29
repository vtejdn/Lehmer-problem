---
author: Yin
---

# Exact costs of completing a strict record under a rational map

<a id="statement"></a>
## Complete inverse images over arbitrary fields

On 29 December 2026 UTC I tested [the cost of completing the fibers](../strategies/Yin_S_G0057.md#many) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [absolute classification](Yin_C_G0976_v7.md#statement) allows a parameter of small positive height.
For an integral multiple of a reciprocal polynomial, the cost of this parameter depends on its least rational power.
Even at the exceptional pencils this cost can be large.

Let \(P\) be a nonconstant monic reciprocal polynomial in \(\mathbb Z[z]\) of degree \(d\), with simple nonzero nontorsion roots, such that distinct roots have distinct \(j\)-th powers for every \(j\ge1\).
Write \(\mu=m(P)\) for its [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
A sequence of [strict degree records](Yin_C_G0901_v163.md#rows) of positive measure tending to zero has these properties on a tail.
All roots of \(P\) are units since its constant term is one.

Consider a nonconstant rational map \(R=U/V\) over \(k=\overline{\mathbb Q}\) of degree \(E=\max(\deg U,\deg V)\), with \(U,V\in k[z]\) coprime.
The admissible polynomials \(F\) are nonzero polynomials in \(\mathbb Z[z]\) divisible there by \(P\) that are products, up to scalar, of elements of the pencil \(\operatorname{span}_k\{U,V\}\).
Repeated elements are allowed.
Equivalently, start with a nonzero homogeneous binary form of positive degree over \(k\) and substitute \(U,V\) for its variables.
This follows by factorization into linear forms.
We count distinct directions up to nonzero scalars, including any fiber supported at infinity when it occurs in such a product.
Put \(I_R(P)=\inf m(F)\), taking the infimum of the empty set to be \(+\infty\).
We allow an arbitrary fractional linear change on the target of \(R\).
This preserves the pencil, since two reduced presentations of a quotient differ only by a nonzero constant.

The following alternatives hold with the absolute constants \(c,N\) of [C976 v7](Yin_C_G0976_v7.md#statement).

1. If \(R\) is neither of the following types, each representation with \(n\ge N\) distinct directions costs \(m(F)\ge cn\).
   In particular \(E\le d/N\) gives \(I_R(P)\ge cd/E\).
2. For \(R=z^b\), \(b\ge1\), one has \(I_R(P)=b\mu\).
3. For \(R=z^{-b}+\xi z^b\), \(b\ge1,\ \xi\in k^\times\), if \(\xi\) is a root of unity of order \(l\), then
   \[
                         I_R(P)=bl\mu .                              \tag{1}
   \]
   If no positive power of \(\xi\) is rational, then \(I_R(P)=+\infty\).
   Otherwise, in the remaining nontorsion case, take the least \(s\ge1\) with \(\xi^s=A/B\in\mathbb Q^\times\), writing the fraction in lowest terms with \(B>0\).
   Put \(r=bs\).
   Then
   \[
      \boxed{\quad I_R(P)=r\mu+
              \sum_{P(\alpha)=0}\log\max\{|A|,B|\alpha|^r\}
                       \ \ge\ r\mu+d\log 2 .\quad}                   \tag{2}
   \]

The second and third alternatives require no restriction on the degree of the map or on the number of directions.
Their finite values are attained.
In those two alternatives the infimum for the cofactor \(F/P\) is obtained by subtracting \(\mu\), with the same convention for the empty set.

<a id="reduction"></a>
## Reduction to the two types and their symmetry groups

For an integer polynomial \(F\) the [sum of the absolute heights of its roots](Yin_C_G0972_v7.md#inputs) equals \(m(F)\) after subtracting the logarithm of the positive content.
This sum is additive under factorization, even over \(k\), and gives [the height of each line](Yin_C_G0975_v2.md#height).
Thus the [complement inequality](Yin_C_G0976_v7.md#relative) applies to the whole product by taking the factor there to be one.
The only pencils it excepts in one variable are the spans of \(1,z^b\) and of \(1+\xi z^{2b},z^b\), up to a common Laurent unit.
Indeed for negative exponent one may reverse the order of the endpoints, with \(\xi\) replaced by \(1/\xi\) in the second case.
The least exponent in the support union is zero by ordinary coprimality, so the remaining common unit is constant.
Each direction accounts for at most \(E\) of the \(d\) distinct roots, proving the first alternative.

For a positive integer \(j\) put
\[
                        L_j(z)=\prod_{P(\alpha)=0}(z^j-\alpha^j).
\]
As in [the completion for rotations](Yin_C_G0972_v8.md#cost), this is monic integral, is squarefree by distinct powers and has measure \(j\mu\) by [the circle formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Its roots are the rotations of the roots of \(P\) by all \(j\)-th roots of unity.
For \(R=z^b\) each admissible polynomial belongs to \(k[z^b]\) and therefore has \(L_b\) as a factor.
The polynomial \(L_b\) itself is admissible.
This proves the second alternative by monic division, additivity and nonnegativity on the integers.

Consider now \(R=z^{-b}+\xi z^b\).
For \(T=z^b\) each factor is proportional to \(T\) or \(1-yT+\xi T^2\).
Consequently \(F\) is a polynomial in \(T\) with rational coefficients.
The nonzero roots in \(T\) form a multiset stable under
\[
                          J_\xi(T)=\frac{1}{\xi T}.
\]
A fixed point of \(J_\xi\) has even multiplicity, since the two roots of a quadratic fiber then coincide.
Conversely a finite set of nonzero values stable under \(J_\xi\) with no fixed point gives an admissible product of lines whenever the polynomial with that root set, after substitution, is integral up to the chosen scalar and divisible by \(P\).
Indeed each pair gives one of the displayed quadratic factors up to scalar.

<a id="torsion"></a>
## The finite rotations required by a root of unity

Suppose \(\xi\) has order \(l\).
In the \(T\)-plane the root set contains every \(\alpha^b\) and its inverse by reciprocity of \(P\).
The multiset is also stable under \(J_{\xi^{-1}}\) by complex conjugation of the rational polynomial.
The composition of the two involutions gives all rotations by powers of \(\xi^2\).
Applying \(J_\xi\) to \(\alpha^{-b}\) gives \(\xi^{-1}\alpha^b\), supplying the other coset when \(l\) is even.
Hence all \(\xi^j\alpha^b\) occur, forcing \(L_{bl}\mid F\).

Conversely these values in \(T\) form the full set of roots of \(L_{bl}\) written as a polynomial in \(T\).
The roots there are simple, no value is torsion and the set is stable under \(J_\xi\).
This gives the required pairs and proves (1).

<a id="rational"></a>
## The rational power of a nontorsion parameter

After removing the initial power of \(T\), the ratio of leading coefficient to constant term of \(F\) as a polynomial in \(T\) is \(\xi^h\), where \(h\) is the number of quadratic factors counted with multiplicity.
As the product contains \(P\), \(h>0\).
Thus the existence of an admissible polynomial implies a rational power.

Assume now \(\xi\) nontorsion with \(\xi^s=A/B\) as in (2).
For each automorphism \(\sigma\) in a [finite Galois extension](../audits/literature/Mil22/readme.md#finite-splitting-field) containing \(\xi\), the set of nonzero \(T\)-roots is stable under \(J_{\sigma\xi}\), since \(F\) has rational coefficients.
One may take the extension to contain all these roots.
Composing with \(J_\xi\) gives the rotations by \(\sigma\xi/\xi\).
These elements generate the entire group of \(s\)-th roots of unity.
Indeed each is in this cyclic group, and if the generated subgroup has order \(s'\), then \(\xi^{s'}\) is fixed by all automorphisms, and hence rational, so \(s'=s\).

It follows that the set contains the two lists
\[
            \eta\alpha^b,\qquad
            \eta\alpha^b/\xi,\qquad
            \eta^s=1,\quad P(\alpha)=0 ,
\]
using reciprocity for the second list as before.
They are disjoint because \(\xi\) cannot be an algebraic unit.
Its rational power \(A/B\) would then be a rational unit, hence \(1\) or \(-1\).
Each list has distinct entries by the distinct powers property at \(r\).
The involution interchanges the lists.

Consequently the integer polynomial
\[
           F_0=L_r(z)\,\widetilde L_r(z),\qquad
           \widetilde L_r(z)=\prod_{P(\alpha)=0}
                                      (A z^r-B\alpha^r)
\]
is an admissible divisor of every \(F\).
Indeed the factors for the second list give \(\widetilde L_r\) up to scalar.
Its coefficients are algebraic integers fixed by all Galois conjugations and its endpoint coefficients are \(A^d\) and \(\pm B^d\).
Thus it is primitive.
Both factors are squarefree and [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) gives divisibility in \(\mathbb Z[z]\).
The circle formula gives exactly the sum in (2) for the measure of \(\widetilde L_r\).
It is at least both \(d\log |A|\) and \(d\log B\), since \(\prod|\alpha|=1\).
As \(\max(|A|,B)\ge2\), this proves (2), including attainment.

<a id="records"></a>
## Consequences for one small input

For example take \(d\ge2N\) and \(0<\mu<\min(cN,d\log2)/2\).
Every admissible polynomial of measure less than \(2\mu\) for any map of degree \(E\le d/N\) forces that map to be a fractional linear change of \(z\) or \(z+z^{-1}\).
In particular this holds when one only pads \(P\) by cyclotomic polynomials, monomials and a sign.
The conclusion still holds for a map of any degree if there are at least \(N\) distinct directions in the product.
The condition on the number of directions cannot simply be dropped in that formulation, since a single fiber of the polynomial map \(P\) gives \(P\) itself.
The [two-line construction](Yin_C_G0976_v2.md#records) also illustrates the difficulty with few directions at a larger cost.

## Assessment history

### Decision completion

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:12 |
| status | proved |
| reason | I accept the cost and attainment results for the stated integral multiples. Taking all conjugate involutions supplies exactly the required rotations, and the two lists for a nontorsion parameter are disjoint by the unit property. The final two-line example serves only for comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C976 v8 statement](#statement) | All input hypotheses, target changes, representations, directions, three alternatives, (1)–(2), emptiness, attainment and cofactors. |
| argument | [C976 v8 reduction](#reduction) | Height and content, absolute constants, signed exponents, degree count, integral orbit product, power map and quadratic pairing in both directions. |
| argument | [C976 v8 torsion](#torsion) | Both involutions, odd and even orders, disjoint rotations, absence of fixed points and attainment of (1). |
| argument | [C976 v8 rational power](#rational) | Coefficient ratio, least exponent, Galois action, both lists, primitivity, divisibility, exact cost and bound in (2). |
| argument | [C976 v8 records](#records) | Both sufficient conditions, strict cutoff, padding, single fiber and scope of the two-line comparison. |
| dependency | [C976 v7 classification](Yin_C_G0976_v7.md#statement) | Absolute constants, geometric Laurent coprimality, arbitrary algebraic directions and the full exceptional form in one variable. |
| dependency | [C976 v7 complement](Yin_C_G0976_v7.md#relative) | Divisor one and all positive multiplicities outside the exceptional pencils. |
| dependency | [C901 v163 records](Yin_C_G0901_v163.md#rows) | Conditional tail of monic irreducible reciprocal units with distinct powers at every positive exponent. |
| dependency | [C972 v7 heights](Yin_C_G0972_v7.md#inputs) | Primitive integer factors, conjugate lists with multiplicity and (2) over the rationals. |
| dependency | [C975 v2 lines](Yin_C_G0975_v2.md#height) | Formula (2), actual degree, scalar invariance, constants and zeros at infinity. |
| dependency | [C972 v8 completion](Yin_C_G0972_v8.md#cost) | Monic integral orbit product, distinct powers, root formula and monic division only. |
| support | [C976 v2 comparison](Yin_C_G0976_v2.md#records) | Conditional two-line example at four times the measure, without divisibility by the original record. |
| support | [C345 v953 rotations](Yin_C_G0345_v953.md#rotations) | Four rotations, their separation from the original roots and their total cost in the comparison. |
| dependency | [Den09 measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, natural logarithm, probability Haar measure and one-variable root formula. |
| dependency | [Hay59 Jensen formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, centered (1.2) with boundary zeros. |
| dependency | [Mil22 splitting field](../audits/literature/Mil22/readme.md#finite-splitting-field) | Kea Books edition, Propositions 2.7, 2.24, 3.2 and Theorem 3.10 for the finite Galois extension and its fixed field over the rationals. |
| dependency | [Hun74 Gauss lemma](../audits/literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers for the divisor and the primitive part of the rational quotient. |
| review | [R2658](../audits/reviews/Yin_R_G2658_v1.md#finding) | Isolated independent review of all alternatives, the small cost consequences and the inputs including the scope of the final comparison. |

## Current assessment

[Selected decision](#decision-completion)
