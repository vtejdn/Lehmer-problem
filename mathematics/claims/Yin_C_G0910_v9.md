---
author: Yin
---

# A bounded denominator in the sixth or seventh trace of a reciprocal quartic

<a id="quartics"></a>
## Finiteness in a bounded exterior-root range

Let \(P\in\mathbb Q[z]\) be monic reciprocal of degree four, with roots \(\lambda,\lambda^{-1},w,w^{-1}\), where \(\lambda>1\) is real and \(|w|=1\).
Roots are counted with multiplicity, and \(w=1,-1\) are allowed.
Write \(t_j(P)\) for its \(j\)-th power sum and \(\operatorname{den}(q)\) for the positive reduced denominator of \(q\in\mathbb Q\).
For every real \(L>1\) and integer \(D\ge1\), only finitely many such \(P\) satisfy
\[
 \lambda\le L,\qquad
 \min\{\operatorname{den}(t_6(P)),\,\operatorname{den}(t_7(P))\}\le D.       \tag{1}
\]
In particular each fixed \(D\) gives a positive lower bound on \(\log\lambda\) throughout the class with the indicated denominator bound, by using \(L=2\) and taking the minimum of \(\log 2\) and the finitely many positive values found below it.
The proof gives no numerical value for this bound.

Put \(x=\lambda+\lambda^{-1}>2\), \(y=w+w^{-1}\in[-2,2]\).
The unordered pair \(\{x,y\}\) is defined over \(\mathbb Q\) since \(P(z)=z^2(z+z^{-1}-x)(z+z^{-1}-y)\).
Let \(C_j(z+z^{-1})=z^j+z^{-j}\), so \(C_0=2,\ C_1=X\) and \(C_{j+1}=XC_j-C_{j-1}\).
For \(n=6,7\) the trace \(t=t_n(P)=C_n(x)+C_n(y)\) satisfies
\[
 0<t\le L^n+L^{-n}+2.                                                \tag{2}
\]
Indeed \(\lambda^n+\lambda^{-n}>2\), and the unit pair contributes a number in \([-2,2]\).
Thus a bound \(D\) on the denominator leaves finitely many positive rational values \(t\) for each \(n\).
We prove finiteness on each of these individual fibers.

<a id="fibers"></a>
## The plane curves at regular and exceptional positive trace values

Let \(F_{n,t}\) be the projective closure of \(C_n(X)+C_n(Y)=t\) over \(\mathbb Q\).
At infinity its equation reduces to \(X^n+Y^n=0\), with \(n\) distinct smooth points, as the derivative in \(X\) there is nonzero.
By \(C_n(2\cos\theta)=2\cos(n\theta)\), the derivative has precisely the \(n-1\) distinct zeros \(2\cos(k\pi/n)\) for \(1\le k<n\), of critical value \(2(-1)^k\).
An affine singularity requires both coordinates critical, so for positive \(t\) the only possible singular fiber is \(t=4\).
All other positive fibers are smooth and geometrically integral, since distinct positive-degree plane components intersect over \(\overline{\mathbb Q}\) and a repeated component would also be singular.
Their genera are \(10,15\) for \(n=6,7\) by the smooth plane genus formula.

For \(t=4\) each singular point is a pair of critical points of value \(+2\).
The quadratic term is nondegenerate since both second derivatives are nonzero, so the points are ordinary nodes.
There are exactly \(4\) nodes for \(n=6\) and \(9\) for \(n=7\).
Both curves are reduced since their singular loci are finite.
If a reduced plane curve splits into two subcurves of degrees \(a,n-a>0\), Bézout gives \(a(n-a)\) intersections counted with multiplicity, and each intersection in these fibers is a transverse node contributing one.
For \(n=6\) the minimum \(5\) exceeds the number of nodes.
For \(n=7\) any splitting into parts of degrees at least two costs at least \(2\cdot5>9\), and there is no line component.
Indeed a vertical line cannot occur, and a line \(Y=aX+b\) would require \(a\ne0\) by degree seven and \(b=0\) by the degree-six coefficient, since \(C_7\) is odd and monic.
Evaluating at \(X=0\) then contradicts \(t=4\).
This proves geometric integrality of the exceptional fibers.
Their smooth projective normalizations both have genus \(6\), since each ordinary node lowers the plane arithmetic genus by one.

<a id="quotient"></a>
## Rational points on the quotient by exchange of the folded roots

