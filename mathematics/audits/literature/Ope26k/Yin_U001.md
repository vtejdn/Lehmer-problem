---
author: Yin
---
# OpenAI: adelic comparison inequalities for placed tensors

<a id="ope26k-u001"></a>
## Global geometric and local random tensor functionals over number fields

This unit inspects the [9 December 2026 preprint edition](readme.md), Introduction (printed/PDF pp. 1--5), Section A1 Theorem A.1 (printed/PDF p. 6), Lemma A.6 (printed/PDF p. 12), Section A10 Proposition A.12 (printed/PDF pp. 26--27), Section B1 Definition B.3 and Proposition B.4 (printed/PDF pp. 27--30), Section C Theorem C.29 (printed/PDF pp. 75--97), and Section H1 Theorem H.1 (printed/PDF pp. 180--182, 201, 212), alongside the matching summary in [Ope26l](../Ope26l/readme.md) Section 9.1 Theorem 9.1 (printed/PDF pp. 41--42) at upstream commit `0a7d702ba75db81ba09de7600adeefcd637588c1`.

Fix a totally imaginary number field \(K\).
For each place \(v\) of \(K\) lying over a place \(v_0\) of \(\mathbb Q\), extend the standard absolute value \(|\cdot|_{v_0}\) to \(|\cdot|_v\) on \(K_v\) and set \(n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\), so the scalar product formula reads \(\sum_v n_v\ln|c|_v=0\) for \(c\in K^\times\).
For a placed tensor \(T\) over \(K\) on a nonempty finite point set \(S\subset\mathbb R^2\), let \(F_v(T)=\max\text{-entry norm }\|T\|_v\) at finite places \(v\) and let \(F_v(T)\) be the Euclidean entry norm at infinite places \(v\) (using one complex embedding per complex place).
For \(w>0\), define \(\operatorname{soft}_w(a_j:j\in J)=w\ln\sum_{j\in J}e^{a_j/w}\) and \(\operatorname{soft}_0(a_j)=\max_j a_j\), and let \(W(S)\) be half the perimeter of the convex hull of \(S\) (in natural-logarithm normalization, so a shared \(q\)-state label \(D_S(q)\) has value \(W(S)\ln q\) and a rank-\(q\) two-point wire between \(a,b\in\mathbb R^2\) has value \(|ab|\ln q\)).

Theorem A.1 (parts (1)--(3), with parameter \(\lambda>0\), written \(\theta\) in `Ope26l` Theorem 9.1) asserts that there exists a single global geometric tensor functional \(H\) on placed tensors over \(K\) (taking real values off zero and \(-\infty\) at zero, homogeneous of degree one under positive dilations of \(S\)) such that for every \(\lambda>0\) there exists, at each place \(v\) of \(K\), a Radon probability distribution on local tensor functionals \(P_v\) over \(K_v\) satisfying:
1. \(H\) is invariant under nonzero scalar multiplication, additive on tensor products, nonincreasing under tensor restrictions (linear maps applied separately at each point of \(S\)), and combines block-disjoint direct sums on \(S\) by \(\operatorname{soft}_{W(S)}\).
2. Every \(P_v\) in the support is additive on tensor products, takes value \(\lambda\ln|c|_v\) on a scalar \(c\in K_v^\times\), is nonincreasing under tensor restrictions of operator norm at most \(1\) with respect to \(F_v\), and combines direct sums on \(S\) by \(\operatorname{soft}_{W(S)}\) at finite places and \(\operatorname{soft}_{W(S)+\lambda/2}\) at archimedean places.
3. For every nonzero placed tensor \(T\) over \(K\),
   \[
   P_v(T)\le H(T)+\lambda\ln F_v(T)
   \quad\text{throughout the support of }P_v,
   \qquad
   \sum_v n_v\bigl(\mathbb E P_v(T)-H(T)\bigr)\ge 0,
   \]
   with the sum converging absolutely because \(F_v(T)=1\) and hence \(H(T)-P_v(T)\ge 0\) at all but finitely many finite places.

In particular, the nonnegative local comparison gap \(\Delta_v(T)=H(T)+\lambda\ln F_v(T)-P_v(T)\ge 0\) satisfies
\[
\sum_v n_v\mathbb E\Delta_v(T)\le \lambda\sum_v n_v\ln F_v(T),
\]
bounding the adelic sum of local tensor rank/spectrum drops across all places simultaneously by \(\lambda\) times the projective logarithmic height of \(T\).
Note that while Theorem A.1 is stated for a totally imaginary field \(K\) (so archimedean embeddings are complex), any placed tensor \(T\) defined over \(\mathbb Q\) embeds unchanged into \(K=\mathbb Q(i)\), where \(F_\infty(T)\) is the ordinary Euclidean norm of its rational entries and no number-field root-discriminant term enters Theorem A.1 itself.

<a id="bridge-inequality"></a>
## Bridge inequality recovering the Hilbert--Schmidt dimension penalty

