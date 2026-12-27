---
author: Yin
---

# Independent review of the scalar congruence and Mahler bounds in Yin_C_G0938_v1

## Finding

I found no gap in (1), (2), (3) or the multiplicity example under the stated hypotheses.
The full congruence holds for each eigenvalue, and the lower limit is uniform in the group, the integral coefficients and the degree of the nontorsion unit.
This finding covers the entire intermediate argument and makes no decision on either Task or on unrestricted integer polynomials.

I completed the mathematical checks for Sheng Yin at 2026-12-27T04:11 UTC as an isolated agent with no role in developing the proof.
I reviewed the working file `mathematics/claims/Yin_C_G0938_v1.md` with SHA-256 `1FC9836C6F8EDFAD9C9372363B9B56BF1EB76766358162D3BAE25F2AA32EF9E2`.
I formed my initial findings from the candidate and the cited mathematical passages before consulting the relevant input decisions, earlier findings and source inspection records.
I used no development dialogue, drafts or author defenses.
I used earlier findings only to check the scope of the C901 comparisons.
I checked the new argument directly.

### Central characters and the full modulus

On the coset $Zt$, the equation for left translation by $z$ forces the coefficient at $zt$ to be $\chi(z)^{-1}$ times the coefficient at $t$.
Consequently the displayed vectors form a basis, and reindexing by $z\mapsto zz'$ gives the scalar $\chi(z')$ when $gt=z't'$.
Joint diagonalization of the center exhausts the regular space.
Centrality of commutators gives the scalar interchange law even on a reducible character space.
This includes the trivial character and the abelian case, with no restriction on the size of the center.

For $i<j$ the exchange reads $T_{g_j}T_{g_i}=\chi(g_jg_i g_j^{-1}g_i^{-1})T_{g_i}T_{g_j}$.
Each inversion contributes once, and subtracting one from its scalar gives a multiple of $1-\zeta$.
The product formula at one and the geometric sums for $j$ and its inverse modulo $p$ give $(1-\zeta)^{p-1}\mathcal O=p\mathcal O$.
Thus $p-1$ selected pairs suffice, including the boundary of a spanning tree.
With fewer pairs the graph has at least two components, including any isolated vertices.
For each admissible choice of internal orders the unconstrained interleavings number $p!/\prod_i t_i!$, divisible by $p$ since every $t_i<p$.
Only the selected inversions are required in that summand, so extra inversions between components are allowed.

In each nonconstant multiset the common repetition factor $\prod_g m_g!$ is prime to $p$, hence cancellable even in $\mathcal O/p\mathcal O$.
Constant words contribute $\sum_g a_g^p I\equiv sI$.
Every eigenvalue $\alpha$ occurs in at least one central block.
On an $\alpha$-eigenvector in that block, $(T^p-sI)/p$ acts by $(\alpha^p-s)/p$.
The matrix has entries integral over $\mathbb Z$, so its monic characteristic equation and transitivity give (1).
This step needs neither an integral inverse to the change of basis nor diagonalizability of $T$.

### Discriminant, norms and constants

Reduce all roots in one splitting field at a prime above $p$.
Since $s^p=s$ in the residue field and Frobenius is injective, (1) gives $\bar f=(X-s)^d$.
Multiplication by $\bar f'$ has image of dimension at most one, including zero when $p\mid d$.
The integral determinant is the product of $f'$ over the distinct characteristic-zero roots, hence the signed polynomial discriminant.
At least $d-1$ Smith factors are divisible by $p$.
Squaring the Hadamard bound with row norms at most $\sqrt d\max(1,|\alpha_i|)^{d-1}$ gives
$$
(d-1)\log p\le d\log d+2(d-1)m(f).
$$
Division by $d-1$ for $d\ge2$ gives exactly (5), without a field index assumption.

Positive measure excludes zero and roots of unity for this monic irreducible factor.
I accept Smyth's theorem as recorded for printed page 169 of Smy71.
Its contrapositive gives $M(f)\ge\theta$ in the nonreciprocal case, including degree one, and the exceptional irreducible anti-reciprocal polynomial $X-1$ has measure zero.
The recorded coefficient lemma endpoint is outside the theorem's proof applications.
I did not re-audit the original article.

For a reciprocal factor the roots are algebraic units paired by inversion, so $s^2=1$ in the residue field.
Choosing the corresponding sign $\varepsilon$ makes $(\alpha^p-\varepsilon)/p$ integral by (1) and nonzero by nontorsion.
Taking its norm in $\mathbb Q(\alpha)$ gives $p^d\le 2^d\exp(pm(f))$, proving (6).
When $2\le d\le p/4$, (5) and $d\le 2^{d-1}$ give $m(f)\ge(\log 2)/2$.
For $d>p/4$ and $p\ge7$, (6) gives $m(f)>\log(7/2)/4$.
Both exceed $\log(4/3)$ since $2>(4/3)^2$ and $7/2>(4/3)^4$.
For $p=5$ the comparison follows from $(5/2)^2>(4/3)^5$, and for $p=3$ and $d\ge3$ the bound is at least $\log(3/2)$.
The remaining reciprocal quadratic has integral trace of absolute value at least three since smaller absolute traces give both roots on the circle.
Its larger root modulus is at least $(3+\sqrt5)/2$.
The cubic is increasing above one and takes value $1/27$ at $4/3$, so all these bounds suffice.
Additivity for the monic integral characteristic polynomial counts every occurrence of each positive factor in (2).

### Uniform growth

