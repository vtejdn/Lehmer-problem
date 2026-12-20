---
author: Yin
---

<a id="ope26y-u001"></a>
# OpenAI: Euclidean Gaussian-width tensor comparison and simultaneous approximation of arithmetic lattices

This unit inspects Part I of the [19 December 2026 preprint edition](readme.md#edition) ([retained PDF](../../../literature/pdf/Ope26y.pdf)), specifically Chapter 2 (Definitions 2.2--2.5, Section 2.1.5--2.1.6, Lemma 2.31, and Theorem 2.34, printed/PDF pp. 17--19, 32--35), Chapter 3 (Definitions 3.2--3.4, Theorem 3.5, Definitions 3.7--3.14, Theorem 3.27, and Definitions 3.28--3.29, printed/PDF pp. 114--118, 125--126), Chapter 4 (Definitions 4.2--4.5 and Theorem 4.41, printed/PDF pp. 309--311, 339--340), and the scope boundary of Parts II--III (printed/PDF pp. 1--3, 15--16).

<a id="euclidean-product-formula"></a>
## 1. Euclidean product formula and Gaussian width in arbitrary dimension \(\mathbb R^m\)

Chapter 3 generalizes planar placed-tensor comparison ([Ope26v-U001](../Ope26v/Yin_U001.md#simultaneous-comparison)) from \(\mathbb R^2\) to **every** finite-dimensional Euclidean space \(\mathbb R^m\) (and tripod trees of Euclidean apartments in Theorem 3.5, pp. 114--115).
- **Definition 3.4 (Gaussian width, p. 114).**
  For a nonempty finite point set (or polytope) \(S\) in a Euclidean apartment \(\mathbb R^m\), define its *Gaussian width* by
  \[
  w(S) = \sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle G,x\rangle,
  \]
  where \(G\) is a standard normal vector in \(\mathbb R^m\).
  On a two-point segment \(\{x,y\}\), \(w(\{x,y\}) = \|x-y\|_2\) (Example 3.6, p. 115); in \(\mathbb R^2\), \(w(S)\) coincides with half the perimeter \(W(S)\) of the convex hull of \(S\); in \(\mathbb R^m\), a regular \(m\)-simplex of edge length \(1\) achieves \(w(S)\asymp \sqrt{\log m}\) while keeping every pairwise wire length equal to \(1\).
- **Theorem 3.27 (Euclidean product formula, p. 125).**
  On every finite-dimensional Euclidean space \(\mathbb R^m\) there exist a geometric tensor functional \(H\) over \(\overline{\mathbb Q}\) (homogeneous of degree \(1\) in leg positions) and, for each \(\lambda > 0\) and rational prime \(p\), a Radon probability law on local tensor functionals \(P\) (acting on scalars as \(\lambda\log|\cdot|_v\) for \(v\mid p\) with marginal place distribution \((n_v)_{v\mid p}\) on every number field) such that:
  1. Direct sums on \(S\subset\mathbb R^m\) with block values \(h_i\) have value \(w(S)\log\sum_i \exp(h_i/w(S))\) (so the \(q\)-state shared diagonal \(D_S(q)\) has value \(w(S)\log q\), Definition 3.26), and values on any nonzero tensor are jointly convex in leg placements.
  2. For every nonzero placed tensor \(T\) on \(\mathbb R^m\) with algebraic integer entries, \(P(T)\le H(T)\) pointwise on the support of every law, and
     \[
     \sum_p \mathbb E\bigl[H(T)-P(T)\bigr] \le \lambda h_\infty(T),
     \qquad
     h_\infty(T) = \frac{1}{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}\log\|\sigma T\|_2.
     \]
- **Definitions 3.28--3.29 (Residue functional and Gauss extension, pp. 125--126).**
  Rescaling placements \(x\mapsto r x\) as \(r\downarrow 0\) induces a lift-independent homogeneous residue-field functional \(P_{\mathrm{res}}(\overline T;x) = \lim_{r\downarrow 0} P(T;rx)/r \le P(T;x)\) on \(\overline{\mathbb F}_p\)-tensors, and power-coefficient extraction extends \(H\) and \(P\) to rational function fields \(\overline{\mathbb Q}(U)\) with real variable weights \(t\in\mathbb R^d\) up to error \((w(S)/n)\log\binom{nD+d}{d}\).

<a id="filtration-busemann-and-predicates"></a>
## 2. \(\mathrm{CAT}(0)\) flag systems, Busemann charges, and simultaneous lattice predicates

Chapters 2 and 4 formulate arithmetic intersection bounds for continuous-rank filtrations before passing to vector bundles.
- **Definitions 2.2--2.3, 4.2--4.5, Section 2.1.5, Lemma 2.31, and Theorem 2.34 (pp. 17--19, 32--35, 310--311).**
  On a complete modular rank lattice \((P,l)\) with directed gap \(D(X,Y) = l(X) - l(X\wedge Y)\) and metric \(d_1(X,Y) = D(X,Y)+D(Y,X)\), decreasing left-continuous square-integrable flags \(F = (F_s)_{s\in\mathbb R}\) carry pairwise joint score tails \(l(F_s\wedge G_t)\), inner product \(\langle F,G\rangle\), and complete \(\mathrm{CAT}(0)\) \(L^2\) metric \(d(F,G)\).
  At each place \(v\), an order- and norm-preserving specialization ("solar") map \(R_v:\operatorname{Fil}(A)\to L_v(A)\) into a local shifted lattice defines the Busemann local charge
  \[
  J_v(F,z) = \lim_{s\to+\infty}\frac{\|sF\|^2 - d(R_v(sF),z)^2}{2s}
  \tag{2.10}
  \]
  against any local reference \(z\in L_v(A)\) (1-Lipschitz in \(z\) and \(\|z\|\)-Lipschitz in \(F\) by the \(\mathrm{CAT}(0)\) four-point inequality (2.13), p. 33).
  Requiring \(g(F) = h(F) - \sum_v n_v J_v(F,z_v)\) ((2.11)) to be submodular for arbitrary finitely supported local references \(z_v\) and choosing \(z_v = U[I]\cap V[I]\) yields the excess local intersection product formula \(\sum_v n_v\text{excess}_v(U,V;I) \le h(U)+h(V)-h(U\cap V)-h(U+V)\) (Theorem 2.34, p. 17).
- **Theorem 4.41 (Simultaneous approximation of arithmetic lattices, p. 339).**
  Over a number field \(F\) with root-discriminant parameter \(R_F\) (zero for \(F=\mathbb Q\)), there exist an absolute constant \(C_0 > 0\) and a common entropy/lifting metric system across all finite places of \(F\) admitting integral \(\mathcal O_F\)-matrix graphs, separating flags, and binary Gaussian permutations such that, for every digit-label width \(w > t\log 2\) and congruence parameters \((a,b,t,\sigma,m,N)\), there is a single generic predicate of codimension \(\rho\mu\) and height at most
  \[
  B(w) = \rho\omega\bigl[w + t\bigl(R_F/2 + C_0\log(2/\ell)\bigr)\bigr]
  \tag{4.34}
  \]
  whose reduction at every finite place lies in the prescribed local digit-quotient kernel and equals the full kernel whenever \(w > t\log p\) (as illustrated for \(F=\mathbb Q\) at primes \(2\) and \(3\) simultaneously in Example 4.42, p. 339).

<a id="elliptic-scope-boundary"></a>
## 3. Why Parts II--III do not supply a degree-linear surface model over \(\operatorname{Spec}\mathbb Z[z]\)

Parts II--III (Chapters 6--12, pp. 546--983) construct synthetic Frobenius-graph intersections on the arithmetic square of a **fixed** elliptic curve \(E/\mathbb Q\), allowing implicit constants depending arbitrarily on the conductor, Weierstrass height, and auxiliary quaternionic curve of \(E\) as the analytic frequency band grows.
In contrast, [S11](../../../strategies/Yin_S_G0011.md#adelic-pluriform-rigidity) requires an arithmetic surface model over \(\operatorname{Spec}\mathbb Z[z]\) for a **varying** degree-\(d\) polynomial \(P\in\mathbb Z[z]\) (\(d\to\infty\), \(m(P)\to 0\)) whose smooth interior archimedean height stays \(O(d)\) independently of the boundary norm \(\|\log|P|\|_{L^1(S^1)}\); Parts II--III do not address varying-degree toric curves or bypass the \(\Theta(d\log d)\) Fubini--Study / 1D boundary-collapse barrier of [BPS14-U001](../BPS14/Yin_U001.md#fubini-study-vs-canonical-scaling).

<a id="audit-scope"></a>
## 4. Inspection scope and external premises

Checked on 2026-12-20 UTC for author Yin: exact definitions and statements of Definition 3.4, Theorem 3.5, Theorem 3.27, Definitions 3.28--3.29, Definitions 2.2--2.5 and 4.2--4.5, Section 2.1.5--2.1.6 (including the checked \(\mathrm{CAT}(0)\) Busemann existence and four-point Lipschitz proof of (2.13) on p. 33), and Theorem 4.41 (with Example 4.42, p. 339).
The internal proofs of Theorem 3.27 (Section 3.2.2, pp. 127--144), Theorem 3.24 (which imports [Ope26t-U001](../Ope26t/Yin_U001.md#ope26t-u001)), and Theorem 4.41 (Sections 4.8--4.56, pp. 340--486), as well as Parts II--III (pp. 546--983), have not been audited line by line; companion Lean code in `lean/docs/386.md` covers only \(L(E,s)\) via the analytic-rank route and is excluded under default audit scope.