When a \(d\times d\) operator over \(K\) has operator norm bounded near \(1\) at archimedean places while its Euclidean entry norm \(F_v(T)\) grows like \(\sqrt d\), applying Theorem A.1 directly pays an archimedean penalty of \(\frac{\lambda}{2}\ln d\).
Section A10 Proposition A.12 (printed/PDF pp. 26--27) recovers that exact dimension term by separating left and right legs of total dimension \(d\).
Let \(T\ne 0\) be a placed tensor over \(K\) with designated left legs of combined dimension \(d\) and designated right legs of combined dimension \(d\).
Form \(T'\) by shifting every designated left leg horizontally by \(-g\) and every designated right leg horizontally by \(+g\) for some \(g>0\), set \(m=H(T)+2g\ln d-H(T')\ge 0\), and let \(\Sigma_2=\{v:v\mid\infty\text{ or }v\mid 2\}\).
Proposition A.12 states that
\[
\sum_{v\in\Sigma_2} n_v\bigl(\mathbb E P_v(T)-H(T)\bigr)+\lambda\sum_{v\notin\Sigma_2} n_v\ln F_v(T)
\ge \frac{\lambda}{2}\ln d-2m-g\log_2 d\,\ln\cosh\Bigl(\frac{\lambda\ln 2}{g}\Bigr).
\]
The proof on pp. 26–27 inserts one bit labelled by \(c\) with coefficient \((-1)^{c(a+b)}/2\) for the existing bits \(a,b\).
The operation has norm \(2^{-1/2}\) at infinity.
This gives an increase of at most \(g\ln 2-(\lambda/2)\ln 2\) in the archimedean functional.
Above two the two sign matrices have Smith form \(\operatorname{diag}(1,2)\) and the scalar \(1/2\) contributes \(\lambda\ln 2\).
At the remaining places the maximum norm cannot increase.
The proof treats general dimensions by tensor powers and padding the designated legs, bounding the change of margin by \(O(g)\) before division by the power.
Since \(\ln\cosh s\le s^2/2\), for fixed \(\lambda>0\) the choice \(g=\lambda\sqrt{\ln d}\) gives a final subtracted term \(O(\lambda\sqrt{\ln d})\) as \(d\to\infty\).
The resulting lower bound has leading term \((\lambda/2)\ln d\) if separation at this choice of \(g\) has \(m=o(\ln d)\).

<a id="presentation-cloud-and-hodge-limit"></a>
## Modular presentation valuation and fixed-rank packet-mass limits of Theorem H.1

Section B1 (Definition B.3 and Proposition B.4, printed/PDF pp. 27--30) equips positive primitive local tensor presentations with a CAT(0) Wasserstein-type cloud distance \(d(A,C)=\|X_{AC}\|_2\) and a total volume functional satisfying the modular lattice identity \(V_{\mathrm{tot}}(A)+V_{\mathrm{tot}}(C)=V_{\mathrm{tot}}(A\vee C)+V_{\mathrm{tot}}(A\wedge C)\), while Section C (Theorem C.29, printed/PDF pp. 75--97) bounds meromorphic Laurent-to-Taylor Cauchy transport leakage by Dirichlet transport energy on punctured Riemann surfaces.
At the arithmetic Hodge-filtration level, however, Section H1 Theorem H.1 (printed/PDF pp. 180--182, 201, 212) requires a fixed rank bound on the underlying polarized integral variation of Hodge structure \(\mathbb V_{\mathbb Z}\) (via Theorem G.12) and imposes hypothesis (H1): \(1+\ln k+h_b+A=o(\delta S)\), where \(S\) is the grid parameter and \(\delta>0\) is a lower bound on the proportion of complex embeddings of \(K\) lying in each compared packet (\(\mathrm{Ref}\) and \(\mathrm{Comp}\)).
For an irreducible polynomial \(P\in\mathbb Z[z]\) of unbounded degree \(d=[\mathbb Q(\alpha):\mathbb Q]\to\infty\) and bounded logarithmic Mahler measure \(m(P)=O(1)\) having only \(O(1)\) roots outside a shrinking annulus around \(|z|=1\), separating exterior embeddings from near-circle embeddings over \(K=\mathbb Q(\alpha)\) gives packet mass \(\delta\asymp 1/d\to 0\), forcing \(S\gg d\) under (H1).
Consequently, applications of `Ope26k` to unbounded-degree Lehmer candidates must keep the number field fixed at \(K=\mathbb Q(i)\) (\(\delta=1\), zero discriminant tax) and allow the tensor register dimension \(d\) to grow within Theorem A.1, Proposition A.12 and Sections B--C rather than applying Theorem H.1 over \(K=\mathbb Q(\alpha)\).

Inspection scope (2026-12-13 and 2026-12-15, for author Yin): direct reading of the statements and normalizations of Theorem A.1, Lemma A.6, Definition B.3, Proposition B.4, Theorem C.29 and Theorem H.1, and direct check of the proof of Proposition A.12 (`Ope26k` printed/PDF pp. 1--6, 12, 26--30, 75--97, 180--182, 201, 212; `Ope26l` printed/PDF pp. 41--43).
The Radon-measure existence construction in Section A9 and the internal proofs of Theorems C.29, G.12 and H.1 were not audited here; associated Lean files are excluded under default audit scope.
Formal reliance on Theorem A.1 or Proposition A.12 in a proved Claim requires auditing Section A of `Ope26k`.
