---
author: Yin
---

# Cyclotomic resultants for almost all exponents in short intervals, including toral zero curves

<a id="intervals"></a>
## Resultants of a fixed polynomial on a moving interval of exponents

Fix a nonzero integral Laurent polynomial \(F(X,Y)\) and denote its logarithmic Mahler measure on \(\mathbb T^2\) by \(m(F)\).
For \(m,n\ge1\) set
\[
 B_m(n)=\frac{1}{m}\sum_{\substack{\operatorname{ord}x=m\\F(x,x^n)\ne0}}\log|F(x,x^n)|,\qquad
 U_M(n)=\frac1M\sum_{1\le m\le M}B_m(n).
\]
At each order the entire primitive orbit vanishes together or has a nonzero integral norm, since its values are algebraic integers conjugate over \(\mathbb Q\).
Thus \(B_m(n)\ge0\), with zero assigned to a vanishing orbit.
At every other order \(m B_m(n)\) is the logarithm of the absolute resultant with \(\Phi_m\) after clearing a Laurent monomial.

Fix a positive constant \(c\) and a positive integer \(q\).
For \(M\to\infty\), let \(I=\{n_0+qj:0\le j<H\}\) be any progression of positive integers with \(H\ge c M\).
Then, uniformly in its starting point and length,
\[
       \frac1H\sum_{n\in I}\left|U_M(n)-\frac{m(F)}{\zeta(2)}\right|
                         \ \longrightarrow\ 0.                         \tag{1}
\]
In particular for any fixed positive error the exceptional proportion tends to zero even on intervals of length comparable to the order cutoff.
A real curve of torus zeros is allowed, as are exact torsion zeros.
For example \(Y+Y^{-1}-2(X+X^{-1})-3\) vanishes on a real curve and has positive measure.
After multiplying by \(Y\) it is monic quadratic in \(Y\) with constant term one, so its fiber measure is everywhere nonnegative and is positive on an open arc in \(X\) about one.

<a id="averaging"></a>
## Continuous functions and the logarithmic singularity

