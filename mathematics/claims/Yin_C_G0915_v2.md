---
author: Yin
---

# Bounded cyclotomic degree and bounded central overlap force large seed measures

<a id="bounded-cofactors"></a>
## Uniform obstruction for a prescribed cofactor degree and overlap

Fix nonnegative integers \(K,W\), and take \(s\) to be the smallest power of \(3\) with \(s\ge3\) and \(s>K\).
For \(n=3^r\ge27\) put
\[
 V(X)=3-X-X^{-1},\qquad h=s(n-1),\qquad
 P_{s,n}(X)=\bigl(1+X^s+\cdots+X^{s(n-1)}\bigr)^2-3X^h V(X).
\]
These monic irreducible reciprocal unit minima have degree \(2h\), and every positive power of any one of their roots has degree \(2h\).
For all sufficiently large \(n\) they lie in the fixed logarithmic Mahler measure interval
\[
             \tfrac14\log(2+\sqrt3)<m(P_{s,n})<\log65.
\]
There is a constant \(c_{K,W}\) such that every identity
\[
       C P_{s,n}=X^L f+\epsilon f^*,\qquad
       \epsilon\in\{1,-1\},\quad L\ge1,\quad k=\deg f,\quad |k-L|\le W
                                                               \tag{1}
\]
with \(C\) a monic cyclotomic product of degree at most \(K\), including \(1\), and \(f\in\mathbb Z[X]\) satisfies
\[
                              m(f)\ge\log n-c_{K,W}.             \tag{2}
\]
Reversal means \(f^*(X)=X^kf(1/X)\).
The bound includes arbitrary coefficients in the overlap and applies whether \(f(0)\) vanishes or is nonzero.
Representations exist even when \(K=W=0\).
Indeed, if \(p_j=[X^j]P_{s,n}\), then \(p_h=n-9\) is even and positive, and \(f=p_h/2+\sum_{j=1}^{h}p_{h+j}X^j\) gives (1) with \(C=1\), \(k=L=h\), \(\epsilon=1\), and \(f(0)\ne0\).

<a id="full-powers"></a>
## Measure, irreducibility and preservation of all power degrees

