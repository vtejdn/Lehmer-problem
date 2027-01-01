---
author: Yin
---

# Principal parts for the integral radical construction and the dependence of the regular term

<a id="origin"></a>
## Which bound at a fixed root is needed?

On 1 January 2027 UTC I revised the proof of [C1029 v1](Yin_C_G1029_v1.md#statement) for Sheng Yin in [S95](../strategies/Yin_S_G0095.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The independent [finding in R3304](../audits/reviews/Yin_R_G3304_v1.md#finding) identifies an ambiguity with a mathematical consequence.
The convention of absolute implied constants would give a false assertion if applied to the regular term of the Laurent expansion at a root of \(P\).
I use an exact value there and give the family from that finding to show why the distinction is needed.
The global estimates and the original polynomial parameters are unchanged.

<a id="statement"></a>
## Corrected version of the construction and both obstructions

Take the entire [statement of C1029 v1 through (7)](Yin_C_G1029_v1.md#statement), including all parameters in (1), the allowed choices in (2), and the height convention in (5).
I assert the same construction, degree threshold, pole criteria and estimates with the following precise convention.
All uniform bounds in (2)–(7) retain their original scope, with absolute implied constants.
For a root \(\alpha\) of \(P\) the function
\[
                       H_\alpha(X)=G_1(X)+\frac{\alpha}{X-\alpha}
\]
is regular at \(\alpha\), with
\[
 \boxed{\quad H_\alpha(\alpha)
              =g-1-\frac{\alpha P''(\alpha)}{2P'(\alpha)} .\quad}        \tag{21}
\]
There is no uniform bound on the modulus of this value over the allowed inputs.
Formula (21) replaces the sentence with \(O(1)\) immediately after the cancellation of the two double coefficients in [the pole calculation of v1](Yin_C_G1029_v1.md#poles).
All other parts of that argument are retained.
The example showing unboundedness uses the general reciprocal input of v1, with no assertion about shrinking strict records.

<a id="calculation"></a>
## The local calculation and its use

Recall \(d=2g\), \(m=N-ng\), \(Z=A/(X^mP^n)\), \(\theta=X\,d/dX\), \(G_j=\theta^j Z/(nZ)\) and \(R=B G_2+C G_1\).
Here \(P\) is irreducible of large degree, monic reciprocal with constant term one and \(0<m(P)\le1\) for total logarithmic Mahler measure.
Use the [normalization of v1](Yin_C_G1029_v1.md#statement) including the leading coefficient.
The power of two \(n\) in (1) is at least two for the indicated degrees.
By (2), \(P^n\mid A-X^N\).
At its simple nonzero root \(\alpha\), \(P\) therefore gives
\[
            A(\alpha)=\alpha^N,\qquad A'(\alpha)=N\alpha^{N-1}.
\]
In particular \(\theta A/A\) is regular there with value \(N\).
Factoring \(P=(X-\alpha)P_1\), we have \(P_1(\alpha)=P'(\alpha)\ne0\) and \(2P_1'(\alpha)=P''(\alpha)\).
Using (12) of v1 we get
\[
 H_\alpha(X)=\frac{\theta A(X)}{n A(X)}-\frac mn
                                      -1-\frac{X P_1'(X)}{P_1(X)}.
\]
Substitution and \((N-m)/n=g\) give (21).

In \(G_2=\theta G_1+nG_1^2\), the derivative of \(-\alpha/(X-\alpha)\) under \(\theta\) contributes \(\alpha^2\) at order two, and the square contributes \(n\alpha^2\).
Since \(H_\alpha\) is regular there, every term involving it has at most a simple pole.
Thus the double coefficient of \(R\) is \((n+1)\alpha^2 B(\alpha)\).
If \(B(\alpha)=0\), its simple coefficient is
\((n+1)\alpha^2 B'(\alpha)-\alpha C(\alpha)\).
These are the orders needed for the original orbit, and no modulus of \(H_\alpha(\alpha)\) enters them.

<a id="family"></a>
## A family in which the regular term grows

Take any sufficiently large odd prime \(g\) and put
\[
        P=X^{2g}-3X^g+1,\qquad \eta=(3+\sqrt5)/2,\qquad
        \alpha=\eta^{1/g}>1 .
\]
This polynomial is monic reciprocal with constant term one.
Its roots satisfy \(X^g=\eta\) or \(X^g=\eta^{-1}\), giving total measure \(\log\eta\in(0,1)\) by the root formula.
For the upper bound, \(\eta<8/3<\exp(1)\) by squaring the inequality for \(\sqrt5\) and using the first four terms of the exponential series.

A proper monic factor of \(X^g-\eta\) of degree \(0<j<g\) over \(\mathbb Q(\sqrt5)\) would give a product \(y\) of its roots in that field with \(y^g=\eta^j\).
Choose integers \(a,b\) with \(aj+bg=1\).
Then \(z=y^a\eta^b\) lies in the same real field with \(z^g=\eta\).
It is a root of the monic integer polynomial \(P\), hence integral.
Its norm in the quadratic field is one, since its \(g\)-th power has norm one and \(g\) is odd.
The integral trace \(z+z^{-1}\) would lie strictly between \(2\) and \(3=\eta+\eta^{-1}\), since \(1<z<\eta\).
This contradiction proves irreducibility over the quadratic field of \(X^g-\eta\).
As \(\alpha^g=\eta\) generates the quadratic field, \(P\) is irreducible over the rationals.

The auxiliary choices of v1 exist here.
For example \(W=X^{N/2}+\bar P^n(1+X^{N-nd})\) has the required reflection and constant coefficient and is monic of degree \(N\), so the construction of (2) applies.
The calculation at \(\alpha\) uses only (2).
Differentiating \(P'=g X^{g-1}(2X^g-3)\) gives
\[
 \frac{\alpha P''(\alpha)}{2P'(\alpha)}
      =\frac{g-1}{2}+\frac{g\eta}{2\eta-3},\qquad
 H_\alpha(\alpha)=-\frac12-\frac{3g}{2\sqrt5}.
\]
This is unbounded through the odd primes.

<a id="assembly"></a>
## Scope of the retained proof

I use the following arguments from the fixed mathematical body of C1029 v1, with its input scopes and the independent coverage of [R3304](../audits/reviews/Yin_R_G3304_v1.md#finding) and [R3305](../audits/reviews/Yin_R_G3305_v1.md#finding).
The [integral correction](Yin_C_G1029_v1.md#lift), [positivity and mass](Yin_C_G1029_v1.md#circle) and [formal root extraction](Yin_C_G1029_v1.md#branches) precede (12) and supply (2) and the assertions about the radical.
In [the calculation at the zeros of \(A\)](Yin_C_G1029_v1.md#poles), (12) gives (4) by direct division since \(P\) and \(A\) are coprime and \(A\) is squarefree.
It also gives the integral presentations using \(n\mid m\) and \(n\mid\theta A\).
At the roots of \(P\) use the calculation above.
The [integral estimates of the derivatives](Yin_C_G1029_v1.md#estimates) use global distances to roots of \(AP\) on the exceptional arcs, with the explicit degree factors in that argument.
They make no use of a uniform bound on the regular part at a moving root.
Thus the bounds in (3) and (6) are unchanged.

The [degree threshold](Yin_C_G1029_v1.md#degree) and [simultaneous choice of the square](Yin_C_G1029_v1.md#choice) use (4) and the reductions of (12).
The [common reduction at the prime](Yin_C_G1029_v1.md#reduction) and [descent at degree \(N\)](Yin_C_G1029_v1.md#height) therefore give (7) for the same choices, including the finite costs in (5).
Finally [the original conditional implication](Yin_C_G1029_v1.md#limits) only requires that the double coefficient be nonzero at every root, together with the asserted size conditions.
It still requires a simultaneous choice attaining a bounded height with that full pole class.

## Assessment history

### Decision regular-value-and-retained-height-bounds

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:48 |
| status | proved |
| reason | I select this proof of the construction and both obstructions after R3312 and R3313. The exact value in (21) is finite at a fixed root and unbounded on the indicated family. The polar coefficients use only regularity, and the estimates on the exceptional arcs have their own bounds on distances. This resolves the qualification in R3304 while preserving the original conclusions (2) through (7). The retained parts use the original mathematical text at its reviewed digest, with the direct rechecks of the integral root input in view of the historical mismatch in R1497. The conditional implication still needs an appropriate simultaneous choice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1029 v5](#statement) | Corrected proof of the integral radical construction, the pole criteria, degree threshold and both height obstructions of v1, with the exact regular term and a family proving its nonuniformity. |
| argument | [Local formula](#calculation) | Regular value and the double and simple coefficients. |
| argument | [Unboundedness](#family) | Irreducible reciprocal family, available auxiliary choices and explicit growth. |
| argument | [Remaining argument](#assembly) | Unchanged inputs and estimates, modular tests and the application to the prescribed orbit. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#statement) | Parameters, normalization and original equations through (7), with the explicit convention in this version. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#lift) | Integral lift and prescribed residues. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#circle) | Positivity and logarithmic measure. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#branches) | Integral expansions and the radical degree. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#poles) | Identity (12), cancellation at auxiliary roots and integral presentations. Formula (21) replaces the unqualified local remainder at the original roots. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#estimates) | Bounds using distances to the roots. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#degree) | Degree threshold. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#choice) | Simultaneous modular tests. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#reduction) | Compatible reduction of the ratio and presentation. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#height) | Rational descent of the first coefficients. |
| dependency | [C1029 v1](Yin_C_G1029_v1.md#limits) | Exact hypotheses for the conditional implication. |
| support | [R3304](../audits/reviews/Yin_R_G3304_v1.md#finding) | Original finding with the local qualification and example. |
| support | [R3305](../audits/reviews/Yin_R_G3305_v1.md#finding) | Independent coverage of the original proof at its checked scope. |
| review | [R3312](../audits/reviews/Yin_R_G3312_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3313](../audits/reviews/Yin_R_G3313_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-regular-value-and-retained-height-bounds)
