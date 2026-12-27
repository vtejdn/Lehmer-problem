---
author: Yin
---

# A scalar congruence for the eigenvalues of integral group ring elements

Consider an element of the integral group ring of a finite group of exponent \(p\) and nilpotency class at most two, for an odd prime \(p\).
On each central character space we can take its \(p\)-th power modulo \(p\) by raising each term to the \(p\)-th power separately.
We prove the divisibility by counting orderings of a multiset and using disconnected graphs.
The resulting norm bound and the polynomial discriminant exclude small positive Mahler measures even for a single irreducible eigenvalue polynomial.

<a id="origin"></a>
## Question and method

A strategy delegate for Sheng Yin proposed testing multiplicity in the regular representation of the Heisenberg group of order \(p^3\) and gave a cyclic determinant comparison and an individual factor bound.
I developed the general central character calculation and the estimate for growing primes on 27 December 2026 UTC, under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether one can use [growth in the number of positive factors counted with multiplicity](../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge) to produce arbitrarily small positive total measures.

For the order-\(p^3\) case, [Mossinghoff and Pinner, §3 and the proof of Theorem 3.1](../audits/literature/MP24/readme.md#blocks) already use the degree-\(p\) determinant blocks and the grouping into cyclic orbits.
Their full determinant and its normalization are different from the individual eigenvalue problem here.
The argument below is self-contained on the group side.
Even [C901 v259](Yin_C_G0901_v259.md#statement) already gives a uniform gap for units once the single residue root is known.
The [growing ceiling in C901 v261](Yin_C_G0901_v261.md#fields) uses only the number of distinct residue roots.
Here the full modulus for the \(p\)-th power gives explicit estimates.

<a id="statement"></a>
## The eigenvalue and factor bounds

Let \(p\) be an odd prime and \(G\) a finite group in which \(g^p=1\) for all \(g\) and every commutator is central.
Take \(A=\sum_{g\in G}a_g g\in\mathbb Z[G]\), with augmentation \(s=\sum_g a_g\).
Let \(F_A\in\mathbb Z[X]\) be the characteristic polynomial of left multiplication by \(A\) in the group basis.
For each eigenvalue \(\alpha\) we have
\[
                        (\alpha^p-s)/p\in\overline{\mathbb Z},          \tag{1}
\]
where \(\overline{\mathbb Z}\) denotes the algebraic integers.
In particular the congruence holds at the full ideal \(p\overline{\mathbb Z}\).

Use [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and write \(\theta>1\) for the real root of \(X^3-X-1\).
Every monic irreducible factor \(f\) with \(m(f)>0\) satisfies
\[
                m(f)\ge\log\theta,\qquad
                m(F_A)\ge r_+(F_A)\log\theta,                         \tag{2}
\]
where \(r_+\) counts the irreducible factors of positive measure with their multiplicities.
Moreover along any sequence \(p\to\infty\), uniformly for all such \(G,A\) and all their nontorsion **unit** eigenvalues \(\alpha\) with minimal polynomial \(f\),
\[
                       \liminf \frac{m(f)}{\log\log p}\ge\frac12 .     \tag{3}
\]
No bound for all integral eigenvalues growing with \(p\) is possible, since \(A=2\cdot 1_G\) gives the eigenvalue two.

<a id="central"></a>
## Keeping one central character at a time

Let \(Z\) be the center of \(G\), \(\zeta\) a primitive \(p\)-th root of unity, and \(\mathcal O=\mathbb Z[\zeta]\).
Left multiplications by the elements of \(Z\) are commuting diagonalizable matrices over \(\mathbb C\), since they have \(p\)-th power the identity.
Their joint eigenspaces span the regular representation, by successive diagonalization on the common invariant subspaces.
Each is described by a homomorphism \(\chi:Z\to\langle\zeta\rangle\) and is invariant under \(G\).
For a set of representatives \(t\) of \(G/Z\) the vectors
\[
                  e_t=\sum_{z\in Z}\chi(z)^{-1}zt
\]
form a basis in the corresponding eigenspace.
Indeed, in each coset the eigenvalue condition determines all coefficients from the one at \(t\).
The action sends \(e_t\) to \(\chi(z')e_{t'}\) when \(gt=z't'\).
Thus all representing matrices \(T_g\) have entries in \(\mathcal O\).
They satisfy
\[
 T_g^p=I,\qquad T_gT_h=\chi(ghg^{-1}h^{-1})T_hT_g.
\]
We prove for \(T=\sum_g a_g T_g\) that
\[
                         T^p\equiv s I\pmod{p\mathcal O}.              \tag{4}
\]

<a id="ordering"></a>
## Counting orders with specified inversions

Expand \(T^p\) and group the words by their multiplicities \(m_g\) of letters.
Constant words sum to \(\sum_g a_g^p I\equiv s I\bmod p\) by the binomial theorem in \(\mathbb F_p\).
For a nonconstant multiset, every \(m_g<p\).
Give the \(p\) occurrences distinct labels \(1,\ldots,p\) in a reference order.
An ordering of these labels contributes the reference matrix product times
\[
                    \prod_{i<j}(1+\delta_{ij}\mathbf 1_{j\prec i}),
\]
apart from the common coefficient \(\prod_g a_g^{m_g}\).
Here \(j\prec i\) denotes that \(j\) comes before \(i\) in the chosen ordering.
The factor \(1+\delta_{ij}\) is the central scalar for interchanging this inverted pair relative to the reference order.
Indeed adjacent sorting interchanges each inverted pair exactly once and all the resulting scalars commute.
Each \(\delta_{ij}\) belongs to \((1-\zeta)\mathcal O\).

Expand the product over subsets \(E\) of pairs and sum over all label orderings.
The summand for \(E\) is
\[
     \left(\prod_{\{i,j\}\in E,\ i<j}\delta_{ij}\right)
     \#\{\text{orders satisfying all the inversions in }E\}.
\]
If \(|E|\ge p-1\), the first factor belongs to \(p\mathcal O\).
In fact \(p=\prod_{j=1}^{p-1}(1-\zeta^j)\) by evaluation at one, and each factor is an associate of \(1-\zeta\) by geometric summation in both directions, using the inverse of \(j\bmod p\).
If \(|E|<p-1\), the graph on the \(p\) labels with these edges is disconnected because adding one edge reduces the number of components by at most one.
Writing the component sizes as \(t_1,\ldots,t_b\), all less than \(p\), the number of permitted orders is a multiple of \(p!/\prod_i t_i!\).
Indeed, after choosing any internal order satisfying the requirements in each component, the orders can be interleaved freely.
That multinomial coefficient is divisible by \(p\).

Thus the whole labeled sum vanishes modulo \(p\mathcal O\).
Every unlabeled word occurs exactly \(\prod_g m_g!\) times, an integer invertible modulo \(p\), giving (4).
For each eigenvalue \(\alpha\) of the block, \((\alpha^p-s)/p\) is an eigenvalue of a matrix over \(\mathcal O\) by (4).
Its monic equation over \(\mathcal O\) implies algebraic integrality, proving (1).

<a id="factor"></a>
## One irreducible factor

Let \(f\mid F_A\) be monic irreducible of degree \(d\) with positive measure.
Its roots are nonzero and nontorsion.
All of them satisfy (1), since they are eigenvalues too.
In a residue field above \(p\) they consequently all equal \(s\) by injectivity of Frobenius, so \(\bar f=(X-s)^d\).
For \(d\ge2\) it follows that
\[
           2m(f)\ge\log(p/d)-\frac{\log d}{d-1}.                      \tag{5}
\]
Indeed, as in [C901 v259, (3)](Yin_C_G0901_v259.md#descent), multiplication by \(f'\) in the power basis modulo \(f\) has nullity at least \(d-1\) after reduction, since \((X-s)^{d-1}\mid\bar f'\).
Its determinant is the signed discriminant, hence divisible by \(p^{d-1}\), by the integral Smith form.
The [Vandermonde upper bound](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) is \(d^d\exp(2(d-1)m(f))\), giving (5).

For nonreciprocal \(f\), [Smyth's theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives (2) directly.
An irreducible reciprocal factor of positive measure has unit roots and \(d\ge2\).
Inversion of the roots then implies \(s^2\equiv1\bmod p\).
Take \(\varepsilon=1\) or \(-1\) with \(s\equiv\varepsilon\bmod p\).
For a root \(\alpha\), (1) implies that the norm of \((\alpha^p-\varepsilon)/p\) to \(\mathbb Q\) is a nonzero integer.
Bounding each absolute value of a conjugate of \(\alpha^p-\varepsilon\) by \(2\max(1,|\alpha'|)^p\), where \(\alpha'\) is the corresponding conjugate, gives
\[
                         m(f)\ge \frac d p\log(p/2).                  \tag{6}
\]

If \(d\le p/4\), then (5) gives \(m(f)\ge(\log 2)/2\) since \(d\le2^{d-1}\).
If \(d>p/4\) and \(p\ge7\), (6) gives \(m(f)>\tfrac14\log(7/2)\).
Both bounds exceed \(\log(4/3)>\log\theta\), as one sees by evaluation in \(X^3-X-1\).
For \(p=5,\ d\ge2\), (6) gives at least \(\tfrac25\log(5/2)>\log(4/3)\).
For \(p=3,\ d\ge3\), it gives at least \(\log(3/2)\).
Finally an irreducible monic reciprocal quadratic of positive measure is \(X^2-bX+1\) with integral \(|b|\ge3\), giving \(m(f)\ge\log((3+\sqrt5)/2)\).
This proves the first assertion of (2).
The second follows by additivity with multiplicity, since \(F_A\) is monic integral.

<a id="growth"></a>
## Varying the prime

Let \(\alpha\) now be any nontorsion unit eigenvalue, so \(d\ge2\).
There are integers \(1\le b\le\lceil\sqrt p\rceil\) and \(|a|\le\sqrt p\) with \(bs\equiv a\bmod p\).
Indeed order the \(\lceil\sqrt p\rceil+1\) residues of \(js\), \(0\le j\le\lceil\sqrt p\rceil\), in \([0,p)\) and take a difference across a gap of length at most \(p/\lceil\sqrt p\rceil\), changing both signs if needed.
The element \(b\alpha^p-a\) cannot vanish, since a rational unit among algebraic integers is a sign.
By (1) its quotient by \(p\) is integral.
Using the same norm argument and \(b+|a|\le3\sqrt p\) gives
\[
                m(f)\ge \frac d p\left(\tfrac12\log p-\log 3\right).
\]
If \(d/p\ge(\log\log p)/\log p\), this proves (3) in that range.
Otherwise (5) gives \(2m(f)\ge\log\log p-\log\log\log p-\log2\) for large \(p\).
This proves (3) without any assumption of reciprocity.

<a id="example"></a>
## The multiplicity that motivated the test

For the group
\[
 (a,b,c)(i,j,k)=(a+i,b+j,c+k+bi)\quad\text{over }\mathbb F_p,
\]
commutators are central and exponent \(p\) follows since \(p\mid\binom p2\).
Fourier summation of the basis vectors \((i,j,k)\) in \(j,k\) with weights \(\zeta^{-uj-tk}\) gives blocks indexed by \(u,t\in\mathbb F_p\) with action
\[
                         e_i\mapsto \zeta^{ub+t(c+bi)}e_{i+a}.
\]
The Fourier vectors form a basis by geometric sums.
For each fixed \(t\ne0\) a translation of \(i\) by \(u/t\) absorbs \(u\), so a full degree-\(p\) characteristic polynomial occurs \(p\) times in the complex factorization.
Thus multiplicity can grow here, exactly as in the [determinant factorization](../audits/literature/MP24/readme.md#blocks).
Equation (2) charges this growth to the total measure whenever the repeated roots have positive-measure minimal polynomials.
The test does not treat arbitrary finite groups, matrices over their group rings, or all integer polynomials.

## Assessment history

### Decision central-congruence

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:12 |
| status | proved |
| reason | I accept the proof after R2254. On a central character space each inversion pays one factor of the prime above p. With fewer than p minus one inversions in the expansion, interleaving the components supplies divisibility by p. This gives the full congruence before taking norms and charges all multiplicities in the chosen output. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C938 v1](#statement) | Congruence (1), factor bounds (2) and the uniform growth statement (3) for unit eigenvalues. |
| argument | [Central decomposition](#central) | Integral block bases and scalar commutators. |
| argument | [Inversions](#ordering) | Disconnected graphs, the full modulus for each term and integrality. |
| argument | [One factor](#factor) | Discriminant and sign comparisons including the small primes. |
| argument | [Growing prime](#growth) | Uniform estimate without reciprocity for unit eigenvalues. |
| argument | [Multiplicity](#example) | Fourier description of the group of order p cubed and scope of the test. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure convention. |
| dependency | [C901 v259](Yin_C_G0901_v259.md#descent) | Single residue root and discriminant lower bound. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Vandermonde upper bound. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Nonreciprocal factor threshold. |
| support | [MP24](../audits/literature/MP24/readme.md#blocks) | Comparison with determinant blocks and cyclic grouping. |
| support | [C901 v259](Yin_C_G0901_v259.md#statement) | Earlier qualitative bound. |
| support | [C901 v261](Yin_C_G0901_v261.md#fields) | Comparison with bounded residual support. |
| review | [R2254](../audits/reviews/Yin_R_G2254_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-central-congruence)