Since \(s\) and \(n\) are powers of \(3\), reduction of the geometric sum modulo \(3\) gives \((X-1)^h\).
Thus \(P_{s,n}(X+1)\equiv X^{2h}\pmod3\), while \(P_{s,n}(1)=n^2-3\) has \(3\)-adic valuation one.
Eisenstein's criterion proves irreducibility.
The defining expression has reciprocal symmetry and constant term one.
Set
\[
 H_s(X,Y)=Y^2-\bigl[2+3V(X)(X^s+X^{-s}-2)\bigr]Y+1 .
\]
Then \(H_s(X,X^{sn})=(X^s-1)^2P_{s,n}(X)\), and \(\|H_s\|_1\le64\).
Consequently \(m(P_{s,n})\le\log64\).
For fixed \(s\) the [Boyd–Lawton specialization theorem](../audits/literature/Den09/Yin_U002.md#den09-u002) gives \(m(P_{s,n})\to m(H_s)\) since the shortest relation on \((1,sn)\) has maximum norm \(sn\).
On the half-circle set of angles with \(\cos(st)\le0\), one has \(V(e^{it})\ge1\) and the trace of the quadratic in \(Y\) is at most \(-4\).
Its larger root in absolute value is then at least \(2+\sqrt3\).
Jensen's formula in \(Y\) and nonnegativity of the quadratic measure give \(m(H_s)\ge\tfrac12\log(2+\sqrt3)\).

For a root \(X\) set \(w=-X\).
As \(s,n\) are odd, its equation becomes
\[
 w^{sn}+w^{-sn}=3(3+w+w^{-1})(w^s+w^{-s}+2)-2
                =16+\sum_{j}a_j(w^j+w^{-j}),
\]
with \(a_1=6,\ a_{s-1}=3,\ a_s=9,\ a_{s+1}=3\).
All four indices lie strictly between \(0\) and \(sn\).
Write \(A_j(t)=2\cosh(jt)\), \(B_j(t)=2\sinh(jt)\).
The ratio \((16+\sum_j a_jA_j(t))/A_{sn}(t)\) decreases strictly from a value greater than one at \(0\) to zero at infinity, since each \(A_j/A_{sn}\) has negative logarithmic derivative for \(t>0\).
Let \(t_0>0\) be the unique point where the ratio equals one.
If \(w=e^{t+i\phi}\), the left side of the root equation has norm one when its real and imaginary parts are divided respectively by \(A_{sn}(t)\) and \(B_{sn}(t)\).
Each \(w^j+w^{-j}\) has normalized norm at most \(A_j(t)/A_{sn}(t)\), because \(B_j(t)/A_j(t)<B_{sn}(t)/A_{sn}(t)\).
The triangle inequality now forces \(t\le t_0\) for every \(t>0\) arising from a root.
At \(t=t_0\), equality for \(j=1\) forces \(\sin\phi=0\), and alignment with the positive constant \(16\) forces \(\cos\phi=1\).
Conversely \(w=e^{t_0}\) solves the equation, and \(X=-e^{t_0}\) is a root of \(P_{s,n}\) since \(X^s\ne1\).
It is therefore the unique root of maximum modulus.
The singleton-fiber argument for [positive powers](Yin_C_G0915_v1.md#powers) proves that they all preserve degree.

<a id="overlap"></a>
## The coefficients outside the overlap

There are finitely many cyclotomic products of degree at most \(K\), since their possible orders have bounded Euler totient and there are boundedly many factors.
Suppose (2) fails and choose a sequence of representations with \(m(f)-\log n\to-\infty\).
The leading coefficient in (1) is one because \(L\ge1\), so \(m(f)\ge0\) and \(n\to\infty\).
Pass to a subsequence on which \(C=\sum_{i=0}^{c}\gamma_i X^i\) and the integer \(L-k\) are fixed.
Degree comparison gives \(L+k=2h+c\), so \(L=h+\lambda\) with a fixed integer \(\lambda=(c+L-k)/2\).
Write \(b_j=[X^j]f\), interpreting coefficients outside the degree as zero.
For \(W<j\le k\) one has the exact identity
\[
                   b_j=[X^{L+j}]CP_{s,n}.                       \tag{3}
\]
Indeed \(L+j>k\), beyond the reversal contribution.
This also covers \(L>k\), where any coefficients in the intervening gap have already vanished in the given identity.

Uniformly in their indices, the coefficients of \(P_{s,n}\) are \(O(n)\), so \(|b_j|\ll_K n\) for \(W<j\le k\).
For each fixed integer \(v\),
\[
        n^{-1}[X^{h+v}]P_{s,n}\longrightarrow {\bf1}_{s\mid v}.
\]
The squared geometric sum has this coefficient equal to \(n-|v|/s\) when \(s\mid v\) and \(n>|v|/s\), and zero when \(s\nmid v\).
The fixed central correction contributes \(O(1)\).
It follows from (3) that for each fixed \(j>W\)
\[
        b_j/n\longrightarrow
          d_j=\sum_{i=0}^{c}\gamma_i{\bf1}_{s\mid\lambda+j-i}.
\]
The \(d_j\) form a nonzero periodic sequence on this tail.
In fact \(c\le K<s\), so the indices \(i\) have distinct residues, and \(\gamma_0=\pm1\) recurs in every period.

Put \(D_n=\max(n,|b_0|,\ldots,|b_W|)\).
The coefficients of \(f/D_n\) are uniformly bounded.
After extracting a coefficientwise convergent subsequence, geometric tails give uniform convergence on compact subsets of the open unit disk to an analytic function \(F\).
Pass further so that \(D_n/n\) tends to a limit in \([1,\infty]\).
If the limit is finite, a fixed nonzero \(d_j\) for \(j>W\) gives a nonzero coefficient of \(F\).
If the limit is infinite, some index \(0\le j\le W\) attains \(|b_j|=D_n\) along a subsequence, giving a coefficient of \(F\) of modulus one.
Choose \(0<\rho<1\) with no zero of \(F\) on \(|X|=\rho\).
The logarithms of the moduli of \(f/D_n\) converge uniformly there to \(\log|F|\).
By monotonicity of the circular means of the logarithm of the modulus of an analytic polynomial,
\[
    m(f)-\log D_n\ \ge\
    \frac1{2\pi}\int_0^{2\pi}\log\bigl|f(\rho e^{it})/D_n\bigr|\,dt .
\]
The right side has a finite limit.
Since \(D_n\ge n\), this contradicts the chosen sequence and proves (2).

<a id="variable-cofactor"></a>
## A varying cyclotomic degree restores a bounded seed

For the same polynomials put
\[
 U=X^{sn}+8-6X+3X^{s-1}-9X^s+3X^{s+1}.
\]
Expansion of \(H_s(X,X^{sn})\) gives \((X^s-1)^2P_{s,n}=X^{sn}U+U^*\).
At any \(\zeta^s=1\) one has \(U(\zeta)=3(\zeta^{-1}-\zeta)\), which vanishes only for \(\zeta=1\) since \(s\) is odd.
The derivative \(U'(1)=s(n-3)-6\) is nonzero.
Any common factor of \(U,U^*\) divides \((X^s-1)^2P_{s,n}\), and \(P_{s,n}\) is irreducible of degree \(2s(n-1)>sn\).
Hence the monic gcd is \(X-1\).
With \(g=U/(X-1)\), reversal gives
\[
   \frac{(X^s-1)^2}{X-1}\,P_{s,n}=X^{sn}g-g^*,\qquad
   \gcd(g,g^*)=1,\qquad m(g)=m(U)\le\log30.
\]
Here \(g(0)=-8\), \(\deg g=sn-1\), the degree discrepancy is one, and the cofactor has degree \(2s-1\).
Thus the [auxiliary resultant bound](Yin_C_G0911_v4.md#outer-bound) applies with \(A=2\), \(k<\deg P_{s,n}\), and cofactor-to-minimum degree ratio at most \(1/(n-1)\).

The examples can also be chosen as one sequence.
At stage \(j\ge2\) use \(K=W=j\) and choose \(n_j\) large enough for the fixed positive measure interval and \(c_{j,j}\le(\log n_j)/j\), with \(n_j\to\infty\).
For every fixed \(K,W\), every (1) with these bounds along that sequence eventually satisfies \(m(f)\ge(1-1/j)\log n_j\).
The displayed completions still have \(m(g)\le\log30\) and degree discrepancy one, with cyclotomic degrees tending to infinity.
As in the [canonical-half counterexample](Yin_C_G0915_v1.md#cofactor), these bases have logarithmic measure bounded away from zero, so their positive powers in a bounded measure interval have bounded exponents.
The long-window question for bases of vanishing measure remains open.

## Assessment history

### Decision bounded-cofactors-and-overlap

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:43 |
| status | proved |
| reason | The uniform lower bound including free central coefficients, the explicit varying cofactor and the diagonal family have been checked. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cofactors and central overlap of bounded size](#bounded-cofactors) | Cofactors and central overlap of bounded size. |
| argument | [Irreducibility and degree of every power](#full-powers) | Irreducibility and degree of every power. |
| argument | [Coefficient limits and Jensen comparison](#overlap) | Coefficient limits and Jensen comparison. |
| argument | [Bounded seed after varying the cofactor degree](#variable-cofactor) | Bounded seed after varying the cofactor degree. |
| dependency | [Boyd–Lawton limit at each fixed spacing](../audits/literature/Den09/Yin_U002.md#den09-u002) | Boyd–Lawton limit at each fixed spacing. |
| dependency | [Singleton power fiber](Yin_C_G0915_v1.md#powers) | Singleton power fiber. |
| dependency | [Auxiliary resultant estimate](Yin_C_G0911_v4.md#outer-bound) | Auxiliary resultant estimate. |
| review | [Independent review](../audits/reviews/Yin_R_G1139_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-bounded-cofactors-and-overlap)