Exchange of \(X\) and \(Y\) induces a nonidentity involution on the smooth projective normalization of each fiber.
Its smooth projective quotient is defined over \(\mathbb Q\).
In the smooth fibers the affine fixed points satisfy \(C_n(X)=t/2\), giving \(n\) distinct points since \(t>0\) and \(t\ne4\).
At infinity the only possible fixed points are \([1:1:0]\) and \([1:-1:0]\), of which only the latter occurs and only for odd \(n\).
Thus the counts in the two smooth cases are \(6,8\).

In the exceptional fiber the smooth affine fixed points occur at the simple roots of \(C_n(X)=2\).
These are both \(2,-2\) for \(n=6\) and only \(2\) for \(n=7\), as follows from the critical points and endpoint values.
Over a diagonal node with critical coordinate \(c\), the tangent cone in translated coordinates is a nonzero scalar multiple of \(\xi^2+\eta^2\).
Exchange swaps its two tangent lines and hence fixes neither branch on the normalization.
No point above an off-diagonal node can be fixed.
Including infinity leaves two fixed points in each exceptional normalization.
Writing \(g,g'\) for the genera of the normalization and quotient and \(R\) for the fixed-point count, Riemann–Hurwitz gives \(2g-2=2(2g'-2)+R\).
The quotient genera are therefore

| exponent | positive \(t\ne4\) | \(t=4\) |
| --- | ---: | ---: |
| \(6\) | \(4\) | \(3\) |
| \(7\) | \(6\) | \(3\) |

The point \((x,y)\) associated with \(P\) is smooth even in the exceptional fiber, since \(x>2\) is not critical.
It therefore has a unique lift to the normalization, and its image in the quotient is rational because the Galois group preserves its unordered pair.
A geometric fiber of this quotient consists of one exchange orbit, so distinct unordered pairs of this form give distinct rational points.
The unordered pair also determines \(P\).
Each smooth projective quotient is geometrically integral and has genus greater than one, so it has finitely many rational points by [Faltings, Satz 7, p. 365](https://doi.org/10.1007/BF01388432).
We use this finiteness statement over the number field \(\mathbb Q\), as stated on [the journal page in the 1983 article](https://pazuki.perso.math.cnrs.fr/index_fichiers/Faltings83.pdf#page=17), without an independent review of its proof.
This proves (1), including for reducible rational quartics and for repeated unit roots.

<a id="powers"></a>
## The same bound in a moving power window

For fixed \(L>1\) and \(D\ge1\), only finitely many original \(P\) admit any positive integer \(k\) satisfying
\[
 \lambda^k\le L,\qquad
 \min\{\operatorname{den}(t_{6k}(P)),\,\operatorname{den}(t_{7k}(P))\}\le D.    \tag{3}
\]
Indeed, raising all four roots to the \(k\)-th power with multiplicity gives a monic reciprocal rational quartic \(Q\), by Galois invariance.
Its exterior root is \(\lambda^k\) and \(t_n(Q)=t_{nk}(P)\), so (1) puts \(Q\) in a finite set independent of \(k\).
For each such \(Q\), choose a positive integer \(A\) with \(AQ\in\mathbb Z[z]\).
Every root \(\alpha\) of \(P\) has degree at most four and satisfies \(A Q(\alpha^k)=0\).
By Gauss's lemma its primitive integer minimal polynomial divides \(A Q(z^k)\) in \(\mathbb Z[z]\), so its positive leading coefficient divides \(A\).
Every conjugate of \(\alpha\) has modulus at most \(\max(1,\max_{Q(\beta)=0}|\beta|)\).
The degree, leading coefficient and conjugate bounds bound all integer coefficients of this minimal polynomial uniformly in \(k\).
Thus only finitely many \(\alpha\), and hence only finitely many \(P\), occur.
In particular, along any sequence of these quartics with \(\lambda\to1^+\) and any choice of positive \(k\) with \(\lambda^k\) bounded above, both reduced trace denominators in (3) tend to infinity.
The statement concerns the degree-four root distribution above and does not bound the coefficients' denominators in terms of \(L,D\) effectively.

## Assessment history

### Decision quartic-power-trace-gap

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:46 |
| status | proved |
| reason | The positive trace fibers have smooth projective exchange quotients of genus at least three. Faltings's finiteness theorem and the degree bound on inverse powers give the stated quartic gap and moving-window finiteness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounded-denominator quartics](#quartics) | Bounded-denominator quartics. |
| argument | [Regular and exceptional fibers](#fibers) | Regular and exceptional fibers. |
| argument | [Exchange quotient](#quotient) | Exchange quotient. |
| argument | [Moving power window](#powers) | Moving power window. |
| review | [Independent review of the quartic trace gap](../audits/reviews/Yin_R_G1246_v1.md#finding) | Independent review of the quartic trace gap. |

## Current assessment

[Selected decision](#decision-quartic-power-trace-gap)
