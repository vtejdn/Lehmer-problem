---
author: Yin
---

<a id="pon05-u001"></a>
# An explicit height bound on every nontorsion point of a torus curve

Pontreau uses the embedding \((w,y)\mapsto[1:w:y]\) of the two-dimensional multiplicative torus into the projective plane.
The degree \(\omega\) of a curve is the degree of its projective closure in this embedding.
For a number field \(K\) containing both coordinates, the point height is
\[
 h([1:w:y])=\sum_v \frac{[K_v:\mathbb Q_v]}{[K:\mathbb Q]}
                    \log\max\{1,|w|_v,|y|_v\}
\]
with the usual normalized absolute values.
In particular the same local maximum includes both coordinates. [Published edition, p. 1](https://www.impan.pl/shop/en/publication/transaction/download/product/82160#page=1)

**Theorem 2.**
Let \(V\subset\mathbb G_m^2\) be a curve defined and irreducible over \(\mathbb Q\), of degree \(\omega\), which is not a torsion subvariety.
For every algebraic point \((w,y)\in V\) with at least one nontorsion coordinate, put \(\omega'=\max\{\omega,16\}\).
Then
\[
 h([1:w:y])\ge
 \frac{1.2\,10^{-16}}{\omega}
 \frac{(\log\log\omega')^{11}}{(\log\omega')^{13}}.
\]
The logarithms are natural.
The remark immediately following the theorem confirms that exclusion of torsion points suffices on such a curve.
In particular the bound includes nontorsion points whose coordinates satisfy a multiplicative dependence.
For a geometrically irreducible torus curve the excluded curves are translates of one-dimensional subtori by torsion points. [Published edition, p. 2, Theorem 2 and footnote 2](https://www.impan.pl/shop/en/publication/transaction/download/product/82160#page=2)

For the graph \(y(w^2-w-1)=1-w-w^2\), the two quadratics in \(w\) have sum \(-2w\) and nonzero constant terms, so they have no common zero.
The equation is primitive and linear in \(y\) over \(\overline{\mathbb Q}[w]\), hence absolutely irreducible.
Its projective closure has degree three, from its term \(yw^2\).
The graph cannot satisfy a character equation \(w^a y^b=\zeta\) identically for \((a,b)\ne(0,0)\) and a root of unity \(\zeta\).
Indeed the rational function \(y(w)\) has a zero at a nonzero finite point where its denominator is nonzero, which forces \(b=0\) in such an identity, and then \(a=0\).
Theorem 2 therefore applies on this graph with \(\omega=3\), \(\omega'=16\) and the exact lower bound
\[
 \delta=4\,10^{-17}\frac{(\log\log16)^{11}}{(\log16)^{13}}
          \simeq 8.67215940396873\,10^{-23}.
\]

The inspection checked the height and degree conventions, the coefficient and both logarithmic powers, the point and curve exclusions, and their applicability to this graph.
The published passages were compared with the rendered author version at statement level, without a full proof audit. [Local author PDF, pp. 2–3](../../../literature/pdf/Pon05--arxiv-v1.pdf#page=2) · [Edition notes](readme.md#edition)
