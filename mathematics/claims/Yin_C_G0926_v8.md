---
author: Yin
---

# A determinant bound for lattice Gaussian mass and two-sided bounds for residue affinity

<a id="statement"></a>
## Gaussian mass and the volumes of sublattices

The determinant in the following comparison retains the different scales of a Gaussian in different directions.
Applied to the graded lattices of the canonical filtration, it gives a bound in which the first-order deviations from the mean slope cancel.
This yields the [affinity estimate (E)](#affinity) and a [fixed-scale test](#threshold) for the [unrestricted Mahler gap](../tasks/Yin_T_G0002_v1.md#contract).

Let \(L\) be a Euclidean lattice of rank \(n\ge1\) with real span \(V\).
Use the [sublattice volumes and canonical filtration](Yin_C_G0926_v1.md#statement), the [Gaussian mass \(\Theta_s\)](Yin_C_G0926_v5.md#gaussians) and the [least slope \(\lambda(L)\) and matrix Gaussian \(\rho_W\)](Yin_C_G0926_v5.md#slope).
All logarithms are natural.

<a id="determinant-ratio"></a>
**Definition.**
For a symmetric positive semidefinite operator \(W\) on \(V\), extend the matrix Gaussian convention to \(W=0\) by setting \(\rho_0(x)=\mathbf 1_{\{0\}}(x)\).
Define
\[
 \mathcal R_L(W)=\frac{\rho_W(L)}{\det(I_V+W)^{1/2}},
 \qquad
 \Delta(L)=\max_{J\subseteq L}\frac{1}{\operatorname{vol}J},
\]
where \(J\) ranges over sublattices of all ranks, with \(\operatorname{vol}0=1\).
For positive rank the volume is taken in the sublattice's own span.
The [fixed-rank minima](Yin_C_G0926_v1.md#filtration) exist, and there are only \(n+1\) ranks.

<a id="determinant"></a>
If \(\lambda(L)\ge\log\gamma\) for some \(\gamma>0\), then for every \(W\succeq0\),
\[
 \boxed{\displaystyle
        \rho_W(L)\le\det(I_V+\gamma^{-2}W)^{1/2}.}                 \tag{B}
\]

<a id="variational-identity"></a>
For arbitrary \(L\) the exact variational identity is
\[
 \boxed{\displaystyle
        \sup_{W\succeq0}\mathcal R_L(W)=\Delta(L).}                \tag{C}
\]
The optimization includes singular operators.
For example, on \(L=2\mathbb Z\) the value at zero is one, while (B) gives \(\mathcal R_L(w)\le\sqrt{(1+w/4)/(1+w)}<1\) for every scalar \(w>0\).

<a id="slopes"></a>
## The mean and range of the slopes

Write \(\lambda_1,\ldots,\lambda_n\) for the canonical slopes repeated according to the ranks of the graded lattices.
Let \(m=n^{-1}\log\operatorname{vol}L\) be their mean and let \(M\ge0\) bound their range.
Then for every \(s>0\),
\[
 \boxed{\displaystyle
 \frac{1}{n}\log\Theta_s(L)
 \le\frac{1}{2n}\sum_{i=1}^n\log(1+s^2e^{-2\lambda_i})
 \le\frac12\log(1+s^2e^{-2m})+\frac{M^2}{16}.}                   \tag{D}
\]

<a id="affinity"></a>
## Hellinger affinity and the mass of a congruence lattice

Take two Euclidean lattices \(L_1,L_2\) of rank \(d\ge1\) and covolume one, an integer \(q\ge2\) and an additive isomorphism \(A:L_1/qL_1\to L_2/qL_2\).
Use the [residue probabilities \(P_i\) and Hellinger affinity \(\mathcal B_A(s)\)](Yin_C_G0926_v7.md#statement) for the centered discrete Gaussians of scale \(s>0\).
Thus \(\mathcal B_A(s)=\sum_c\sqrt{P_1(c)P_2(Ac)}\), where \(c\) runs through \(L_1/qL_1\).

<a id="matched-cosets"></a>
**Definition.**
In the orthogonal sum metric put
\[
 \Gamma=\{(x,y)\in L_1\oplus L_2:\bar y=A\bar x\},
 \qquad K=q(L_1\oplus L_2).
\]
Bars denote reduction in the corresponding lattice.
The cosets of \(K\) in \(\Gamma\) are the products of the two residue classes \(c,Ac\) in the original lattices.

<a id="affinity-upper"></a>
Suppose that \(L_1,L_2\) admit [normal lattice automorphisms](Yin_C_G0926_v1.md#statement) \(X,Y\) with distinct irreducible characteristic polynomials \(Q,R\) over \(\mathbb Q\), and that \(YA=AX\) modulo \(q\).
Write \(m_1=m(Q),\ m_2=m(R)\) for the [total logarithmic Mahler measures](../tasks/Yin_T_G0002_v1.md#contract) and \(M=m_1+m_2\).
Then
\[
 \boxed{\displaystyle
      \mathcal B_A(s)^{1/d}
      \le \frac{1+2s^2/q}{s}\exp(M^2/8).}                         \tag{E}
\]

<a id="affinity-comparison"></a>
For every additive identification as above, even without the automorphisms,
\[
 \boxed{\displaystyle
 \frac{\Theta_{\sqrt2s}(\Gamma)}
      {\sqrt{\Theta_s(L_1)\Theta_s(L_2)\Theta_{\sqrt8s}(K)}}
 \le \mathcal B_A(s)
 \le \frac{\Theta_{\sqrt2s}(\Gamma)}
          {\sqrt{\Theta_s(L_1)\Theta_s(L_2)}}.}                    \tag{H}
\]
In particular (H) controls the loss in converting a lower estimate for the mass of \(\Gamma\) to one for the affinity.

<a id="optimization"></a>
## Proof of the determinant comparison

The proof modifies the optimization in [C926 v5](Yin_C_G0926_v5.md#optimization) by retaining a logarithmic determinant in the objective and the exact Gaussian mass in the density at zero.
For \(\varepsilon>0\) maximize
\[
      \log\mathcal R_L(W)-\varepsilon\operatorname{tr}W
                       \qquad(W\succeq0).
\]
The upper semicontinuity of \(\rho_W(L)\) on bounded trace sets follows from the supremum formula for \(-\pi^{-1}\log\rho_W(x)\) in that proof, including at \(W=0\).
Indeed a uniform bound \(W\preceq b I_V\) with \(b>0\) gives the summable majorant \(e^{-\pi\|x\|^2/b}\).
For \(v=\operatorname{tr}W\ge1\) one has \(\rho_W(L)\le\Theta_{\sqrt v}(L)\le v^{n/2}\Theta_1(L)\) by [duality](Yin_C_G0926_v5.md#duality).
The penalty forces the objective to tend to \(-\infty\) as \(v\to\infty\), so a maximizer exists.
If it is zero, the maximum is \(0\le\log\Delta(L)\).

Otherwise fix the maximizer \(W\), put \(E=\operatorname{im}W,\ B=L\cap E\), and work on \(E\) with \(W_E=W|_E\).
The Gaussian on \(B\) has weights proportional to \(\rho_W\).
Denote its covariance on \(E\) by \(\Sigma\).
Vary \(W_E\) in both directions along any symmetric operator \(U\) on \(E\) and keep \(W\) zero on \(E^\perp\).
The derivative of the logarithmic mass is \(\pi\operatorname{tr}(W_E^{-1}\Sigma W_E^{-1}U)\) by symmetry and differentiation of the inverse.
The derivative of the logarithmic determinant is \(\operatorname{tr}((I_E+W_E)^{-1}U)\).
On a sufficiently small interval the eigenvalues on \(E\) stay bounded above and away from zero, so polynomial multiples of summable Gaussians dominate the differentiated weights.
Stationarity gives
\[
 2\pi W_E^{-1}\Sigma W_E^{-1}
                 =(I_E+W_E)^{-1}+2\varepsilon I_E=:D.
\]
The positive definiteness of the right side implies that \(B\) spans \(E\).

On \(E\) use the density
\[
          g(x)=\frac{\rho_W(x)}{\operatorname{vol}(B)\rho_W(x+B)} .
\]
This is the construction of [LRR26, arXiv:2610.29238v2, Lemmas 3.2–3.3, p. 11, and proof of Theorem 1.1, pp. 14–15](https://arxiv.org/pdf/2610.29238v2#page=11) on the maximizing support.
The sum of its translates by \(B\) is \(1/\operatorname{vol}(B)\), so integration over a fundamental cell gives \(\int_E g=1\).
Let \(\Sigma_x\) be the covariance of the normalized weights on \(x+B\).
In the Hessian of \(-\log g\) the two constant quadratic Hessians cancel, leaving
\[
    \nabla^2(-\log g)(x)
       =4\pi^2 W_E^{-1}\Sigma_x W_E^{-1}\succeq 2\pi D .
\]
Here the [shifted covariance comparison in C926 v5](Yin_C_G0926_v5.md#duality) gives \(\Sigma_x\succeq\Sigma\) after the change of variables by \(W_E^{-1/2}\).
The evenness of \(g\) gives \(\nabla\log g(0)=0\).
Integrating along the segment from zero to \(x\) yields \(g(x)\le g(0)e^{-\pi\langle x,Dx\rangle}\).
Since \(\rho_W(B)=\rho_W(L)\), integration now gives
\[
 1\le \frac{\det(D)^{-1/2}}{\operatorname{vol}(B)\rho_W(L)}
   \le \frac{\det(I_V+W)^{1/2}}{\operatorname{vol}(B)\rho_W(L)} .
\]
The last step uses the eigenvalues of \(D\) on \(E\) and the identity on \(E^\perp\) in \(I_V+W\).
Thus the penalized maximum is at most \(\log\Delta(L)\).
For each fixed test matrix let \(\varepsilon\downarrow0\) in this bound and then take the supremum to get the upper bound in (C).

For the reverse inequality it suffices to take a primitive sublattice \(J\), since saturation can only decrease volume.
For rank \(k>0\) let \(P\) project orthogonally onto its real span.
The support of \(\rho_{uP}\) meets \(L\) exactly in \(J\), so for \(u>0\) duality gives
\[
  \mathcal R_L(uP)=
    \frac{\Theta_{\sqrt u}(J)}{(1+u)^{k/2}}
    \ge\left(\frac{u}{1+u}\right)^{k/2}\frac1{\operatorname{vol}J}.
\]
Let \(u\to\infty\) for this fixed \(J\).
The rank-zero value follows by taking \(W=0\), proving (C).
If \(\lambda(L)\ge\log\gamma\), every rank-\(k\) sublattice of \(\gamma^{-1}L\) has volume at least one.
Apply (C) to that lattice with matrix \(\gamma^{-2}W\), since \(\rho_{\gamma^{-2}W}(\gamma^{-1}L)=\rho_W(L)\).
This proves (B).

<a id="graded"></a>
## Proof of the slope bound

For a primitive sublattice \(J\subseteq L\), project perpendicular to its span and call the image \(L/J\).
Over each projected vector the parallel components form a translate of \(J\).
By orthogonality and the centered maximum of the Gaussian mass,
\[
                    \Theta_s(L)\le\Theta_s(J)\Theta_s(L/J).
\]
Iterate this on the [canonical filtration](Yin_C_G0926_v1.md#filtration).
Each graded lattice is semistable, so its least slope equals its own slope \(\lambda\).
Apply (B) to that factor with \(W=s^2 I\) and \(\gamma=e^\lambda\) to obtain the first inequality in (D).

For \(f(x)=\tfrac12\log(1+s^2e^{-2x})\), put \(z=s^2e^{-2x}\).
Then \(f''(x)=2z/(1+z)^2\le1/2\).
Average the Taylor upper bounds \(f(m)+f'(m)(\lambda_i-m)+(\lambda_i-m)^2/4\).
The linear term vanishes by the volume identity for successive quotients.
If \(b\) is the midpoint of the extreme slopes, then
\[
 \frac1n\sum_i(\lambda_i-m)^2
       =\frac1n\sum_i(\lambda_i-b)^2-(m-b)^2\le M^2/4 .
\]
This gives the second inequality in (D).

<a id="fibres"></a>
## Proof of the two-sided comparison

Write \(w(z)=\exp(-\pi\|z\|^2/(2s^2))\) on \(\Gamma\).
For \(C\in\Gamma/K\) put \(u_C=\sum_C w,\ v_C=(\sum_C w^2)^{1/2},\ b_C=\sum_C\sqrt w\).
By the product description of the cosets,
\[
 \sum_C u_C=\Theta_{\sqrt2s}(\Gamma),\qquad
 \sum_C v_C=\sqrt{\Theta_s(L_1)\Theta_s(L_2)}\,\mathcal B_A(s).
\]
The inequality \(v_C\le u_C\) proves the upper bound of (H).
Hölder's inequality applied to \(w=(\sqrt w)^{2/3}(w^2)^{1/3}\) gives \(u_C\le b_C^{2/3}v_C^{2/3}\).
Applying it again with exponents \(3,3/2\) gives
\[
        \sum_C u_C\le
          \left(\sum_C b_C^2\right)^{1/3}\left(\sum_C v_C\right)^{2/3}.
\]
Pairs of points of \(\Gamma\) in a common coset have difference \(k\in K\).
Completing the square in their two weights and using the centered maximum gives
\[
 \sum_C b_C^2
   =\sum_{k\in K}e^{-\pi\|k\|^2/(8s^2)}
                    \Theta_{\sqrt2s}(\Gamma-k/2)
   \le \Theta_{\sqrt8s}(K)\Theta_{\sqrt2s}(\Gamma).
\]
All summands are nonnegative and all displayed Gaussian masses are finite.
Cubing the Hölder bound and cancelling one positive factor \(\sum_C u_C\) proves the lower bound of (H).

<a id="gluing"></a>
## Proof of the affinity bound and the size of the loss

Under the automorphism hypotheses of [(E)](#affinity-upper), \(\Gamma\) has mean slope \(\tfrac12\log q\) and slope range at most \(M\) by the [gluing argument of C926 v7](Yin_C_G0926_v7.md#gluing).
The same argument works for every integer \(q\ge2\).
Indeed the surjection \((x,y)\mapsto\bar y-A\bar x\) gives index \(q^d\), and \(X\oplus Y\) preserves the kernel in both directions.
Distinct irreducible minima leave just the two axes as proper nonzero invariant rational spaces, each with intersection of slope \(\log q\).
Thus every proper cut has positive crossing rank in [C926 v1, (1)](Yin_C_G0926_v1.md#crossings).
Use (D) in rank \(2d\) at scale \(\sqrt2s\) to obtain
\[
        d^{-1}\log\Theta_{\sqrt2s}(\Gamma)
                       \le\log(1+2s^2/q)+M^2/8.
\]
The upper bound in (H) and \(\Theta_s(L_i)\ge s^d\) give (E).

Each \(L_i\) has mean slope zero and slope range at most \(m_i\) by [C926 v1, (2)](Yin_C_G0926_v1.md#statement).
Hence (H) and [C926 v5, (3)](Yin_C_G0926_v5.md#slope) give
\[
 0\le\frac1d\log
 \frac{\Theta_{\sqrt2s}(\Gamma)}
      {\sqrt{\Theta_s(L_1)\Theta_s(L_2)}\,\mathcal B_A(s)}
 \le\frac{\log\Theta_{\sqrt8s}(K)}{2d}
 \le\frac{2s^2}{q^2}(e^{2m_1}+e^{2m_2}).
\]
The last estimate factors the mass over the two summands and uses \(\lambda(qL_i)\ge\log q-m_i\).
For \(q=1024,\ s=16\) the final upper bound lies between \(1/1024\) and \(e^{2M}/1024\).
It tends to \(1/1024\) as \(M\to0\), with no assertion of equality for the actual loss.

<a id="threshold"></a>
## Fixed powers and a sufficient lower bound

Take the [powered orders or other admissible realizations of C926 v7](Yin_C_G0926_v7.md#powers) for a reciprocal nontorsion algebraic unit \(\alpha\) of degree \(d\) whose every positive power still has degree \(d\).
For \(\mu=m(\alpha)>0\) use powers \(512,1024\) and \(q=1024,\ s=16\).
Then \(M=1536\mu\) and (E) yields
\[
       \mathcal B_A(16)^{1/d}\le\frac3{32}e^{M^2/8}<\frac1{10}
                               \qquad(0<\mu\le1/30720).
\]
Here \(M\le1/20\), so \(e^{M^2/8}\le(1-1/3200)^{-1}<16/15\).
The upper bound tends to \(3/32\) as \(\mu\to0\).
Also
\[
     d^{-1}\log\Theta_{\sqrt{512}}(\Gamma)
                       \le\log(3/2)+1/3200<0.406.
\]
For the strict numerical inequality use the first two terms of
\(\log(3/2)=2\sum_{j\ge0}5^{-2j-1}/(2j+1)\) and bound the tail by \(2\cdot5^{-6}/(1-5^{-2})\).

It would suffice for the [unrestricted positive gap](../tasks/Yin_T_G0002_v1.md#contract) to obtain, on a subsequence of every such sequence with \(\mu\to0^+\), realizations and an intertwining identification satisfying either
\(\mathcal B_A(16)\ge10^{-d}\) or \(\log\Theta_{\sqrt{512}}(\Gamma)\ge0.406d\).
Indeed [C911 v1, factor selection and degree descent](Yin_C_G0911_v1.md#digits) supplies such a sequence if the gap fails, and each proposed lower bound contradicts its corresponding upper bound eventually.
The mass criterion uses the upper estimate on \(\Gamma\) directly.
Neither lower bound has been constructed.

<a id="scope"></a>
## Provenance and limits

Yin's research delegate developed this candidate argument on 2026-12-13 UTC for the [lattice strategy](../strategies/Yin_S_G0016.md#threshold).
Its provenance is mixed.
The determinant optimization adapts the support and density argument of [C926 v5](Yin_C_G0926_v5.md#optimization), including its use of [LRR26, Lemma 3.4 and proof of Theorem 1.1, pp. 12–15](https://arxiv.org/pdf/2610.29238v2#page=12) and the shifted covariance comparison of [RS17, arXiv:1502.04796v3, Theorem 2.1, Proposition 3.1 and Corollary 3.2, pp. 3–5](https://arxiv.org/pdf/1502.04796v3#page=3).
The needed covariance comparison is proved at the [local input](Yin_C_G0926_v5.md#duality).
The slope averaging and the lower comparison in (H) address the mass bound and the one-sided passage to affinity in [C926 v7, (12)](Yin_C_G0926_v7.md#statement).
The fixed-power calculation improves the sufficient thresholds and leaves the arithmetic source of a lower bound unresolved.

## Assessment history

### Decision determinant-and-affinity

| Field | Value |
| --- | --- |
| date | 2026-12-13T02:08 |
| status | proved |
| reason | The penalized maximizer permits the covariance argument on its own support. Duality gives the matching variational lower bound. Centered fibre estimates and slope averaging give the stated loss and strict fixed-scale thresholds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian mass](#statement) | (B)–(E), (H), the loss comparison and the two sufficient tests. |
| argument | [Optimization](#optimization) | Attainment, support, covariance and the exact supremum. |
| argument | [Graded lattices](#graded) | Semistable pieces and the quadratic error for bounded slope range. |
| argument | [Coset sums](#fibres) | Both inequalities for the affinity. |
| argument | [Gluing](#gluing) | Congruence lattice and normalized loss. |
| argument | [Fixed powers](#threshold) | Numerical bounds, quantifiers and missing lower estimates. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Canonical filtration, projection and invariant subspace constraints. |
| dependency | [C926 v5](Yin_C_G0926_v5.md#optimization) | Support, Gaussian conventions, comparison of covariances and density calculation. |
| dependency | [C926 v7](Yin_C_G0926_v7.md#statement) | Identification, normalization and realization of the two orders. |
| review | [Independent finding](../audits/reviews/Yin_R_G1605_v1.md#finding) | Whole proof at the final fixed digest, including the cited source passages. |

## Current assessment

[Selected decision](#decision-determinant-and-affinity)
