---
author: Yin
---

# Uniform angular matching for graph Salem numbers and Salem–Boyd families from graph Pisot numbers

<a id="graph"></a>
## The complete graph polynomial after contracting paths

Fix an upper bound \(B>1\).
Every graph Salem number \(\tau\le B\), in the [McKee–Smyth conventions](../audits/literature/MS05b/Yin_U001.md#ms05b-u001), has a monic integer polynomial of coefficient one-norm at most \(L(B)\) whose complete noncyclotomic part is precisely the minimal polynomial of \(\tau\), once.
Here the coefficient one-norm is the sum of the absolute coefficients.
The [short relation for graph numbers](Yin_C_G0345_v197.md#salem) gives a bound on a polynomial vanishing at the number.
Preserving the entire noncyclotomic factorization requires the exact determinant identity below.

It suffices to take the connected component producing the positive outlier.
Write \(N=|V(G)|\), \(A\) for adjacency, \(P_G(X)=X^N\det((X+X^{-1})I-A)\), and \(t=X+X^{-1}\).
Retain the vertices of degree other than two, marking one for a pure cycle if necessary.
The remaining paths have lengths \(\ell\ge1\), allowing parallel paths between retained vertices and paths returning to their starting point.
Write \(e\) for the number of paths and \(v_0\) for the number of retained vertices.
The [bound on the contracted graph](Yin_C_G0345_v197.md#graphs) bounds \(v_0,e\) and the maximum degree of \(G\) solely in terms of \(B\), since \(m(P_G)=\log\tau\) in either graph convention.
Let \(Q\) denote the Laurent determinant of the [path equations](Yin_C_G0345_v197.md#multiple), with one value at each retained vertex and two coefficients for the solution \(aX^j+bX^{-j}\) on each path.
Then
\[
                 Q(X)=\pm(X-X^{-1})^e\det(tI-A).                     \tag{1}
\]
In particular
\[
                  \big\|(X^2-1)^eP_G(X)\big\|_1\le L(B).             \tag{2}
\]

To prove (1), temporarily give each path its own variables \(y_0,\ldots,y_\ell\), including copies of its endpoints.
Impose the two equations identifying those copies with the retained vertex values, the \(\ell-1\) internal equations \(t y_j-y_{j-1}-y_{j+1}=0\), and the adjacency equation at each retained vertex with its incident neighbor values.
Eliminating the endpoint copies by their unit coefficients gives determinant \(\pm\det(tI-A)\).
Alternatively use \(y_0,y_1\) and all \(\ell-1\) recurrence residuals as coordinates on a path.
This is a triangular change of determinant \(\pm1\), since the \(j\)-th residual has coefficient \(-1\) at \(y_{j+1}\).
Now substitute \(y_0=a+b,\ y_1=aX+bX^{-1}\), keeping the residuals.
This multiplies the determinant by \(X^{-1}-X\) per path.
Eliminating the residuals through their identity equations leaves \(y_j=aX^j+bX^{-j}\) and the remaining matrix is precisely that of \(Q\).
The calculation in \(\mathbb Q(X)\) also gives the Laurent identity at all points where both sides are evaluated as Laurent polynomials.
It includes paths of length one, which have no residuals, and returning paths, which have two separate endpoint copies.
Multiplying (1) by \(X^{N+e}\) gives (2) by the existing determinant expansion bound on the one-norm of \(Q\).

In the nonbipartite convention \(P_G\) has exactly one exterior root, \(\tau\), with multiplicity one.
Thus \((X^2-1)^eP_G\) gives the required polynomial by Kronecker's theorem.
In the bipartite convention \(P_G(X)=\widetilde P_G(X^2)\) by spectral symmetry.
Its two exterior roots are \(w,-w\), both simple, and the exterior root of \(\widetilde P_G(Z)\) is \(\tau=w^2\), once.
Here \((Z-1)^e\widetilde P_G(Z)\) has exactly the coefficient one-norm in (2).
Both polynomials are monic, have constant coefficient of modulus one, and have no zero root.
Any irreducible factor missing the sole exterior root is therefore cyclotomic.

<a id="limit"></a>
## A complete sparse multiple at a Pisot limit

Every graph Pisot number \(\theta\le B\) with minimum \(f\) has a monic cyclotomic product \(C\), possibly one, such that
\[
                               \|Cf\|_1\le L(B+1).                    \tag{3}
\]
In particular the exponent of \(f\) is one.
Choose graph Salem numbers \(\tau_j\to\theta>1\), eventually at most \(B+1\), and take the complete polynomials \(T_j\) just constructed.
Their reversals \(U_j=X^{\deg T_j}T_j(1/X)\) have constant term one and their only zero in the open disk is \(1/\tau_j\), with multiplicity one.
Uniformly bounded integer coefficient sums permit passage to a subsequence with fixed term count and fixed nonzero ordered coefficients.
Each exponent may be assumed constant or tending to infinity, by further subsequences.
On compact subsets of the disk this gives uniform convergence to a polynomial \(U\in\mathbb Z[X]\) with \(U(0)=1\) and \(\|U\|_1\le L(B+1)\).
The moving root implies \(U(1/\theta)=0\).
On a small circle enclosing just this zero of \(U\), and lying in the open unit disk, Rouché's theorem gives exactly one zero counted with multiplicity because \(U_j\) has exactly one there for all large \(j\).
A small circle around any other putative disk zero would force a second disk zero of \(U_j\).
The polynomial \(X^{\deg U}U(1/X)\) is consequently monic integral with no root at zero and a single simple exterior root \(\theta\).
Removing \(f\) leaves a monic integral polynomial with nonzero constant term and all roots of modulus at most one, so Kronecker's theorem proves (3).
The limiting leading coefficient of \(U\) need not be a unit, and the reasoning allows nonunit Pisot seeds.

For every integer \(n\ge1\) and every \(\epsilon=\pm1\), suppose \(X^n f+\epsilon f^*\) contains a Salem number \(\tau\) among its roots, where the reversal uses the degree of \(f\).
The minimum \(R\) of \(\tau\) is then the complete noncyclotomic part of a monic integer polynomial of coefficient one-norm at most \(2L(B+1)\), with \(R\) occurring once.
In fact for \(0<s<1\), the polynomial \(X^nf+s\epsilon f^*\) has the same number of disk roots as \(X^nf\), by strict Rouché on the unit circle, since \(f\) has no circle root.
Its degree is \(n+\deg f\) and it has exactly one exterior root, counted with multiplicity.
As \(s\uparrow1\), persistence of roots in small exterior disks gives at most one exterior root with multiplicity at the endpoint.
The assumed Salem root supplies it, and all other irreducible factors are cyclotomic because the polynomial is monic with constant \(\epsilon\).
Set \(T=Cf\) as in (3), and take \(\sigma=\pm1\) such that \(C^*=\sigma C\).
The exact identity
\[
       X^nT+\epsilon\sigma T^*=C(X^nf+\epsilon f^*)
\]
proves the asserted coefficient bound for every delay, including delays shorter than \(\deg f\).

<a id="window"></a>
## Matching every conjugate in every power window

Fix \(p\ge2\) an integer and \(v>0\).
Let \(R\) be the minimum of a graph Salem number \(\tau\le B\), or of any Salem output just constructed from a graph Pisot seed \(\theta\le B\).
Put \(d=\deg R\), \(R_a=R_{[a]}\) for positive integers \(a\), and suppose \(a\log\tau<v\).
Use shortest circular distance in turns and project all conjugates radially, with both real ones at angle zero.
There is a matching of the two lists for \(R_a,R_{ap}\) such that **every** matched pair moves a distance at most \(C(B,p,v)/d\).
In particular their minimum total displacement \(W_a\) and the circle integral
\[
       H_a=\int_0^1\log\max\{|R_a(e^{2\pi it})|,|R_{ap}(e^{2\pi it})|\}\,dt
\]
are both bounded solely in terms of \(B,p,v\).
Every nonempty window of exponents with \(u<a\log\tau<v\) therefore has uniformly bounded ordinary means of \(H_a\) and of \(W_a\), including means over any nonempty retained subset.
The powers are actual irreducible minima because the Salem root is unique at the largest modulus and Galois transitivity makes the multiplicity of every powered conjugate the same.

Indeed in both classes \(S=RC_0\) with \(C_0\) monic cyclotomic and \(S\) integral of coefficient one-norm bounded in terms of \(B\).
Let \(s=s(B)\) bound its number of nonzero terms.
The [sparse sector count](Yin_C_G0879_v1.md#angular-count) bounds the difference between the number of roots of \(S\) in any half-open sector and \((\deg S)\) times the sector length in turns by \(O(s)\), using the complementary sector for the lower estimate.
The [decomposition of the full cyclotomic part of a sparse polynomial](Yin_C_G0918_v2.md#sparse-values) expresses \(C_0\) as a signed product of at most \(N_s\) rotated regular-grid polynomials, including multiplicities.
Every such grid differs from its uniform mass by at most one on any half-open arc.
Subtraction gives a bound \(D_B\) on the absolute centered arc count of the phases of \(R\).
Also \(m(S)=\log\tau>0\).
The [gap for a bounded number of terms](../audits/literature/DS17/Yin_U001.md#ds17-u001) gives \(\log\tau\ge\eta_s>0\), so every exponent under consideration has \(a<v/\eta_s\).

The preimage of a proper arc under multiplication by \(a\) is a union of \(a\) disjoint half-open arcs of total length equal to the original length.
The powered lists therefore have absolute centered counts at most \(aD_B\) and \(apD_B\).
For the \(j\)-th ordered angle \(x_j\in[0,1)\), the left and right limits of the initial-arc count at \(x_j\) show \(|d x_j-j|\le aD_B+1\) for the first list, including ties and a point at zero.
The other list obeys the bound with \(apD_B+1\).
Matching equal indices proves the individual distance estimate and its sum bound.

To bound \(H_a\), replace the roots of each of \(R_a,R_{ap}\) by their projections and let \(g_a,g_{ap}\) be the resulting circle logarithms.
Their means are zero.
The two discarded radial terms are nonnegative functions of respective integrals \(a\log\tau,ap\log\tau\) by the [radial identity](Yin_C_G0916_v1.md#projection).
Thus \(H_a\le(p+1)a\log\tau+\|g_{ap}-g_a\|_1/2\).
The mean-zero difference of the two counting primitives has supremum norm at most \(2a(1+p)D_B\) by the centered arc bounds.
The [angular Hilbert transform identity](Yin_C_G0917_v2.md#angular) expresses \(g_{ap}-g_a\) as \(\pi\) times its Hilbert transform.
The \(L^1\) norm is bounded by \(\pi\) times the \(L^2\) norm of that primitive, which proves the claim.
The hypothesis on the Pisot seeds concerns their graph origin and size, and places no restriction on their degrees or on the Salem–Boyd delays.

## Assessment history

### Decision graph-pisot-completions

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:15 |
| status | proved |
| reason | The exact graph determinant and its Pisot limit supply a bounded complete multiple and the indicated uniform matching bound on every eligible power. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complete multiple for a graph Salem number](#graph) | Complete multiple for a graph Salem number. |
| argument | [Complete multiple through the Pisot limit](#limit) | Complete multiple through the Pisot limit. |
| argument | [Pointwise angular matching and boundary integral](#window) | Pointwise angular matching and boundary integral. |
| dependency | [Determinant for the contracted graph](Yin_C_G0345_v197.md#multiple) | Determinant for the contracted graph. |
| dependency | [Graph Salem and Pisot conventions](../audits/literature/MS05b/Yin_U001.md#ms05b-u001) | Graph Salem and Pisot conventions. |
| dependency | [Sector count from sparse support](Yin_C_G0879_v1.md#angular-count) | Sector count from sparse support. |
| dependency | [Cyclotomic part of a sparse polynomial](Yin_C_G0918_v2.md#sparse-values) | Cyclotomic part of a sparse polynomial. |
| dependency | [Gap for bounded support](../audits/literature/DS17/Yin_U001.md#ds17-u001) | Gap for bounded support. |
| review | [Independent review](../audits/reviews/Yin_R_G1165_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-graph-pisot-completions)
