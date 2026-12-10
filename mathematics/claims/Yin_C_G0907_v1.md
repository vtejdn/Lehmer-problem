---
author: Yin
---

# A norm bound for angular distance to roots of unity and cyclic power matchings

## Inputs

The finite bounds use the integer norm of a nonzero algebraic integer and elementary inequalities.

[Bilu's equidistribution theorem for strict sequences (Theorem 1.1)](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) gives the limiting angular mean for the powered points.

[Northcott finiteness in coefficient form](Yin_C_G0852_v1.md#fixed-function-own-degree-divergence) gives divergence of their degrees.

<a id="powered-orbit-norm-bound"></a>
## An angular norm bound

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\), with conjugates \(\alpha_i=\exp(y_i+\mathrm i\theta_i)\), indexed by the embeddings of \(\mathbb Q(\alpha)\) in \(\mathbb C\).
The logarithmic Mahler measure is \(m=\sum_i\max(y_i,0)\), and \(h(\alpha)=m/d\) is the absolute logarithmic Weil height.
Angles belong to \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\), with arc distance \(\delta(s,t)=\min_{k\in\mathbb Z}|s-t+2\pi k|\) measured in radians.
For an integer \(N\ge1\), put

\[
  a_N=Nm/d,\qquad
  F_N=\frac1d\sum_i\delta(N\theta_i,0),\qquad
  C_N=\frac1d\sum_i|1-e^{\mathrm iN\theta_i}|,\qquad
  \varphi=(1+\sqrt5)/2.
\]

Then

\[
  a_N+\operatorname{arsinh}(C_N/2)\ \ge\ \log\varphi,\qquad
  C_N\ \le\ 2\sin(F_N/2).                                      \tag{1}
\]

To prove the first inequality, write \(c_i=|1-e^{\mathrm iN\theta_i}|\), \(u_i=N|y_i|/2\), and \(v_i=\operatorname{arsinh}(c_i/2)\).
The unit norm gives \(\sum_i y_i=0\), so \(d^{-1}\sum_i u_i=a_N\).
For each conjugate, the polar-coordinate identity and the addition formula for \(\sinh\) give

\[
  \frac{|1-\alpha_i^N|}{|\alpha_i|^{N/2}}
    =2\sqrt{\sinh^2u_i+\sinh^2v_i}
    \ \le\ 2\sinh(u_i+v_i).
\]

Indeed, \(\sinh(u+v)\ge\sinh u+\sinh v\) for \(u,v\ge0\).
Each \(u_i+v_i\) is positive because \(\alpha^N\ne1\).
The product of the left sides is \(|\operatorname{Norm}_{\mathbb Q(\alpha)/\mathbb Q}(1-\alpha^N)|\ge1\), even if \(\alpha^N\) has smaller degree than \(\alpha\).
The function \(t\mapsto\log(2\sinh t)\) is increasing and concave on \(t>0\), so taking logarithms, averaging and applying Jensen gives

\[
  0\le\frac1d\sum_i\log(2\sinh(u_i+v_i))
     \le\log\!\left(2\sinh\!\left(a_N+\frac1d\sum_i v_i\right)\right).
\]

Thus \(a_N+d^{-1}\sum_i v_i\ge\operatorname{arsinh}(1/2)=\log\varphi\).
Concavity of \(\operatorname{arsinh}\) on \([0,\infty)\) gives \(d^{-1}\sum_i v_i\le\operatorname{arsinh}(C_N/2)\).
For the second inequality in (1), apply Jensen to \(\sin(t/2)\) on \([0,\pi]\), using \(c_i=2\sin(\delta(N\theta_i,0)/2)\).

