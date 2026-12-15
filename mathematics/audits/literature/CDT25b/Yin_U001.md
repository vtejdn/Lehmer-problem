---
author: Yin
---
# Calegari, Dimitrov and Tang: quantitative arithmetic holonomy bounds and dihedral two-branch uniformization

<a id="cdt25b-u001"></a>
## Quantitative multi-place holonomy quotient and the two-branch-point dihedral boundary

This unit inspects the [5 October 2025 arXiv v1 edition](readme.md#edition), Section 1 Theorem 1.1 (PDF pp. 1--3), Section 2 Theorem 2.1, Proposition 2.4, Theorem 2.6 and Lemma 2.9 (PDF pp. 4--8), and Section 3 Proposition 3.1, Lemma 3.2 and Propositions 3.3--3.4 (PDF pp. 9--15).

Let \(K\) be a number field with normalized places \(v\in M_K\) (\(|p|_v=p^{-[K_v:\mathbb Q_p]/[K:\mathbb Q]}\) for \(v\mid p\) and \(|x|_v=|x|_\infty^{[K_v:\mathbb R]/[K:\mathbb Q]}\) for \(v\mid\infty\)) so \(h(\beta)=\sum_{v\in M_K}\log^+|\beta|_v\).
Given analytic maps \((\varphi_v)_{v\in M_K}\) on neighborhoods of \(\overline{\mathbb D}_v\) (\(\varphi_v(z)=z\) for almost all \(v\)), a finite approximation set \(S\subset M_K\) with local targets \(\eta=(\eta_u)_{u\in S}\in\prod_{u\in S}K_u\) and convergence radii \(\rho_u\in(0,1]\), and \(m=\sum_{\nu=0}^\mu m_\nu\) \(K(\eta,x)\)-linearly independent holonomic series \(g_{\nu,i}(x)=\sum_{j=0}^\nu \eta^j A_{j}(x)\) whose pullback \(\varphi_u^* g_{\nu,i}\) is meromorphic on \(\mathbb D_u\) while each \(\varphi_u^* A_j\) converges on \(|z|_u<\rho_u\) (and \(\varphi_v^* A_j\) is meromorphic on \(\mathbb D_v\) for \(v\notin S\)) with denominator-capping array \(b\) of penalty \(\tau(b)\ge 0\), Theorem 2.6 (proof via Bost--Charles slopes checked on PDF pp. 6--9) establishes an effective threshold \(C>0\) such that every \(\beta\in K\) with \(h(\beta)>C\) satisfies \(\max_{u\in S}\bigl(|\eta_u-\beta|_u H(\beta)^{\kappa_u}\bigr)\ge 1\) whenever \((\kappa_u)_{u\in S}\in\mathbb R_{>0}^S\) satisfies inequality (2.6):
\[
m > \frac{\sum_{v\mid\infty}\iint_{\mathbb T_v^2}\log|\varphi_v(z)-\varphi_v(w)|\,d\mu_{\mathrm{Haar}}+\sum_{v\nmid\infty}\sup_{z\in\mathbb T_v}\log|\varphi_v(z)|_v}{\sum_{v\in M_K}\log|\varphi'_v(0)|_v-\tau(b)-\sum_{u\in S}\log\rho_u^{-1}+\bigl(\sum_{u\in S}\kappa_u-\sum_{\nu=0}^\mu\nu m_\nu/m\bigr)^2/\bigl(\sum_{u\in S}\kappa_u^2/\log\rho_u^{-1}\bigr)}.
\]

In Section 3, Proposition 3.1 and Lemma 3.2 apply Theorem 2.6 to the diagonal Gauss--Jacobi Hermite--Padé generating functions \(A_\nu(x,y),B_\nu(x,y)\in\mathbb Z[[y,x y/r^2]]\) (\(\nu=1/r\)), which are algebraic of dihedral monodromy \((2,2,r)\) on \(\mathbb P^1\setminus\{\alpha,\beta,\infty\}\) with only **two** finite singularities \(\alpha,\beta=((1\mp\sqrt{1-x})/x)^2\) of local monodromy order \(2\).
Crucially, because \(H=B_\nu-(1-x)^\nu A_\nu\) overconverges across \(\alpha\) and the remaining finite monodromy around \(\beta\) has order \(2\), iterated quadratic pullbacks resolving \(\beta\) produce an explicit entire uniformization \(\varphi_{\alpha,\beta}:\mathbb C\to\mathbb C\) of growth order \(1/2\) (equation (3.5)), yielding effective sub-Liouville root-approximation bounds (Propositions 3.3--3.4) and a new proof of Baker--Yu's effective \(\mathbb G_m\) theorem (Theorem 1.1).

Applicability boundary for Lehmer's problem and `S9`:
1. Just as in [CDT24-U001](../CDT24/Yin_U001.md#zero-denominator-threshold), when the input series already lie in \(\mathbb Z[[x]]\) (\(b=0\), \(\tau(b)=0\)), extra \(2\)-adic divisibility of coefficients supplies no negative \(\tau(b)\) credit in (2.6); non-archimedean input enters solely through the \(v\)-adic meromorphy radius \(\sup_{\mathbb T_v}\log|\varphi_v|_v-\log|\varphi'_v(0)|_v\).
2. Lemma 3.2's order-\(1/2\) entire resolution \(\varphi_{\alpha,\beta}\) depends essentially on having at most two finite branch points of order \(2\) in \(\mathbb P^1\setminus\{\alpha,\beta,\infty\}\).
   For a degree-\(d\) reciprocal integer polynomial \(P\in\mathbb Z[z]\) as \(d\to\infty\), the quadratic radical \(\sqrt{P(z)}\) (and the `S9` dyadic series \(r=(P_{[4]}-P_{[2]})/(4P_{[2]})\)) ramifies at \(d\) distinct finite roots clustered near \(|z|=1\), where any single-valued analytic uniformization is constrained by the slit logarithmic-capacity floor \(\log\operatorname{cap}(K)\ge m(P)^2/\log d\) ([C855v6](../../../claims/Yin_C_G0855_v6.md#statement)) rather than a fixed two-puncture order-\(1/2\) entire map.

Inspection scope (2026-12-15, for author Yin): direct reading of Theorem 1.1, Theorem 2.1, Proposition 2.4, Proposition 3.1, Lemma 3.2 and Propositions 3.3--3.4, and direct proof check of Theorem 2.6 and Lemma 2.9 conditional on Bost--Charles slope and Chudnovsky--Osgood bad-approximability inputs from `CDT24` (PDF pp. 1--15).
