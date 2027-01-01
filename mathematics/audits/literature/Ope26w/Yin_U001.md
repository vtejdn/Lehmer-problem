---
author: Yin
---

<a id="ope26w-u001"></a>
# OpenAI: Degree-free and discriminant-free spectral height inequalities on \(\mathbb P^1\)

This unit inspects the [14 December 2026 preprint edition](readme.md#edition) ([retained PDF](../../../literature/pdf/Ope26w.pdf)), covering Section 1 (Theorem 1.1, printed/PDF pp. 1--6), Section 2 (Lemma 2.2, Example 2.3, Lemma 2.4, and Theorem 2.1, printed/PDF pp. 7--13), Section 3 (Theorem 3.1, Theorem 3.3, Proposition 3.4, and Corollary 3.5, printed/PDF pp. 14--21), and Section 10 (Definition 10.1, Theorems 10.2, 10.5, and 10.9, Proposition 10.6, and Corollaries 10.7 and 10.10, printed/PDF pp. 194--204), together with the local ramified-Witt definitions imported from [Ope26x](../Ope26x/readme.md#overview) (Section 2, printed/PDF pp. 7--12).

<a id="layers-and-theorem-2-1"></a>
## 1. Fontaine \(A_{\mathrm{inf}}\) layer pivots and the absolute spectral height inequality

Let \(E/\mathbb Q\) be finite Galois of degree \(e\).
For each finite place \(v\mid p\) of \(E\), write \(n_v = [E_v:\mathbb Q_p]/e\) and \(\nu_v = -\log|\cdot|_v\) with \(\nu_v(p) = \log p\) (natural logarithms throughout).
For \(L\in\mathrm{SL}_2(\mathbb R)\) and a nonzero row \(x = (x_1,x_2)\in E^2\), define the absolute projective Euclidean height (p. 7)
\[
h(x) = h([x]) = \frac{1}{e}\sum_{\tau:E\hookrightarrow\mathbb C}\log\|\tau(x)L\|_2 - \sum_v n_v\min_i\nu_v(x_i),
\]
so for \(L = I_2\) and \(x = (1,t)\) one recovers \(h_2(t) = \frac{1}{2e}\sum_\tau\log(1+|\tau t|^2) + \sum_v n_v\max\{0,-\nu_v(t)\}\) (p. 1).

At each finite place \(v\mid p\), fix an embedding \(E\hookrightarrow\mathbb C_p\) inducing \(v\), a rational flag basis \(\alpha_v,\beta_v\in\mathbb Z^2\) forming the rows of a matrix in \(\mathrm{GL}_2(\mathbb Z)\), and a target weight \(w_v\ge 0\) (finitely supported across \(v\)).
In Fontaine's period ring \(A = A_{\mathrm{inf}} = W(\mathcal O_{\mathbb C_p^\flat})\) with Frobenius \(\varphi\), surjective evaluation \(\theta:A\to\mathcal O_{\mathbb C_p}\), Teichmüller lift \(\langle t\rangle\), and kernel generators \(\xi_s = \varphi^{-s}(p-\langle p\rangle)\) of \(\theta_s = \theta\varphi^s\) (\(s\in\mathbb Z\)), let \(H_{s,b} = A[1/p]/(\xi_s^b)\) (\(b\ge 1\)), into which \(\overline{\mathbb Q}_p\subset\mathbb C_p\) lifts uniquely as a \(\mathbb Q_p\)-algebra by Hensel's lemma (pp. 8, 10).
For compactly supported step profiles of integer orders \(a(u)\ge 0\) and marks \(P(u)\in\mathbb P^1(E)\) on \((0,\infty)\), write \(dB(u) = du/u\) and \(dR(u) = du/u^2\).
At each base frequency \(u\in[1,p)\), form the shifted column lattice \(y\in\operatorname{Frac}(A)^2\) with \(\alpha_v y\in T_{u w_v/2}A\) and \(\beta_v y\in T_{-u w_v/2}A\) ((2.1)), lift a \(v\)-primitive row \(\lambda_s\in E^2\) of \(P(p^s u)\) to \(H_{s,a_s}\) at each active slot \(s\in\mathbb Z\) (\(a_s = a(p^s u) > 0\)), and read successive layer pivots \(m_{s,j}(u)\) (\(0\le j < a_s\)) as the minimum valuation of \(\theta_s(\lambda_s y/\xi_s^j)\) on the intersection of all preceding layer kernels (independent of admissible slot interleaving by Lemma 2.2, p. 10).
Define the local gain ((2.2), p. 8)
\[
D_v^0 = \int_{[1,p)}\sum_s p^{-s}\sum_{0\le j < a_s} m_{s,j}(u)\,dR(u),
\qquad
C_p^0(a) = (\log p)\sum_{k\ge 1}\int_0^\infty a(z)a(z/p^k)\,dR(z),
\qquad
G_v = D_v^0 - \frac{1}{2}C_p^0(a).
\]
- **Lemma 2.4 (Isolated layers, p. 12).**
  For an isolated slot \(z = p^s u\) where \(P(z) = [\alpha_v + t\beta_v]\) with \(\nu_v(t)\ge c\ge 0\), first-order lift derivative \(\partial t = \theta((\tilde t - \langle t\rangle)/\xi)\) satisfying \(\nu_v(\partial t)\ge d\), and \(d\le c\), putting \(x = z w_v\) gives exact isolated \(dR(z)\)-densities \(I_1(x) = \min\{x/2, c - x/2\}\) at order \(a=1\) and \(I_2(x) = \min\{x, d, 2c - x\}\) at order \(a=2\) (when \(c=\nu_v(t)\) and \(d=\min\{c,\nu_v(\partial t)\}\)).
  *Checked proof:* Verified directly on pp. 12--13; in particular, at an unramified place where \(t = p^m u_0\) (\(u_0\in\mathcal O_{E_v}^\times\), \(m\ge 1\)), \(d = (m-1)\log p\) if \(p\nmid m\) and \(m\log p\) if \(p\mid m\), so **simple unramified zeros (\(m=1\)) yield \(d=0\) in layer \(2\)** while ramified places can force \(d < 0\) (bounded below by \(-\delta_v = -\nu_v(\mathcal D_{E_v/\mathbb Q_p})\) for integral \(t\) by [Ope26x](../Ope26x/readme.md#overview) Lemma 2.7, (2.2)).
- **Theorem 2.1 (Absolute spectral height inequality, p. 9).**
  Assume *half-mass stability*: distributing \(a(u)\,dR(u)\) equally across the Galois conjugates of \(P(u)\) and adding mass \(n_v w_v\) on \([\alpha_v]\), every line in \(\mathbb P^1(E)\) carries at most \(\frac{1}{2}(\sum_v n_v w_v + R(a))\).
  Partitioning \(\operatorname{supp} a\) into constant-data intervals \(I\) with ratio \(T_I = \sup I/\inf I\), \(H(T) = (T\log T - (T-1)\log(T-1))/(T-1)\), \(\Gamma_0 = \gamma + \log(2\pi)\), \(\epsilon_{IJ} = +1\) if \(P_I = P_J\) and \(-1\) otherwise, and reflection sign \(\eta(u,u') = -1\) if \(P(u') = c P(u)\) for every complex conjugation \(c\) on \(E\) and \(+1\) otherwise, set ((2.3)--(2.4), p. 9)
  \[
  C_P(a) = \frac{1}{2}\sum_I a_I^2 R(I)\bigl(H(T_I)-\Gamma_0\bigr) - \frac{1}{2}\sum_{\{I,J\}}\epsilon_{IJ} a_I a_J\int_{I\times J}\frac{dB\,dB'}{|u-u'|},
  \qquad
  D_P(a) = \frac{1}{4}\iint \frac{\eta(u,u')a(u)a(u')}{u+u'}\,dB\,dB'.
  \]
  Then, with no error depending on \([E:\mathbb Q]\) or \(\operatorname{disc} E\),
  \[
  \sum_v n_v\bigl(G_v - w_v h(\alpha_v)\bigr) \le \int a(u) h(P(u))\,dR(u) + \frac{1}{2}\bigl(C_P(a) + D_P(a)\bigr).
  \]

<a id="unrestricted-weights-and-opening"></a>
## 2. Optimal metrics, unrestricted weights, and two-layer coordinate bounds

- **Theorem 3.1 (Optimal archimedean metric, p. 15).**
  For a conjugation-invariant weighted list of nonzero rows \(z_i\in\mathbb C^2\) of total mass \(M > 0\) with normalized masses \(p_i = m_i/M\), \(\inf_{L\in\mathrm{SL}_2(\mathbb R)}\sum_i m_i\log\|z_i L\|_2\) is finite if and only if no line exceeds mass \(M/2\), in which case it equals Barthe's rank-one Brascamp--Lieb maximum \(\frac{M}{4}\max_q\sum_{ij} q_{ij}\log(4 p_i p_j|\det(z_i,z_j)|^2/q_{ij})\) over symmetric edge weights \(\sum_j q_{ij} = 2p_i\) ((3.1)--(3.2)).
- **Theorem 3.3 (Unrestricted weights for nonrational marks, p. 18).**
  If every mark \(P(u)\) is **nonrational** (\(P(u)\notin\mathbb P^1(\mathbb Q)\)), then half-mass stability is unnecessary: for arbitrary finitely supported weights \(w_v\ge 0\) and every \(L\in\mathrm{SL}_2(\mathbb R)\),
  \[
  \sum_v n_v G_v \le \int a(u) h_L(P(u))\,dR(u) + \frac{1}{2}\bigl(C_P(a)+D_P(a)\bigr) + \sum_v n_v w_v\max\bigl\{h_L(\alpha_v), -\tfrac{1}{2}B(a)\bigr\}.
  \tag{3.8}
  \]
  *Checked deduction:* Verified directly on p. 18 from Theorem 2.1 and Weil positivity \(C^0 - B R \le A_{\mathrm{real}}(a) \le C_P(a)+D_P(a)\) ((3.10)).
- **Corollary 3.5 and Theorem 1.1 (One-interval two-layer bounds, pp. 1, 19--21).**
  Specializing Theorem 3.3 to a single nonrational point \(x\in\overline{\mathbb Q}\setminus\mathbb Q\) with \(P=[1:x]\), \(L=I_2\), \(a=2\) on \([1,T)\), \(c_v = |\nu_v(x)|\), and \(d_v = \min\{c_v, \nu_v(\partial t_v)\}\) (\(t_v = x\) if \(\nu_v(x)\ge 0\) and \(1/x\) otherwise) yields for \(b_T(c,d) = d - (\sqrt{T d_+} - \sqrt{2c-d})_+^2/(T-1)\):
  \[
  \sum_v n_v b_2(c_v,d_v) < 2 h_2(x) - 0.8588,
  \qquad
  \sum_v n_v b_3(c_v,d_v) < 2 h_2(x) - 1.3753\quad(\text{if }x\text{ is totally real}).
  \]

<a id="algebraic-flags-and-cm"></a>
## 3. Algebraic flag fields and CM types without global mark-field discriminant

In Section 10 (pp. 194--204), allow target flag lines \(\alpha_v\in\mathbb P^1(F)\) defined over a number field \(F\subset E\) of degree \(m=[F:\mathbb Q]\) with embeddings \(\Sigma = \operatorname{Hom}_{\mathbb Q}(F,E)\).
- **Definition 10.1, Theorem 10.5, Corollary 10.7, Theorem 10.9, and Corollary 10.10 (pp. 195, 200--203).**
  Over \(E\), subtracting the local different term \(\frac{\delta_v}{4}R(a^2)\) (\(\delta_v = \nu_v(\mathcal D_{E_v/\mathbb Q_p})\); \(\frac{\delta_v}{2}\int a^2\,dR\) for common orders in (10.11)) cancels \(\operatorname{disc} E\) against the symmetric-power block discriminant ((10.10), p. 199); when all flags lie in \(\mathbb P^1(F)\) (Theorem 10.9, (10.14), p. 202), only the **base-field** local different \(\delta_{v,\sigma} = \nu_v(\mathcal D_{K_\sigma/\mathbb Q_p})\) of \(F\) enters \(G_v^F\) (summing at most to \(\frac{D_F}{4m}\sum_\sigma f_\sigma^2\int a^2\,dR\) with \(D_F = (\log|\operatorname{disc} F|)/m\), zero when \(F=\mathbb Q\) and supported only at primes ramified in \(F\)).
  Distributing conjugate flag masses removes stability completely whenever all marks and positive-weight flags are nonrational (Corollary 10.7, p. 201), and selecting a CM type on a CM field \(F\) eliminates the reflected kernel \(D_+(a)\) completely, leaving \(\sum_v n_v(G_v^F - w_v h(\alpha_v)) \le \frac{1}{2}\int a h(P)\,dR + \frac{1}{4}C_P(a)\) (Corollary 10.10, p. 203).

<a id="audit-scope"></a>
## 4. Inspection scope and external premises

Checked on 2026-12-20 UTC for author Yin: exact definitions, height and valuation normalizations, and full Part I / Section 10 deductions of Lemma 2.2, Lemma 2.4, the Cauchy--Binet direction of Theorem 3.1, Theorem 3.3, Proposition 3.4, Corollary 3.5 / Theorem 1.1, and Corollaries 10.7 and 10.10 conditional on Theorems 2.1 and 10.2, together with the ramified Witt different calculation in [Ope26x](../Ope26x/readme.md#overview) (Section 2, pp. 7--12).
The internal proofs of Theorem 2.1 and Theorem 10.2 through Parts II--IV (Sections 4--9, pp. 22--193, which depend on [Ope26v-U001](../Ope26v/Yin_U001.md#ope26v-u001) and [Ope26x](../Ope26x/readme.md#overview) Section 6) have not been audited line by line, and the manuscript is not formalized in Lean (`lean/docs/385.md`).

<a id="first-order-ring"></a>
## Integral representatives modulo the square of the evaluation kernel

On 1 January 2027 UTC I rechecked the [first page of the 14 December preprint](../../../literature/pdf/Ope26w.pdf#page=1) on the rendered PDF, the period ring on [p. 8](../../../literature/pdf/Ope26w.pdf#page=8) and the paragraphs on evaluation and algebraic lifts on [p. 10](../../../literature/pdf/Ope26w.pdf#page=10).
These are the conventions used for the critical value test.
At slot zero put \(A=A_{\rm inf}\), \(H=A[1/p]/(\xi^2)\).
The evaluation on \(A\) is surjective onto \(\mathcal O_{\mathbb C_p}\) with kernel \(\xi A\).
An element of \(A\) evaluating to a unit is invertible in \(A\).
These facts about the ring are used at their stated scope.

The lift \(\overline{\mathbb Q}_p\to H\) is a \(\mathbb Q_p\)-algebra map.
At first order the correction to an arbitrary lift of a simple algebraic root is minus the value of its minimal polynomial divided by the derivative.
The derivative is invertible since it has nonzero image in the quotient field \(H/(\xi)=\mathbb C_p\) and the evaluation ideal in \(H\) is square-zero.
This corrects the root exactly and gives uniqueness.
Applying this in finite simple extensions and restricting to subfields gives the compatibility in the paragraph on p. 10.
Division by \(\xi\) of an element of the evaluation ideal is unique modulo \(\xi\), which identifies its first-order coefficient after evaluation.
In particular two representatives in \(A\) of the same integral element differ by a multiple of \(\xi\) with coefficient in \(A\).
The resulting derivatives computed with these two representatives differ by an element of \(\mathcal O_{\mathbb C_p}\).

I use the first inequality of Theorem 1.1 at \(T=2\) conditionally, within the [proof boundary above](#audit-scope).
This additional reading neither establishes the global comparison nor changes the recorded proof-assistant scope.
