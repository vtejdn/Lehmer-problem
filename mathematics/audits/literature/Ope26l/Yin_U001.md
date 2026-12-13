---
author: Yin
---
# OpenAI: Witt-vector jets, placewise tensor choice, and residue-field gluing

<a id="ope26l-u001"></a>
## Overcoming place-dependent global integrality via placewise tensor decompositions

This unit inspects the [11 December 2026 preprint edition](readme.md), Sections 1.5--2 (printed/PDF pp. 4--10), Section 9 (Theorem 9.1, Lemma 9.2, Proposition 9.3, and Proposition 9.4, printed/PDF pp. 41--45), Section 10.1 (Proposition 10.1, printed/PDF pp. 45--47), and Section 13 (printed/PDF p. 59) (`build/main.tex` lines 405--860, 3412--3920, and 4906--4980 at upstream commit `0a7d702ba75db81ba09de7600adeefcd637588c1`).

### 1. The place-dependent global integrality obstruction and Witt-jet separation

Section 1.5 isolates why the scalar product formula fails when separate integer probe matrices \(S_1,S_2,S_3\in\operatorname{Mat}_{r\times d}(\mathbb Z)\) capture local divisibility at different subsets of primes: for coprime \(a+b=c\) with \(H=\ln c\) and \(R=\ln\operatorname{rad}(abc)\le(1-\eta)H\), choosing \(S_1\) at \(\infty\) and the \(x\)-divisible probe \(S_\ell\) at each prime \(q\mid x\) (\(x\in\{a,b,c\}\)) makes the place-by-place minimum strictly negative,
\[
\frac{1}{T}\sum_v \min_{1\le\ell\le 3}\ln\|S_\ell\|_v \le \frac{R-H}{2}+O(1)\le -\frac{\eta H}{4}<0,
\]
without contradicting \(\sum_v\ln|N|_v=0\) because the minimizing matrix changes with the place \(v\).

To synchronize the three probes without characteristic-zero coefficient explosion, Sections 1.6 and 2--4 expand radical-excess factors in base \(\lceil e^{H/k}\rceil\) into bounded-height digit tuples \(z_i\in\mathbb Z^f\) and, for an arbitrarily large auxiliary certificate prime \(p\) chosen *after* fixing all characteristic-zero integer probes and rational Hermite packet-transport matrices, identify \(\mathbb Z/p^s\mathbb Z\) with length-\(s\) \(p\)-typical Witt vectors \(W_s(\mathbb F_p)\).
Witt coordinate variables \(\Delta_0,\ldots,\Delta_{s-1}\) carry two simultaneous weights:
\[
\operatorname{wt}(\Delta_j)=p^j\quad(\text{degree weight}),
\qquad
\operatorname{en}(\Delta_j)=j p^j\quad(\text{energy weight}).
\]
High-power substitutions \(X=G^e\) multiply total degree by \(e\) while preserving the energy upper bound on positive slots \(j>0\), forcing excess multiplicity into the base slot \(\Delta_0\) simultaneously across all three additive coordinate charts.
Separating \(\xi_0^P-u\) (\(P=p^{s-1}\)) splits ordinary characteristic-zero Taylor coefficients into the global integer probe matrices \(S_{i,\ell}\in\operatorname{Mat}(\mathbb Z)\) and a bounded-degree residue-field Witt-jet equalizer \(G\) over \(\mathbb F_p\) (\(\deg G\le C_* T P\)) satisfying \(G(S_{i,1}-S_{i,\ell})\equiv 0\) as weight-\(\rho T P\) Witt jets at \(z_i\) while \(G S_{i_*,1}\equiv I_d\) at the target \(z_{i_*}\).

### 2. Checked proof interfaces: Placewise Choice and Residue-Field Approximation