Among the $\lceil\sqrt p\rceil$ successive gaps in the ordered residues at least one is at most $p/\lceil\sqrt p\rceil$.
Orienting the difference by its indices gives $1\le b\le\lceil\sqrt p\rceil$, $|a|\le\sqrt p$ and $bs\equiv a\bmod p$.
If $b\alpha^p=a$, the rational algebraic unit $\alpha^p$ would equal a sign, forcing torsion.
Thus (1) gives a nonzero integral quotient and the norm gives $p^d\le(3\sqrt p)^d\exp(pm(f))$.
For $u=\log\log p$ and sufficiently large $p$, the two ranges $d/p\ge u/\log p$ and $d/p<u/\log p$ respectively give
$$
\frac{m(f)}{u}\ge\frac12-\frac{\log 3}{\log p},
\qquad
\frac{m(f)}{u}\ge\frac12-\frac{\log u+\log 2}{2u}.
$$
Both errors tend to zero independently of every other parameter, so alternating ranges cause no loss.
The scalar $2\cdot 1_G$ gives $f=X-2$ with constant measure $\log 2$, confirming the unit restriction on growth.

### Multiplicity and comparisons

The bilinear term $bi$ gives a central commutator coordinate $bi-ja$ and the extra coordinate $\binom n2 ba$ in the $n$th power.
The extra term vanishes at $n=p$ for every odd prime.
Fourier orthogonality in the last two coordinates gives a basis, and the substitutions $j'=b+j$ and $k'=c+k+bi$ give the positive phase $ub+t(c+bi)$.
For fixed $t\ne0$, sending the vector indexed by $i$ to the vector indexed by $i+u/t$ in the $u=0$ block intertwines every group element.
This accounts for $p$ copies per such $t$, allowing further coincidences.
The block factorization takes place over $\mathbb C$.
A root repeated at least $p$ times in $F_A$ forces its separable rational minimal polynomial to occur at least $p$ times.
Thus bounded total measure precludes unbounded positive multiplicity here.

The local MP24 note records the repeated determinants and cyclic grouping in the preprint and the division by group order in the Lind–Lehmer number.
I used this comparison only and neither opened the original nor invoked an MP24 theorem.
With one distinct residue root, C901 v259 applies to nontorsion units and v261 uses the ceiling $\log\log p/256$ for sufficiently large $p$.
The proof of (5) checks the derivative argument directly, and the constant in (3) comes from the full modulus and the norm estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0938_v1.md#statement) | I checked (1)–(3), all quantifiers, total measure and the restriction on growth. |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0938_v1.md#origin) | I checked the multiplicity question and the scope of the comparisons. |
| [Finding](#finding) | [Central characters](../../claims/Yin_C_G0938_v1.md#central) | I checked the coset bases, invariant blocks and commutator scalars. |
| [Finding](#finding) | [Orders and inversions](../../claims/Yin_C_G0938_v1.md#ordering) | I checked both edge ranges, repeated labels and passage from (4) to (1). |
| [Finding](#finding) | [Individual factor](../../claims/Yin_C_G0938_v1.md#factor) | I checked (5), (6), the reciprocal cases, Smyth's theorem application and additivity. |
| [Finding](#finding) | [Varying prime](../../claims/Yin_C_G0938_v1.md#growth) | I checked approximation, nonvanishing, the norm and both uniform degree ranges. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0938_v1.md#example) | I checked the group law, Fourier phases, translations and rational factor multiplicities. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I used the natural logarithm of the full root product, multiplicativity and the zero cases. |
| [Finding](#finding) | [Smy08 equation (33)](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I verified the Vandermonde estimate for the monic polynomial in degree at least two. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold, reversal convention and exclusions for nonreciprocal factors. |
| [Finding](#finding) | [Smy71 inspection limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the recorded applicability of the theorem despite the coefficient lemma endpoint. |
| [Finding](#finding) | [C901 v259 descent](../../claims/Yin_C_G0901_v259.md#descent) | I checked the argument for inequality (3) there with one residual root, including vanishing derivative. |
| [Finding](#finding) | [C901 v259 statement](../../claims/Yin_C_G0901_v259.md#statement) | I compared the earlier uniform gap at one residual root for nontorsion units. |
| [Finding](#finding) | [C901 v259 all-prime gap](../../claims/Yin_C_G0901_v259.md#gap) | I checked the scope of the finite-prime comparison. |
| [Finding](#finding) | [C901 v261 ceiling](../../claims/Yin_C_G0901_v261.md#fields) | I compared the fixed support ceiling for units with the stronger hypothesis (1). |
| [Finding](#finding) | [L450 counting convention](../../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge) | I checked the bounded total measure criterion with repetitions for primitive polynomials. |
| [Finding](#finding) | [MP24 blocks](../literature/MP24/readme.md#blocks) | I compared the local account of repeated determinants and cyclic orbits on preprint pages 5, 8 and 9. |
| [Finding](#finding) | [MP24 normalization](../literature/MP24/readme.md#overview) | I checked the context of the full determinant and group-order normalization from the local note. |
| [Finding](#finding) | [C901 v259 decision](../../claims/Yin_C_G0901_v259.md#decision-bounded-geometric-support-at-any-prime) | I confirmed the selected statement and argument for the residual support comparison. |
| [Finding](#finding) | [C901 v261 decision](../../claims/Yin_C_G0901_v261.md#decision-uniform-growth-of-the-number-of-residual-roots) | I confirmed the selected growing ceiling comparison. |
| [Finding](#finding) | [Earlier v259 review](Yin_R_G0562_v1372.md#finding) | I checked its coverage of the discriminant and all-prime gap after forming my findings. |
| [Finding](#finding) | [Earlier v261 review](Yin_R_G0562_v1374.md#finding) | I checked its coverage of the fixed support ceiling after forming my findings. |
