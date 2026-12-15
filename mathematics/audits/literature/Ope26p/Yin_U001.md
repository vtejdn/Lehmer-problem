---
author: Yin
---
# OpenAI: dyadic Galois row translates, mean vanishing orders and period orbits

<a id="ope26p-u001"></a>
## Row-translate filtration bounds and fixed-rank exponential packet-mass limits

This unit inspects the [9 December 2026 preprint edition](readme.md#edition), Section 1 Introduction (printed/PDF pp. 1--4), Section 2 Proposition 2.1 (printed/PDF pp. 6--7), Section 6 Theorem 6.1 and Lemma 6.2 (printed/PDF pp. 34--38), and Section 7 Proposition 7.1, Corollary 7.2 and Theorem 7.3 (printed/PDF pp. 38--42).

Let \(U\) be a compatibly presented cohomological system of rank \(r_0\) over a number field \(E\) built from smooth quasi-projective varieties, relative divisors and Tate lines with Betti lattice \(\Lambda\), algebraic de Rham space \(U_{\mathrm{dR}}\), comparison isomorphism \(c_U:U_B\otimes\mathbb C\to U_{\mathrm{dR}}\otimes\mathbb C\), and dyadic arithmetic Galois or fundamental-group image \(\Gamma\) acting on \(\Lambda\otimes\mathbb Z_2\).
Theorem 6.1 proves that for any sequence \(e\in\Lambda\) of low height (\(k^{o(1)}\)), the \(\mathbb Q_2\)-span \(S_2=\langle\Gamma e\rangle_{\mathbb Q_2}\) descends to a rational subspace \(B_e\subset U_B\) of low height (\(B_e\otimes\mathbb Q_2=S_2\)) with saturation index \([S_2\cap(\Lambda\otimes\mathbb Z_2):\langle\Gamma e\rangle_{\mathbb Z_2}]\le k^{o(1)}\).
Theorem 7.3 deduces that in Betti coordinates the identity component \(G\) of the Zariski closure of the \(2\)-adic Galois image is defined over \(\mathbb Q\), every polynomial over \(\overline{\mathbb Q}\) vanishing at \(c_U^{-1}\) vanishes identically on \(G(\mathbb C)c_U^{-1}\), and \(\operatorname{trdeg}_{\mathbb Q}\mathbb Q(c_U)\ge\dim G\).

The core vanishing-order mechanism is Proposition 7.1 (proof checked conditional on Theorem 5.5 on pp. 38--40).
Given a \(\Gamma\)-stable rational subquotient \(Q=P/P_0\) of dimension \(q>0\) with absolute weights and Hodge indices bounded by \(a\ge 0\), an induced transverse vanishing-order filtration \(F'_b\) truncated at \(n\) with index sum \(h(F'_b)=\sum_{j=1}^n\dim(F'_b)^j\), and a low-height integral row \(e\) on \(L_Q\) killing \((F'_b)^1\) whose \(\Gamma\)-translates \(e_i=e g_i\) (\(1\le i\le q\)) span a \(\mathbb Z_2\)-submodule of index \(s_k\le k^{o(1)}\) in \(L_Q^\vee\otimes\mathbb Z_2\), Proposition 7.1 subdivides the binary-digit band \([-R,R]\) into subbands \(J\) of at most \(m=\lfloor\epsilon\log_2 k\rfloor\) digits.
Across packet \(0\) and packet \(i\) (where arithmetic transport modulo \(2^j\) acts by \(g_i\bmod 2^j\), sending \(e_i\) back to \(e_i g_i^{-1}=e\)), Theorem 5.5 identifies \(\operatorname{size}((e_i)_! X_{(0),J})=\operatorname{size}(e_! X_{(i),J})\), yielding
\[
\limsup_{k\to\infty}\frac{h(F'_b)}{q}\le \frac{3-\eta_0}{2\eta_0}\,a,
\]
independently of the truncation order \(n\).

Applicability boundary for Lehmer's problem: marking a rank-\(r_0\) Betti lattice to binary depth \(m=\lfloor\epsilon\log_2 k\rfloor\) produces an orbit of size up to \(2^{m r_0^2}\), so the packet mass of embeddings realizing a prescribed marking is bounded below only by \(\delta\ge 2^{-m r_0^2}/[E:\mathbb Q]\) (printed/PDF pp. 36, 39), and the height-to-mass hypothesis of Theorem 5.5 and [Ope26k-U001](../Ope26k/Yin_U001.md#presentation-cloud-and-hodge-limit) Theorem H.1 requires \(\epsilon r_0^2<\alpha-\alpha_0<1\).
Consequently, `Ope26p` cannot be applied to cohomological or companion systems whose rank \(r_0\) grows with the polynomial degree \(d\to\infty\), where \(2^{m r_0^2}\) scales super-exponentially in \(d\); any adaptation of its dyadic row-translate size inequality must operate on a system of fixed rank \(r_0=O(1)\) over \(\mathbb Q\).

Inspection scope (2026-12-15, for author Yin): direct reading of Proposition 2.1, Theorem 5.5 and Theorem 6.1, and direct check of the deductions of Proposition 7.1, Corollary 7.2 and Theorem 7.3 conditional on Theorem 5.5 (printed/PDF pp. 1--11, 34--42).
The proof of Theorem 5.5 in Sections 8--14 and its reliance on `Ope26k` Theorem H.1 were not audited here; associated Lean files are excluded under default audit scope.