Assuming Theorem 9.1 ([Ope26k-U001](../Ope26k/Yin_U001.md#ope26k-u001)), the full proofs of Lemma 9.2, Proposition 9.3, and Proposition 9.4 (`build/main.tex` lines 3605--3804, printed/PDF pp. 43--45) were read and checked directly:
- **Lemma 9.2 (Height estimate with place-dependent subtraction).**
  Let \(X\ne 0\) be a placed tensor over a totally imaginary number field \(K\), and let \(\Sigma\) be a finite set of places containing all infinite places and all finite places where \(X\) is nonintegral.
  If \(\delta>0\) and \(\sum_{v\in\Sigma} n_v a_v<0\), then for all sufficiently large \(m\) there do not exist decompositions \(X^{\otimes m}=E_v+Z_v\) over \(K\) (\(v\in\Sigma\)) with \(\ln F_v(E_v)\le m a_v\) and \(H(Z_v)\le m(H(X)-\delta)\).
  *Checked proof mechanism:* Choose \(\theta>0\) small enough that \(\theta(\max(\ln F_v(X),a_v)-a_v)<\delta/2\) on \(\Sigma\); then Theorem 9.1 bounds both \(P_v(E_v)\) and \(P_v(Z_v)\) by \(m(H(X)+\theta a_v)+O(1)\), folding via \(\operatorname{soft}_{W(S)}\) (plus operator-norm \(\sqrt 2\) scaling at \(\infty\)) gives \(P_v(X)\le H(X)+\theta a_v+O(1/m)\), and \(F_v(X)\le 1\) outside \(\Sigma\) gives \(P_v(X)\le H(X)\) there, contradicting \(\sum_v n_v(\mathbb E P_v(X)-H(X))\ge 0\) as \(m\to\infty\).
- **Proposition 9.3 (Placewise choice).**
  Let \(X\ne 0\) be a placed tensor over \(K\) on a point set \(S\subset\mathbb R^2\) of half-perimeter width \(w=W(S)>0\).
  Suppose at every place \(v\) one chooses a decomposition \(X=E_v+Y_v\) with \(E_v\ne 0\) from a finite list of decompositions over \(K\) satisfying, for some \(\sigma>0\) and \(h>2\ln(2)/\sigma\),
  \[
  \sum_v n_v\ln F_v(E_v)\le -\sigma h,
  \qquad
  \max\left\{\sum_v n_v\ln^+ F_v(E_v),\ \sum_v n_v\ln^+ F_v(Y_v)\right\}\le 10 h.
  \]
  Then, with \(\alpha=\sigma/(2(\sigma+20))\),
  \[
  H(X)\le \max_v H(Y_v)+w\ln\frac{3}{2^\alpha-1}.
  \]
  *Checked proof mechanism:* Expand \(X^{\otimes m}=(E_v+Y_v)^{\otimes m}=E'_v+Z_v\) by grouping terms with at most \(\alpha m\) factors \(Y_v\) into \(E'_v\) (retaining negative weighted log-norm sum \(m(-\sigma h/2+\ln 2)<0\)) and terms with more than \(\alpha m\) factors \(Y_v\) into \(Z_v\); if \(1+3\exp((\max_v H(Y_v)-H(X))/w)<2^\alpha\), the \(\operatorname{soft}_w\) binomial bound forces \(H(Z_v)\le m(H(X)-\delta)\), contradicting Lemma 9.2.
- **Proposition 9.4 (Residue-field approximation as \(p\to\infty\)).**
  For any fixed finite list of nonzero placed tensors over \(K\) and fixed bounds \(W_0,D_0>0\), along any sequence of primes \(p\to\infty\) with chosen unramified places \(v\mid p\) of residue field \(\mathbb F_p\), choosing a single large parameter \(\theta>W_0 D_0+1\) in Theorem 9.1 produces functionals \(H_p\) on \(\mathbb F_p\)-tensors (of width \(\le W_0\) and at most \(p^{D_0}\) entries) that approximate \(H(X)\) on the fixed list up to \(o(1)\), obey product additivity, restriction monotonicity, \(\operatorname{soft}_{W(S)}\) direct-sum rules, and wire value \(|ab|\ln\operatorname{rank}_{\mathbb F_p}\) up to \(o(1)\), because two integral lifts differ by multiples of \(p^{-1}\) whose \(\theta\)-penalized sum value is at most \((-\theta+W_0 D_0)\ln p\le -\ln p\).

### 3. Assembly and inspection boundaries

Applying Proposition 9.3 to an \(m\)-slot insertion tensor \(X_m\) with \(E_v\) using the place-\(v\)-minimal probe and \(Y_v\) using the probe difference extracted by a single-point restriction gives \(H(X_m)\le m H(U)+O(1)\) uniformly in \(m\); reducing modulo a large certificate prime \(p\) via Proposition 9.4 and applying the Witt-jet decoder \(G\) at a guessed slot \(j\in\{1,\ldots,m\}\) annihilates \(j\ne k\) and locks \(j=k\) across all four planar points, yielding a four-point shared GHZ direct-sum gain \(H(X_m)\ge m H(U)+c\ln m-O(1)\) (\(c>0\)), a contradiction at large fixed \(m\).

Inspection scope (2026-12-13, for author Yin): direct check of the proofs of Lemma 9.2, Proposition 9.3, and Proposition 9.4 conditional on Theorem 9.1 ([Ope26k-U001](../Ope26k/Yin_U001.md#ope26k-u001)), and statement/mechanism reading of Theorem 2.1, Sections 3--8 (Witt jets and characteristic-zero Hermite packet transport), and Sections 10--13.
Sections 3--8 and 11--17 have not received a line-by-line proof audit here, and associated Lean files are excluded under default audit scope.
