---
author: Yin
---

<a id="ope26v-u001"></a>
# OpenAI: Simultaneous all-scale adelic comparison, Newton cuts, and Witt-jet windows

This unit inspects the [14 December 2026 preprint edition](readme.md#edition) ([retained PDF](../../../literature/pdf/Ope26v.pdf)), specifically Section 1 (Theorem 1.3 and (1.1)--(1.3), printed/PDF pp. 3--5), Section 2 (Corollary 2.2, Definitions 2.3--2.4, Proposition 2.5, Definitions 2.7--2.9, Example 2.10, and Theorem 2.11, printed/PDF pp. 14--20), and Section 15.1--15.2 (Definitions 15.1--15.7, Theorem 15.5, Definition 15.10, and Proposition 15.11, printed/PDF pp. 140--147).

<a id="simultaneous-comparison"></a>
## 1. Simultaneous all-scale comparison over \(\overline{\mathbb Q}\) and first-order loss

For a number field \(K\) and a place \(v\mid v_0\) of \(K\) over a place \(v_0\) of \(\mathbb Q\), put \(n_v = [K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\), and define the archimedean Frobenius size of a nonzero tensor \(T\) over \(K\) by
\[
h_\infty(T) = \frac{1}{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}\log\|\sigma T\|_F,
\]
using natural logarithms throughout.
Write \(T;x\) for a tensor \(T\) with leg placement list \(x\) on a finite nonempty set \(S\subset\mathbb R^2\), whose convex-hull half-perimeter is \(W(S)\) (so a \(q\)-state shared diagonal \(D_S(q)\) has value \(W(S)\log q\), p. 4).

- **Theorem 1.3 (Simultaneous adelic comparison, p. 3).**
  There exist a geometric planar tensor functional \(H\) over \(\overline{\mathbb Q}\) and, for each rational prime \(p\), a Borel probability law on pairs \((v,P_1)\) consisting of a place \(v\mid p\) of \(\overline{\mathbb Q}\) (inducing marginal distribution \((n_w)_{w\mid p}\) on every number field \(K\)) and a scale-one local tensor functional \(P_1\) at \(v\).
  Setting \(P_\lambda(T;x) = \lambda P_1(T;x/\lambda)\) for \(\lambda > 0\) ((1.1), continuous in \(\lambda\)), every nonzero placed tensor \(T\) with algebraic integer entries and every \(\lambda > 0\) satisfy
  \[
  P_\lambda(T) \le H(T),
  \qquad
  \sum_p \mathbb E_{\lambda,p}\bigl[H(T)-P_\lambda(T)\bigr] \le \lambda h_\infty(T),
  \tag{1.2}
  \]
  where \(P_\lambda(T)\le H(T)\) holds pointwise across the entire support of the law at each prime simultaneously for all \(T\) and \(\lambda\).
- **Corollary 2.2 (First-order loss, p. 14).**
  For a fixed nonzero algebraic-integer placed tensor \(T\) and every pair \((v,P_1)\) in the scale-one support of Theorem 1.3, the scale loss \(L_T(\lambda) = H(T)-P_\lambda(T)\) is concave and nondecreasing on \((0,\infty)\), \(L_T(\lambda)/\lambda\) is nonincreasing, and the first-order loss
  \[
  D_T := \lim_{\lambda\downarrow 0}\frac{H(T)-P_\lambda(T)}{\lambda}\in[0,+\infty]
  \]
  is almost surely finite at each prime and satisfies \(\sum_p \mathbb E_{1,p} D_T \le h_\infty(T)\).
  *Checked deduction:* Checked directly on p. 14 from joint placement convexity of \(P_1\) (Lemma 2.1), nonnegativity \(L_T(\lambda)\ge 0\), and monotone convergence in (1.2); for a \(q\times q\) integer matrix \(T\) at unit distance, \(D_T\ge \frac{\log p}{q}(q-\operatorname{rank}(T\bmod p))\).

<a id="newton-cuts"></a>
## 2. Gauss extensions and place-dependent Newton cuts

Assign real weights \(t=(t_1,\ldots,t_d)\in\mathbb R^d\) to indeterminates \(U=(U_1,\ldots,U_d)\) and extend any valuation \(\operatorname{val}\) to \(\overline{\mathbb Q}(U)\) by the weighted Gauss valuation \(\operatorname{val}_t(\sum_e a_e U^e) = \min_e(\operatorname{val}(a_e)+t\cdot e)\) (Definition 2.3, p. 15).
- **Proposition 2.5 (Gauss extension, p. 15).**
  For \(\Pi = H\) or any finite-place local tensor functional \(P\) over \(\overline{\mathbb Q}\) at positive scale, there exists a Gauss extension \(\Pi_t\) on \(\overline{\mathbb Q}(U)\) such that for every nonzero polynomial tensor \(T\) of total degree \(\le D\) in \(d\) variables on \(S\subset\mathbb R^2\) and every \(n\ge 1\),
  \[
  \left|\Pi_t(T) - \frac{1}{n}\max_e\bigl\{\Pi([U^e]T^{\otimes n}) - t\cdot e\bigr\}\right|
  \le \frac{W(S)}{n}\log\binom{nD+d}{d}.
  \tag{2.4}
  \]
  In particular, \(\Pi_t(T)\) is jointly convex in leg placements and weights \(t\).
- **Definitions 2.7--2.9 and Theorem 2.11 (Height inequality with Newton cuts, pp. 18--19).**
  Let \(K\) be a number field, \(T(X)\ne 0\) a polynomial tensor over \(\mathcal O_K[X]\) with real variable weights \(t\) and weighted geometric value \(C = H_t(T)\), and \(B\) a finite set of places of \(K\) containing all infinite places.
  At each deformation place \(v\in B\), independently choose auxiliary variables \(U\), a polynomial tensor \(S(X,U)\) over \(K\), and a specialization vector \(d\in K^{|U|}\) with \(S(X,d)=T(X)\), together with a finite chain of states \(i\) in which a prefix of \(U\) stays formal and the remaining variables specialize to \(d\) to form \(S_i\), carrying mass \(m_i\ge 0\), added weight vector \(w_i\) (zero on evaluated coordinates), and geometric value \(C_i = H_{t+w_i}(S_i)\).
  Suppose log-radii \(\rho \ge (0,\log|d|_v) + \lambda^{-1}\sum_i m_i w_i\) ((2.8)) and \(M\in\mathbb R\) satisfy \(\|S\|_v \le e^M\) on polycircles of radii \(\exp\rho\) (for \(v\mid\infty\)) or \(\|[(X,U)^e]S\|_v \le \exp(M-\rho\cdot e)\) for all \(e\) (for finite \(v\in B\)), and define \(G_v = \lambda M + \sum_i m_i(C_i - C)\).
  Then for every \(\lambda > 0\),
  \[
  \sum_{v\notin B} n_v\,\mathbb E_v\bigl[C - P_t(T)\bigr] \le \sum_{v\in B} n_v G_v.
  \tag{2.9}
  \]
  *Proof mechanism:* In \([X^\alpha]T^{\otimes n} = \sum_\beta d^\beta [X^\alpha U^\beta]S^{\otimes n}\), each state \(i\) defines a linear *Newton cut* \(C_i + w_i\cdot(e/n) \le C - \delta\) (\(\delta > 0\), Definition 2.9); prefix ordering makes the cut groups from distinct states nested or disjoint so their union \(L_v\) retains geometric value \(\le n(C-\delta)+o(n)\), while simultaneous approximation across \(v\in B\) (Lemma 2.12, p. 19) glues the discarded sums into one \(K\)-tensor without requiring the rigid single-step split \(X = E_v + Y_v\) of [Ope26l Proposition 9.3](../Ope26l/Yin_U001.md#ope26l-u001).

<a id="witt-jet-windows"></a>
## 3. Higher-order Witt-vector jet windows and Frobenius collisions

In Section 15 (pp. 140--147), fix a prime \(p\), rescaled valuation \(v = \kappa\log p > 0\), an unramified extension of \(\mathbb Q_p\) with residue field \(\mathbb F_q\) (\(q = p^f\)) and integer ring \(\mathcal O_q\), maximum jet order \(k\ge 1\), energy bound \(E > 0\), and precision \(L > k + E/v\), and put \(Z = \mathcal O_q/p^L\mathcal O_q\) (Definition 15.1, pp. 140--141).
An interval \(D = [D_-,D_+]\) and top temperature \(t\ge a\) above floor \(a\) form an admissible rectangle \((D,t)\) on angular sector \(I\) if \(0 < D_- \le D_+ < \infty\), \(D_+/D_- \le q\), and \(D_+(t-a)\le E\), with \(\|D\| = \log(D_+/D_-)\) (Definition 15.2, p. 141).
- **Theorem 15.5 (Jet windows, pp. 141--142).**
  There exist probes \(J_j(D,t)\) (\(1\le j\le k\)) on the additive group of \(Z\) across all sectors \(I\), floors \(a\), and admissible rectangles \((D,t)\) such that:
  1. **Capacity (`(i)`):** \(T_a \le J_j(D,t) \le T_t\) and \(|J_j(D,t)|_a = j\,\omega(I)\|D\|(t-a)\), with \(J_1(D,t)\) equal to the ordinary frequency rectangle on \(Z\) (`(ii)`).
  2. **Small slabs (`(iii)`):** When \(D_+(t-a)\le v\) and \(D\) is a \(q_0\)-period (\(q_0 = p^{f_0}\), \(f_0\mid f\)), reading \(J_j(D,t)\) on a floor-tapped term in \(Z_0\subseteq Z\) is equivalent to tapping its residue class in \(Z_0/p^j Z_0\) at temperature \(t\).
  3. **Multiplication-tree propagation (`(v)`, (15.3)):** On a binary tree of multiplication gates over \(Z\) with path equilibrium-share bounds \([b_i,B_i]\) and leaf supplies \(J_{j_i}(D_i,t_i)\) covering \([b_i D_-, B_i D_+]\), the output supplies \(J_j(D,t)\) whenever \(t-a \le \sum_{i\in A\setminus S} b_i(t_i-a)\) for every subset \(S\subseteq A\) with \(\sum_{i\in S} j_i < j\).
  4. **Frobenius collisions (`(vi)`, (15.4)):** If floor-tapped \(Z\)-values \(x,y\) satisfy a residue-field Frobenius collision \(\bar y = \bar x^{p^d}\) (\(d\ge 1\)) pointwise on assignments, then supply of \(J_j(D,t)\) on \(y\) yields on \(x\) the ordinary window on \(p^{-d}D\) whose height at radius \(r/p^d\) (\(r\in D\)) is
     \[
     a + \min\left\{t-a,\ \frac{\min\{j,p^d\}\,v}{r}\right\}.
     \tag{15.4}
     \]
- **Definition 15.10 and Proposition 15.11 (Weighted Witt queries, pp. 146--147):**
  Realizes jet profiles on length-\(d\) \(p\)-typical Witt vectors \(W_d(R)\) by assigning coordinate \(i\) (\(0\le i < d\)) degree weight \(w_i = p^{i-l}\) (\(l\ge d-1\)) and measure \(\mu_{d,l} = \sum_{i=0}^{d-1}(\xi\mapsto\xi/w_i)_*\mu\), compatible with all multi-additive maps homogeneous of weighted degree \(w_i\) in each input.

<a id="audit-scope"></a>
## 4. Inspection scope and external premises

Checked on 2026-12-20 UTC for author Yin: exact statements, normalizations, and parameter quantifiers of Theorem 1.3, Corollary 2.2 (with its deduction from Theorem 1.3 and Lemma 2.1), Proposition 2.5, Definitions 2.7--2.9, Theorem 2.11, Definitions 15.1--15.7, Theorem 15.5, Definition 15.10, and Proposition 15.11 (with its coordinate-symmetry proof on pp. 146--147).
The diagonal Prokhorov existence proof of Theorem 1.3 (pp. 10--14), the simultaneous approximation proof of Theorem 2.11 (pp. 20--22), Sections 3--14 (pp. 23--139), and the full jet-capacity proof in Sections 15.3--15.9 (pp. 148--160) have not received a line-by-line proof audit here, and the manuscript has no Lean formalization (`lean/docs/385.md`).
