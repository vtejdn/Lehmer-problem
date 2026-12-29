---
author: Yin
---

# A logarithmic bound for conjugates of cyclotomic integers

On 29 December 2026 UTC I investigated [pencils over growing fields](../strategies/Yin_S_G0057.md#many) in draft D186 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested using the products \(yx^k\) to prove Laurent divisibility after separating the relations of bounded torsion order.
I give a version using just three products and a simultaneous construction for countably many sequences that preserves previously chosen specializations.
The coordinating researcher included any fixed positive power of the logarithmic factor in the house bound.

<a id="statement"></a>
## The house bound

Write \(\mu_\infty\) for the complex roots of unity, \(E=\mathbb Q(\mu_\infty)\), \(\mathcal O=\mathbb Z[\mu_\infty]\) and \(G=\operatorname{Gal}(E/\mathbb Q)\).
For \(b\in E\) write \(H(b)=\max_{\sigma\in G}|\sigma b|\) and \(M_2(b)=\mathbb E_{\sigma\in G}|\sigma b|^2\), using Haar probability for the topology of pointwise agreement on finite subfields.
Equivalently we average over all embeddings of any finite cyclotomic field containing \(b\).
For \(b\in\mathcal O\) let \(N(b)\) be the least number of roots of unity summing to \(b\), with repetitions allowed and \(N(0)=0\).
These are [Loxton's conventions](../audits/literature/Lox72/Yin_U001.md#normalizations) with \(M_2\) denoting his conjugate mean square.

**Lemma.**
Fix \(A\ge0\), \(C\ge1\) and \(a>0\).
Let \(x,y\in\mathcal O\) with \(y\ne0\) and \(H(y)\le C\).
Suppose that
\[
          |\sigma x|\le A(1+\log^-|\sigma y|)^a\qquad(\sigma\in G),
          \qquad \log^- t=\max(0,-\log t)\quad(t>0).
                                                               \tag{1}
\]
Then \(H(x)\) and \(N(x)\) are bounded in terms of \(A,C,a\) alone.
No restriction on the conductors is needed.

We first give the two ingredients, a uniform length bound and a way to interpret bounded sums in one group ring.
The [proof of the lemma](#division) uses the fact that a nonzero Laurent polynomial with at most \(K\) terms cannot have a nonunit factor of multiplicity \(K\), even after enlarging the lattice of exponents.

<a id="length"></a>
## Bounded mean square gives bounded length

The implication \(M_2(b)\le B\Rightarrow N(b)\le K(B)\) follows from [Loxton's Theorem 1 and the inequality on p. 82](../audits/literature/Lox72/Yin_U001.md#mean-square).
Here is a short proof of just this implication using the [prime descent identities of Cassels recorded by Loxton](../audits/literature/Lox72/Yin_U001.md#prime-descent).
Use \(B\ge1\) and write \(b\in\mathbb Z[\zeta_n]\) with \(\zeta_n=\exp(2\pi i/n)\).
Every nonzero cyclotomic integer has mean square at least one by the arithmetic-geometric mean inequality and its integral norm.

Whenever \(p^2\mid n\), group the powers of \(\zeta_n\) modulo \(p\) to write \(b=\sum_{j=0}^{p-1}\zeta_n^j b_j\) with \(b_j\in\mathbb Z[\zeta_{n/p}]\).
In this case \(M_2(b)=\sum_j M_2(b_j)\).
For a prime \(p\mid n\) with \(p^2\nmid n\), use \(b=\sum_{j=0}^{p-1}\zeta_p^j b_j\) over the same smaller ring.
Then
\[
              (p-1)M_2(b)=\sum_{j<k}M_2(b_j-b_k).                \tag{2}
\]
Indeed, over a fixed embedding of the smaller field the first expansion averages over \(p\) rotations and the second over the nonidentity \(p\)-th roots by [cyclotomic degrees](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Orthogonality gives the first identity, and omitting the identity rotation in the second subtracts the squared modulus of the sum of the coefficients, giving (2) as in [C904 v298, (14)–(15)](Yin_C_G0904_v298.md#tensor).

Use the second step only for \(p>4B\).
If a most frequent value \(u\) among the \(b_j\) occurs \(p-r\) times, at least \(pr/2\) unordered pairs differ, by counting from each index.
Thus \(r\le2B\) by (2).
Subtract \(u\) from every coefficient, which leaves \(b\) unchanged.
For \(b\ne0\) there are \(r\ge1\) remaining nonzero coefficients.
Keeping the pairs with exactly one zero coefficient in (2) and using \(p-r>2B\) gives
\[
             \sum_j M_2(b_j-u)\le\frac{p-1}{p-r}M_2(b)
             \le M_2(b)+\frac{r-1}{2}.
\]
Each nonzero coefficient therefore has mean square at most \(M_2(b)-(r-1)/2\), since the other \(r-1\) each cost at least one.
In either step, a single nonzero coefficient preserves the mean square and branching reduces it by at least \(1/2\) on every branch.
There are at most \(2B\) nonzero children at a step and at most \(2B\) branching steps along any path.
Every step decreases \(n\).
The terminal rings have squarefree \(n\) supported on the primes up to \(4B\).
Only finitely many elements of these rings have mean square at most \(B\), since the embeddings on the integral power basis form an invertible Vandermonde matrix.
The terminal lengths are therefore bounded, and summing them over the bounded number of leaves proves the assertion.

<a id="stabilization"></a>
## Simultaneous specialization of countably many sums

Let \(b_{i,j}\in\mathcal O\) for \(i\ge1\) and a countable set of labels \(j\).
Suppose \(N(b_{i,j})\le K_j\) for every \(i\), allowing the bounds to depend on \(j\).
Optionally prescribe a countable torsion-free abelian group \(\Delta_0\) and homomorphisms \(\theta_i:\Delta_0\to\mu_\infty\) such that
\[
         \operatorname{ord}(\theta_i(d))\longrightarrow\infty
                         \qquad(0\ne d\in\Delta_0).
\]
Take \(\Delta_0=0\) if there is no prescription.

After passing to one subsequence and retaining the index \(i\), there exist a countable torsion-free abelian group \(\Delta\supseteq\Delta_0\), homomorphisms \(\eta_i:\Delta\to\mu_\infty\) extending \(\theta_i\) at every retained index, and \(B_j\in\mathcal O[\Delta]\) such that
\[
 \begin{aligned}
   \operatorname{ord}(\eta_i(d))&\longrightarrow\infty
                                   &&(0\ne d\in\Delta),\\
   b_{i,j}&=\operatorname{ev}_i B_j
                                   &&\text{eventually for each }j,\\
   \operatorname{ev}_i\Big(\sum_d c_d T^d\Big)&=\sum_d c_d\eta_i(d)
                                   &&(c_d\in E).
 \end{aligned}                                                    \tag{3}
\]
Here \(T^d T^{d'}=T^{d+d'}\) and every sum in the group ring has finite support.
Each \(B_j\) is a sum of at most \(K_j\) monomials with root of unity coefficients.
The same tail works for each fixed finite set of labels.
The [joint distribution](#orbits) also reflects every fixed finite system of polynomial identities exactly.

**Construction.**
Choose representations of length at most \(K_j\) and pass to a diagonal subsequence fixing the number of summands for each \(j\) on its own tail.
Use one new generator per summand, allowing arbitrary initial root values before that tail.
On the direct sum \(F=\Delta_0\oplus P\), with \(P\) free abelian on the new generators, let \(u_i:F\to\mu_\infty\) agree with \(\theta_i\) on \(\Delta_0\) and send each new generator to its actual root.
As in [C904 v301, the orbit extraction](Yin_C_G0904_v301.md#orbits), a further diagonal subsequence makes every \(u_i(f)\) eventually constant or of order tending to infinity, since \(F\) is countable and bounded orders give only finitely many values.
Let \(L\) be the subgroup of \(f\) with \(u_i(f)\) eventually constant and let \(\rho:L\to\mu_\infty\) give the eventual value.
This subgroup is saturated, since bounded order of \(u_i(qf)\) for fixed \(q>0\) implies bounded order of \(u_i(f)\).
Hence \(\Delta=F/L\) is torsion-free and the quotient map embeds \(\Delta_0\) in \(\Delta\) since \(L\cap\Delta_0=0\).
Write \(\pi:F\to\Delta\) for the quotient map.

Extend \(\rho\) to a homomorphism \(\tau:F\to\mu_\infty\) trivial on \(\Delta_0\), first defining it on \(L+\Delta_0\).
For this and subsequent extensions from a subgroup of a countable abelian group, adjoin one generator \(f\) at a time.
If \(q>0\) is least with \(qf\) in the current subgroup, take any \(q\)-th root of its prescribed value, which respects all relations because their coefficients of \(f\) are multiples of \(q\).
If no such \(q\) exists the new value is arbitrary.
The same argument applies to circle-valued homomorphisms.

Exhaust \(P\) by increasing finitely generated subgroups \(P_m\) with \(P_0=0\).
For each fixed \(m\), the projection to \(P_m\) embeds \(L\cap(\Delta_0+P_m)\) into \(P_m\), so this intersection is finitely generated.
Consequently \(u_i/\tau\) is trivial on it on a common tail.
Choose \(m(i)\to\infty\) slowly enough that this holds for \(m=m(i)\) at each index, using \(m=0\) initially.
The quotient \(u_i/\tau\) then induces a homomorphism on \(\pi(\Delta_0+P_{m(i)})\).
Extend it to \(\eta_i\) on all of \(\Delta\).
This preserves \(\theta_i\) on all of \(\Delta_0\) and gives
\[
                      u_i(f)=\tau(f)\eta_i(\pi f)
\]
eventually on every fixed finitely generated subgroup of \(F\).
For \(f\notin L\), multiplication by the fixed root \(\tau(f)^{-1}\) preserves divergence of the orders.
Replacing each summand with generator \(e\) by \(\tau(e)T^{\pi e}\) proves (3).

In particular, suppose specializations on a fixed finitely generated subgroup of \(\Delta\) are prescribed after the quotient is chosen.
They agree there with \(\eta_i\) eventually if their values on a generating set agree eventually with \(u_i(f)/\tau(f)\) for one lift \(f\) per generator.
This criterion is independent of the chosen lifts since their differences belong to \(L\).

<a id="orbits"></a>
## Joint distribution of coefficient embeddings and phases

Put \(\mathbb T=\{z\in\mathbb C:|z|=1\}\) and \(X=\operatorname{Hom}(\Delta,\mathbb T)\) with the topology of pointwise convergence.
With \(\sigma\) Haar distributed on \(G\), the laws of
\[
                       (\sigma,\sigma\circ\eta_i)\in G\times X
\]
converge weakly to the product of the two Haar probabilities.
In particular every nonempty open set in \(G\times X\) is met for all sufficiently large \(i\).
Thus one can prescribe any embedding on a fixed finite cyclotomic field and approximate any compatible phases on finitely many exponents at the same time.

Indeed, for each root of unity \(\xi\) and \(0\ne d\in\Delta\), the order \(q_i\) of \(\xi\eta_i(d)\) tends to infinity by (3).
By the [primitive root average in C904 v301](Yin_C_G0904_v301.md#orbits),
\[
           \mathbb E_\sigma\,\sigma(\xi\eta_i(d))
                    =\mu_{\rm Mob}(q_i)/\varphi(q_i)\longrightarrow0,
\]
where \(\mu_{\rm Mob}\) is the Möbius function.
This is the limit for the test function \((\sigma,\chi)\mapsto\sigma(\xi)\chi(d)\), since the phase at \(d\ne0\) has Haar mean zero by extension of characters from \(\mathbb Zd\).
For \(d=0\) the means agree exactly.
These tests span a uniformly dense space of continuous functions.
On a fixed finite cyclotomic field the functions \(\sigma\mapsto\sigma(\xi)\) span all functions of the embedding by finite Fourier inversion on the residue classes restricted to the units.
On any finitely generated subgroup of \(\Delta\) the character space is a torus, every character extends to \(\Delta\), and trigonometric polynomials approximate continuous functions uniformly.
These finite projections suffice by compactness, since a continuous function has arbitrarily small oscillation on the members of a suitable finite cover by basic open sets, and a partition of unity on the common finite projection gives a uniform approximation.
The product measure has full support by translation invariance and compactness.

More explicitly, given \((\sigma_*,\chi_*)\in G\times X\), one can choose \(\sigma_i\in G\) for which \((\sigma_i,\sigma_i\circ\eta_i)\to(\sigma_*,\chi_*)\).
Use a decreasing countable neighborhood basis at the target, entering each successive neighborhood once all subsequent orbits meet it.
Such a basis exists since \(E\) and \(\Delta\) are countable.
For every \(j\) the same choices give \(\sigma_i b_{i,j}\to B_j^{\sigma_*}(\chi_*)\), where the superscript acts on coefficients and \(T^d\) is evaluated at \(\chi_*(d)\).
In particular any closed condition on the simultaneous conjugates passes to all these joint limits.

<a id="reflection"></a>
## Exact reflection of identities

For \(U=\sum c_dT^d\in E[\Delta]\) the joint limit gives
\[
       \lim_i M_2(\operatorname{ev}_i U)=\sum_d M_2(c_d)
\]
by orthogonality of distinct characters.
Hence \(U=0\) if and only if \(\operatorname{ev}_i U=0\) for infinitely many retained indices, in which case every evaluation vanishes.
This applies simultaneously to a fixed finite list of polynomial equations in the \(B_j\) with coefficients in \(E[\Delta]\), evaluating the coefficients as well.
Each equation eventually has the same truth value at the \(b_{i,j}\) as in the group ring.
Complex conjugation is allowed by sending \(c_dT^d\) to \(\overline{c_d}T^{-d}\).
The conclusion makes no assertion of a common tail for infinitely many equations.

<a id="division"></a>
## Division using one high power

Suppose (1) holds along a sequence with \(H(x_i)\to\infty\).
Choose an integer \(K\ge2\) bounding \(N(y_i)\) by the [length bound](#length) with \(B=C^2\).
For \(j=1,K\) we have
\[
 H(y_i x_i^j)\le A^j\sup_{0<t\le C} t(1+\log^-t)^{aj}<\infty
\]
uniformly in \(i\), since \(e^{-s}(1+s)^{aj}\to0\) as \(s\to\infty\).
Both products are cyclotomic integers, so the length bound applies to each.
Use [simultaneous specialization](#stabilization) for \(y_i,y_i x_i,y_i x_i^K\), obtaining \(Y,Z,W\).
Then \(Y\ne0\), \(|\operatorname{supp}Y|\le K\) and [reflection](#reflection) gives
\[
                            Z^K=Y^{K-1}W.                          \tag{4}
\]

Work in \(E[\Gamma]\) for the finitely generated subgroup \(\Gamma\subseteq\Delta\) generated by the three supports.
It is a free abelian group of finite rank.
If \(Y\) has just one term it is a unit.
Otherwise choose a surjection \(w:\Gamma\to\mathbb Z\) separating its exponents, for instance by using weights \(1,h,h^2,\ldots\) in a basis with sufficiently large integer \(h\).
Writing \(U=T^e\) with \(w(e)=1\) identifies the ring with \(R[U^{\pm1}]\) for \(R=E[\ker w]\).
Each nonzero coefficient of \(Y\) in \(U\) is a unit of \(R\).
Over the fraction field of \(R\) write \(Y=\sum_{\ell=1}^s a_\ell U^{n_\ell}\) with \(s\le K\) and distinct \(n_\ell\).
If a nonzero root \(\alpha\) in an algebraic closure had multiplicity at least \(s\), applying \((U\,d/dU)^j\) for \(0\le j<s\) and evaluating there would give
\[
                      \sum_{\ell=1}^s n_\ell^j a_\ell\alpha^{n_\ell}=0 .
\]
The Vandermonde matrix is invertible, a contradiction.
Thus each nonzero root of \(Y\) has multiplicity \(m<K\).
By (4) its multiplicity in \(Z\) is at least \(\lceil(K-1)m/K\rceil=m\), with division immediate if \(Z=0\).
It follows that \(Y\) divides \(Z\) over the fraction field in the Laurent variable.
Multiplying \(Y\) by a Laurent unit makes it a monic polynomial with nonzero constant coefficient, and a power of \(U\) clears the negative exponents of \(Z\).
The quotient of these polynomials has no pole at zero, so monic long division gives it in \(R[U]\).
Consequently \(Z=YV\) with \(V\in E[\Gamma]\).

At every sufficiently late index \(y_i\ne0\) allows cancellation and \(x_i=\operatorname{ev}_i V\).
If \(V=\sum_d v_dT^d\), then \(H(x_i)\le\sum_d H(v_d)\), a fixed finite bound contradicting divergence.
This proves the house bound, and the [length implication](#length) gives the bound on \(N(x)\).
The argument is qualitative and requires (1) for every embedding.
Producing such a dominating \(y\) for a proposed family in the Lehmer problem is a separate step.

## Assessment history

### Decision house

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:42 |
| status | proved |
| reason | I accept the bounds for any fixed positive power of the negative logarithm. The uniform lengths of the three bounded products allow exact cancellation after specialization. R2662 covers this step and the joint phase argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C978 v1 statement](#statement) | All embeddings, fixed parameters, unrestricted conductors, house and length. |
| argument | [Length](#length) | Both prime steps, branching, terminal rings and uniformity. |
| argument | [Stabilization](#stabilization) | Countable extraction, saturation, extensions, prescribed values at every index and lift criterion. |
| argument | [Orbits](#orbits) | Mixed averages, density, full support and simultaneous limits. |
| argument | [Reflection](#reflection) | Mean square, exact zero tests, finite systems and conjugation. |
| argument | [Division](#division) | Product bounds, (4), multiplicities, Laurent quotient and cancellation. |
| dependency | [Bel17 U001](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Degree, primitive images and power basis for every positive index. |
| support | [Lox72 conventions](../audits/literature/Lox72/Yin_U001.md#normalizations) | Unrestricted summand count, house and equal-weight mean square. |
| dependency | [Lox72 estimate](../audits/literature/Lox72/Yin_U001.md#mean-square) | Theorem 1 and the stronger p. 82 inequality as an alternative length bound. |
| support | [Lox72 prime steps](../audits/literature/Lox72/Yin_U001.md#prime-descent) | Cassels attribution, pair counting in (2.4) and generator choice in (2.8). |
| support | [C904 v298](Yin_C_G0904_v298.md#tensor) | Scalar specializations of (14) and (15). |
| dependency | [C904 v301](Yin_C_G0904_v301.md#orbits) | Order dichotomy, saturation and primitive-root average. |
| review | [R2662](../audits/reviews/Yin_R_G2662_v1.md#finding) | Independent review of the bounds and all auxiliary results. |

## Current assessment

[Selected decision](#decision-house)
