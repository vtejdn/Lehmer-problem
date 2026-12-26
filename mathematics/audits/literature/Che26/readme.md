# Che26 — Sihan Chen, *Vanishing Lehmer gaps in torsion-free groups*

<a id="overview"></a>
## Unaudited discovery overview

The [retained PDF](../../../literature/pdf/Che26.pdf) carries the version identifier in the left margin of p. 1 and matches the [public Hexagon preprint 2611.01382v1](https://hexagonmath.org/pdf/2611.01382v1) by SHA-256.
The running title is *Vanishing group Lehmer gaps*.
Printed and PDF pages 1–13 coincide throughout.
The PDF has bookmarks but no printed table of contents.
The reading covered the text and rendered pages, focusing on the statements and the determinant and module calculations in §§2 and 4.
The proofs and cited inputs have not been independently reviewed.

### The cyclic norm and the trace

Pages 1–2 define the Fuglede–Kadison determinant $\Delta_G(f)$ using right multiplication by $f\in\mathbb ZG$ on $\ell^2(G)$ and the canonical group trace.
For a countable amenable group and a weak isomorphism (injective with dense image), (1.1) identifies the entropy of the principal action on the dual of $\mathbb ZG/\mathbb ZGf$ with $\log\Delta_G(f)$.

In (2.1) on p. 3, $H_n=\mathbb Z^n\rtimes\langle t\rangle$ for $n\ge2$, where $t$ has infinite order and cycles the basis $x_0,\ldots,x_{n-1}$.
The abelian subgroup $K_n=\mathbb Z^n\times\langle t^n\rangle$ has rank $n+1$ and index $n$.
The coset representatives $1,t,\ldots,t^{n-1}$ form a basis of $\mathbb ZH_n$ as a free left $\mathbb ZK_n$-module of rank $n$.
Fourier transformation sends right multiplication by $F_n=1-(1-x_0)t$ to $I-W$ for a cyclic weighted shift $W$.
Only the diagonal and the full cycle contribute to the ordinary determinant in (2.4) on p. 4.
This gives $D_n=1-uP(z)$, where $u$ is dual to $t^n$ and $P(z)=\prod_{j=0}^{n-1}(1-z_j)$ is the cyclic norm of $1-z_0$.

Proposition 2.1 (pp. 3–5) states that right multiplication by $F_n$ is a weak isomorphism of determinant class.
The group trace averages the $n$ diagonal entries of the matrix on each Fourier fiber and integrates over the torus.
For independent Haar circle variables $Z_j$, Jensen's formula in $u$ gives the expectation in (2.2)–(2.5),

$$
\log\Delta_{H_n}(F_n)
=\frac{m(D_n)}{n}
=\frac1n\mathbb E\left[\left(\sum_{j=0}^{n-1}\log|1-Z_j|\right)^+\right]
\sim \sqrt{\frac{\pi}{24n}},
$$

where $m$ is the total logarithmic Mahler measure with Haar probability and $a^+=\max(a,0)$.
The summands have mean zero and variance $\pi^2/12$.
Chen obtains the limit by the central limit theorem and uniform integrability.

### Scope for the classical Lehmer problem

The abelian action on p. 8 has entropy $m(D_n)=n\log\Delta_{H_n}(F_n)$, which therefore grows as $\sqrt{\pi n/24}$.
In the proof of Proposition 4.1, (4.1) on p. 7 identifies the Laurent quotient by $D_n$ with the domain $\mathbb Z[x_0^{\pm1},\ldots,x_{n-1}^{\pm1},P^{-1}]$, with $u=P^{-1}$.
Thus $(D_n)$ is prime, as used on p. 8.
The index $n$ counts cosets and supplies no splitting into $n$ factors.
The paper exhibits no sequence of noncyclotomic univariate integer factors with positive total logarithmic measure tending to zero.

### Fixed groups and entropy

Lück's group Lehmer constant $\Lambda(G)$ is the infimum of determinants strictly above one for matrices over $\mathbb ZG$ (pp. 1–2).
The subscript $1$ restricts to scalar group-ring elements and the superscript $w$ to square weak isomorphisms.
Theorems 1.1–1.2 (p. 2) give $\Lambda=\Lambda^w=\Lambda_1=\Lambda_1^w=1$ for the groups below.
Lemma 2.2 (p. 5) preserves the determinant under subgroup inclusion, and Corollary 2.3 gives the minimum support size of three for scalar weak isomorphisms with log determinant in $(0,\log 2)$ in torsion-free groups.
For each prime $p$, Lemma 3.1 (pp. 5–6) embeds $H_{p^r}$ for all $r\ge1$ in a single three-generated torsion-free solvable group $\Gamma_p$ that is residually $p$.
The images of $F_{p^r}$ have positive log determinants asymptotic to $\sqrt{\pi/24}\,p^{-r/2}$ by (1.2).
Propositions 5.1–5.2 (pp. 9–10) supply unbounded periods in Grigorchuk's torsion-free group of intermediate growth, the infinite braid group and Brin's braided Thompson group.

Proposition 4.1 (pp. 7–8) describes the principal actions from $F_n$ on the infinite torus as Bernoulli for Haar measure in any countable overgroup of $H_n$.
For a countable amenable group containing $H_n$ for unbounded $n$, Proposition 6.1 (pp. 10–12) gives dense principal entropies in $[0,\infty)$ and realizes every $h\in[0,\infty]$ by an algebraic action mixing of all orders, Bernoulli for $h>0$.
Theorem 1.3 (p. 2) applies this to $\Gamma_p$ and the Grigorchuk example.