For either root of \(X^2-3X+1\) and \(N=1\), the two conjugates are \(\varphi^2,\varphi^{-2}\), \(m=2\log\varphi\), and \(C_N=F_N=0\).
Both inequalities in (1) are equalities.
More generally, \(C_N=0\) gives the totally positive unit bound \(h(\alpha^N)\ge\log\varphi\).
This endpoint also follows by applying the [classical totally real bound](../audits/literature/Smy08/Yin_U002.md#smy08-restricted-height-gap) to a square root of the totally positive unit.

There is a direct transport interpretation of \(F_N\).
Let \(\mu=d^{-1}\sum_i\delta_{\theta_i}\) be the angular orbit measure, and let \(G_N=(2\pi/N)\mathbb Z/(2\pi\mathbb Z)\) be the set of angles of the \(N\)-th roots of unity.
For the Wasserstein distance \(W_1\) with cost \(\delta\), defined as the minimum mean arc distance over couplings of the two measures,

\[
   \inf_{\nu:\,\nu(G_N)=1}W_1(\mu,\nu)=F_N/N,                 \tag{2}
\]

where \(\nu\) ranges over probability measures on \(\mathbb T\).
Indeed, the distance from \(\theta_i\) to \(G_N\) is \(\delta(N\theta_i,0)/N\), and sending each atom to a nearest grid point attains the lower bound.
The mass assigned to each grid point in (2) is free.

<a id="cyclic-power-matchings"></a>
## Angular error around a power cycle

Let \(p\ge2\) and \(L\ge1\) be integers, and let \(\sigma\) be a permutation of the \(d\) embeddings satisfying \(\sigma^L=\mathrm{id}\).
Set \(N=p^L-1\), \(e_i=\delta(p\theta_i,\theta_{\sigma(i)})\), \(\bar e=d^{-1}\sum_i e_i\), and \(b=N\bar e/(p-1)\).
Multiplication by \(p\) is \(p\)-Lipschitz on \(\mathbb T\), so the triangle inequality, iterated \(L\) times, gives

\[
 \delta(N\theta_i,0)=\delta(p^L\theta_i,\theta_{\sigma^L(i)})
 \ \le\ \sum_{j=0}^{L-1}p^{L-1-j}e_{\sigma^j(i)}.
\]

Each \(\sigma^j\) preserves the uniform measure on the indices, hence \(F_N\le b\).
Since \(F_N\le\pi\), (1) yields the explicit estimate, with \([x]_+=\max(x,0)\),

\[
  m\ \ge\ \frac dN
  \left[\log\varphi-
     \operatorname{arsinh}\!\left(\sin\frac{\min\{\pi,b\}}2\right)
  \right]_+.                                                    \tag{3}
\]

The right side is strictly positive exactly when \(b<\pi/3\).
In particular, if \(N\le Ad\) and \(b\le b_0<\pi/3\) for fixed \(A>0\) and \(b_0\ge0\), then \(m\ge A^{-1}[\log\varphi-\operatorname{arsinh}(\sin(b_0/2))]>0\).
For the quadratic example above, taking \(p=2\), \(L=1\), and \(\sigma=\mathrm{id}\) gives \(N=1\), \(b=0\), and equality in (3).
The hypotheses require a permutation whose cycle lengths all divide the same \(L\), with both \(p^L-1\) and the scaled mean angular error satisfying the stated bounds.
They give a conditional gap and leave the existence of such a matching for a prescribed orbit open.

<a id="small-powered-points"></a>
## Mean angular distance for small powered points

For any sequence of nontorsion algebraic units \(\alpha_j\) and integers \(N_j\ge1\), write \(d_j=\deg\alpha_j\) and \(m_j=\log M(\alpha_j)\).
If \(a_j=N_jm_j/d_j\to0\), put \(\beta_j=\alpha_j^{N_j}\), so \(h(\beta_j)=a_j\).
The degrees of \(\beta_j\) tend to infinity by Northcott finiteness, since a finite set of nontorsion units has a strictly positive minimum height.
Indeed, a unit of height zero would have all its powers of height zero and bounded degree, hence two equal powers by the same finiteness argument.
Every proper algebraic subgroup of \(\mathbb G_m\) consists of torsion points, so the sequence \(\beta_j\) is strict.
By [Bilu's Theorem 1.1](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures), its conjugate orbit measures converge weakly to Haar probability on the unit circle.
The \(d_j\) embeddings of \(\mathbb Q(\alpha_j)\) count each conjugate of \(\beta_j\) equally often, so \(F_{N_j}\) is the orbit mean of the bounded continuous function \(z\mapsto\arccos(\operatorname{Re}z/|z|)\) on \(\mathbb C^\times\).
Its Haar mean is \((2\pi)^{-1}\int_{-\pi}^{\pi}|t|\,dt=\pi/2\), giving \(F_{N_j}\to\pi/2\).
In particular, for any sequence of matchings as above, allowing \(p_j,L_j,\sigma_j\) to vary and taking \(N_j=p_j^{L_j}-1\),

\[
   \liminf_{j\to\infty}\frac{N_j}{p_j-1}\bar e_j\ \ge\ \pi/2
   \qquad\text{if }N_jm_j/d_j\longrightarrow0.                 \tag{4}
\]

Consequently, fixing \(A>0\) and \(0\le b_0<\pi/2\) gives a positive lower bound for \(m\) on the family admitting matchings with \(N\le Ad\) and \(b\le b_0\).
Otherwise a sequence with \(m_j\to0\) in that family would have \(a_j\le A m_j\to0\), contradicting (4).
This last argument supplies no numerical value for the lower bound.

## Assessment history

### Decision angular-transport

| Field | Value |
| --- | --- |
| date | 2026-12-10T07:35 |
| status | proved |
| reason | The angular norm estimate gives an explicit conditional gap, and equidistribution yields the larger qualitative range under the stated matching hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Norm inequality](#powered-orbit-norm-bound) | Mean angular distance, integer norm and equality. |
| argument | [Angular norm](#powered-orbit-norm-bound) | Concavity and the nearest-grid transport identity. |
| argument | [Cyclic matching](#cyclic-power-matchings) | Finite period and mean angular error. |
| argument | [Small powered points](#small-powered-points) | Limiting folded angle and qualitative gap. |
| dependency | [Equidistribution](../audits/literature/Bil97/Yin_U001.md#bil97-u001) | Orbit measures of strict small points. |
| dependency | [Northcott finiteness](Yin_C_G0852_v1.md#fixed-function-own-degree-divergence) | Finiteness at bounded degree and height. |
| review | [Independent examination](../audits/reviews/Yin_R_G1120_v1.md#finding) | Statements and arguments at the linked scopes. |

## Current assessment

[Selected decision](#decision-angular-transport)