Write \(\nu_{n,M}\) for the [weighted primitive-orbit measure](Yin_C_G0147_v7.md#sampling) assigning mass \(1/(Mm)\) to each \((x,x^n)\) of order \(m\le M\) in the first coordinate.
Its mass tends to \(1/\zeta(2)\).
For a nontrivial character \(x^a y^b\), the absolute integral is at most \(2D_M(a+bn)/M\) by the Ramanujan sum formula there, where \(D_M(t)\) counts the positive divisors of \(t\) up to \(M\), counting every \(m\le M\) when \(t=0\).
If \(b=0\) this bound tends to zero.
For \(b\ne0\), the proportion in \(I\) with \(m\mid a+bn\) is at most \(\gcd(bq,m)/m+1/H\), since the congruence in \(j\) is either empty or a single residue class modulo \(m/\gcd(bq,m)\).
Hence the mean of the absolute character integral is \(O_{b,q}(\log(2M)/M+1/H)\).
Finite trigonometric approximation, with the uniform mass bound, gives convergence in mean absolute deviation for any fixed continuous test function, uniformly in \(I\).

Put \(g=\log|F|\) at nonzero values and \(g=0\) at zeros, and put \(f_T=\log\max(|F|,e^{-T})\) for \(T>0\).
Let \(E_T=|g-f_T|\).
The [cubical convergence theorem of Dimitrov](../audits/literature/Dim16/Yin_U002.md#dim16-u002) gives
\[
  \lim_{m\to\infty}m^{-2}\sum_{x^m=y^m=1} g(x,y)=m(F).
\]
This uses the full grid with exact zeros omitted in the numerator.
The proportion of exact zeros tends to zero: after clearing monomials, there are boundedly many \(x\) at which every coefficient in \(Y\) vanishes, and at the other \(x\) there are at most \(\deg_Y F\) roots in \(Y\).
The grid averages of the continuous \(f_T\) tend to its Haar integral.
Since \(E_T=f_T-g\) off the zero locus and \(E_T=f_T-g+2T\) on it, the grid averages of \(E_T\) therefore tend to \(\int f_T-m(F)\).
This nonnegative difference tends to zero as \(T\to\infty\) by logarithmic integrability.

For a primitive \(m\)-th root \(x\), each \(y\in\mu_m\) occurs as \(x^n\) for at most \(\gcd(q,m)H/m+1\) of the indices in \(I\).
By positivity,
\[
 \frac1H\sum_{n\in I}\int E_T\,d\nu_{n,M}
 \ \le\ \left(q+\frac MH\right)\frac1M
           \sum_{m\le M}\frac1{m^2}\sum_{x^m=y^m=1} E_T(x,y).        \tag{2}
\]
Thus the limsup of the left side is at most \((q+1/c)(\int f_T-m(F))\).
Combining this estimate with the continuous mean absolute deviation for \(f_T\), and then letting \(T\to\infty\), proves (1).
The cubical theorem enters only the bound for the average error in (2).
It supplies no convergence assertion on an individual cyclic orbit.

<a id="factors"></a>
## Which factors retain the arithmetic lower bound

Suppose \(F(z,z^n)\), after clearing a monomial, has the factorization \(C_n P_n\), with \(C_n\) drawn from a fixed finite set of monic products of cyclotomic polynomials and \(P_n\) a monic irreducible nontorsion unit polynomial.
We allow this factorization only on a subset of exponents.
At every conductor at which \(C_n\) vanishes, the contribution to \(U_M(n)\) is zero and the contribution from \(P_n\) is nonnegative.
At the other conductors the log resultant is additive.
Consequently
\[
 \frac1M\sum_{m\le M}\frac{\log|\operatorname{Res}(P_n,\Phi_m)|}{m}
          \ \ge\ U_M(n)-o(1)
\]
uniformly on the factorized subset.
Indeed the total positive contribution of each possible \(C_n\), divided by \(M\), tends to zero by (1) applied to the fixed polynomial \(C(X)\) independent of \(Y\), for which every \(U_M(n)\) is identical and \(m(C)=0\).
A sign or Laurent monomial has no effect on these inequalities.

In particular take \(M\asymp\sqrt{N\log(2N)}\) and an interval in \([N,2N]\) with at least \(cM\) terms, along a fixed progression.
If \(m(F)>0\), all but \(o(H)\) indices in that interval have \(U_M(n)\ge m(F)/(2\zeta(2))\).
When the factorization holds and \(\deg P_n\asymp N\) with fixed comparison constants, these good indices have a positive lower bound for \(m(P_n)\) independent of \(N\).
To see this use \(S_1(M)\gg M\) for \(P_n\) and the [finite harmonic upper bound](Yin_C_G0147_v6.md#harmonic) with \(K=\lceil A M\rceil\).
For a sufficiently large fixed \(A\ge2\) its first term is less than half the lower bound, because \((\deg P_n)\log K\ll M^2\).
The second term then forces the claimed positive gap.
The exceptional count is relative to all exponents in the interval.
A sparse prescribed subsequence or a family of changing Laurent polynomials requires additional control.

## Assessment history

### Decision short-interval-residue-averaging

| Field | Value |
| --- | --- |
| date | 2026-12-10T18:40 |
| status | proved |
| reason | For every fixed integral Laurent polynomial the zero-omitted resultant sums converge in mean absolute deviation on the stated progressions, including toral zero curves, with the factorwise conclusion under the finite cyclotomic cofactor hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Short progressions](#intervals) | Short progressions. |
| argument | [Continuous and singular averaging](#averaging) | Continuous and singular averaging. |
| argument | [Retained arithmetic factor](#factors) | Retained arithmetic factor. |
| dependency | [Weighted primitive measure](Yin_C_G0147_v7.md#sampling) | Weighted primitive measure. |
| dependency | [Harmonic inequality](Yin_C_G0147_v6.md#harmonic) | Harmonic inequality. |
| dependency | [Cubical torsion theorem](../audits/literature/Dim16/Yin_U002.md#dim16-u002) | Cubical torsion theorem. |
| review | [Independent review of the short-interval estimates](../audits/reviews/Yin_R_G1258_v1.md#finding) | Independent review of the short-interval estimates. |

## Current assessment

[Selected decision](#decision-short-interval-residue-averaging)
