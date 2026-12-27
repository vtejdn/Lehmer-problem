---
author: Yin
---

# Independent review of simultaneous modular tests for indexed powers

## Finding

I found no gap in the full argument of `Yin_C_G0948_v2` under its stated hypotheses.
The proof gives (2) and (3) with the same charge, both choices of $R$ in (4), the box bound for $K$ and the stated limit on detection.
The result assumes (1) and supplies no positive lower bound for the mass of the tests.
This finding covers the intermediate claim only and makes no Task decision.

I conducted this review for Sheng Yin at `2026-12-27T22:28` UTC as a delegated agent in a fresh isolated context.
I took no part in developing or correcting the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0948_v2.md` with SHA-256 `223CABC725AAD4ED8D65FA2E83C8FA6AEE8D40522CFD9CABB8C2AC44C345CA64`.
I formed my initial finding from the candidate and the mathematical passages of the cited units before reading their inspection conclusions.
I then checked the source evidence and compared the wording of (1) in the earlier statement.
I used no earlier project proof review, development discussion or author defense.

### Indices and the common determinant

Each distinct exponent in $TS$ labels one column, however many sums represent it.
Equal values at two distinct exponents violate (1) by taking coefficients $1$ and $-1$.
For example, a primitive cube root with $S=\{0,3\}$ and $T=1$ fails (1) even though $K=d=2$.
The rational coordinate matrix of the indexed powers in the power basis has a nonzero minor of order $K$ by (1), so $K\le d$ and that rank persists over the splitting field.
The embedding matrix of the basis has Vandermonde determinant $\prod_{i<j}(\alpha_j-\alpha_i)\ne0$ by separability.
Thus the evaluation matrix has rank $K$ and any one nonzero maximal minor $D$ suffices throughout.

Each $D$ so chosen is an algebraic integer, and $\prod_{\sigma\in\Gamma}\sigma D$ is a nonzero rational integer even when some translates coincide.
The logarithm of its absolute value equals the sum over primes of $\log p$ times the sum of the translated valuations at the embedding chosen for that prime.
Every individual row visits each conjugate $|\Gamma|/d$ times by transitivity.
Since $P$ is monic, the mean of $\log^+|\alpha_i|$ is $h(\alpha)=m(P)/d$.
Hadamard applied to the original rows of length at most $\sqrt K\max(1,|\alpha_i|)^{TN}$ therefore gives (5) with the factor $K$.

### Local changes and simultaneous charges

For fixed $p$ the highest unit exponent $a_0$ exists, possibly equal to zero.
The inclusion $B_{j+1}\subseteq B_j$ follows by absorbing one $a_0$ into the sumset.
Translation gives exactly $K_{T-j}$ columns with $j_a\ge j$.
Since $a-j_a a_0\in(T-j_a)S$, every replacement uses only the original exponents.
In increasing exponent order the reduced coefficient matrix is triangular with diagonal entries $\overline{[X^{a_0}]A}^{\,j_a}\ne0$.
This proves that its determinant is a unit even with higher terms of positive fractional valuation.
Right multiplication changes every translated minor by this same unit at $p$ because the coefficients are fixed while the rows are translated.

For each permutation and each pair $(j,t)$ at least $(Ku_\sigma(t)+K_{T-j}-K)_+$ pairs satisfy both thresholds by inclusion and exclusion.
Summing the actual intersection counts over $j$ and integrating to $M$ gives the sum of $j_a\min(M,v_p(A(\alpha_i)))$ over the paired entries.
Integrality of the remaining power of $\alpha_i$ gives the entry estimate, with zero contribution for $j_a=0$ even at an exact zero of $A$.
The sum of the lower bounds is $KT\int_0^M\Psi_T(u_\sigma(t))\,dt$, and the ultrametric inequality passes it to the determinant without loss.
Averaging the row fractions gives $f_p(t)$ with the same fixed local test, and convexity gives the lower bound $KT\int_0^M\Psi_T(f_p(t))\,dt$ for the mean valuation.
All omitted valuations are nonnegative, so any finite prime sum uses the single norm bound (5).
Division by $KT$ gives $Nh(\alpha)+(\log K)/(2T)$ exactly once.
Monotone convergence in $M$ and the supremum over finite prime sets give (2) for independent choices of embeddings and tests within the common $S$.
The largest ratio entering $\Psi_T$ is $K_{T-1}/K_T$ since $0\in S$, which gives the claimed zero interval including its endpoint.

### Multiplicities and the cap

The finite maximum at each prime has a nonzero maximizing test with an integer lift on the same support, so (2) applies to these choices simultaneously.
In the reduced quotient, cancellation of the gcd shows that the kernel of multiplication consists precisely of multiples of $\bar P/\gcd(\bar P,\bar A)$ and has dimension $d\Delta_p$ even for repeated residue factors.
With $r=d-d\Delta_p$, lifting invertible row operations over $\mathbb F_p$ to $\mathbb Z_p$ gives $d-r$ rows divisible by $p$.
Every minor of order $j$ then contains at least $(j-r)_+$ such rows, and Cauchy–Binet with the integral inverse preserves divisibility by $p^{(j-r)_+}$.
The exterior power divided by this factor has integral entries, so its monic characteristic polynomial forces its eigenvalues to be integral at $p$.
Evaluation at the distinct characteristic-zero roots diagonalizes multiplication, so the undivided eigenvalues include the product on every set of $j$ indices, including repeated values at different indices.
Choosing all indices with valuation below one gives a capped sum at least $d-j+(j-r)_+\ge d-r$, also for $j=0$ and $j=d$.
Thus $\int_0^1 f_p(t)\,dt\ge\Delta_p$, and Jensen on this unit interval followed by monotonicity gives $\int_0^1\Psi_T(f_p(t))\,dt\ge\Psi_T(\Delta_p)$.
The remaining depths have nonnegative cost, proving (3).

### Successive sizes

For the list of the $k$ elements of $S$ in $\mathbb Z$ and offset $\{0\}$, deletion from a least multiplicity vector preserves minimality by restoration.
A target vector $w$ receives at most $w_i+1$ deletions of label $i$ since the target and label determine the source.
This gives $nK_n\le(n+k-1)K_{n-1}$, including $n=1$.
Multiplication from $n=T-j+1$ through $T$ yields the displayed product with each factor at least $1-j/T$.

For the whole box, independent splitting of each coordinate realizes every vector at level $n$ with translation $nc$, including the zero vector at level zero.
Counting all vectors gives $K\le\prod_i(Tb_i+1)$.
For $s=T-j$ the coupled floors are marginally uniform on their boxes and differ coordinatewise by integers between zero and $(T-s)b_i$.
If $W'$ were smaller than $W$ for the same sum, $W'+V-W$ would lie in the larger box, precede $V$ and give its sum after translation by $Tc$.
Hence minimality of $V$ forces minimality of $W$ even for signed or zero steps and collisions.
Each represented sum has one least vector, so comparing probabilities gives $K_s/K_T\ge\prod_i\frac{sb_i+1}{Tb_i+1}\ge(s/T)^r$.
This includes zero widths and $s=0$.
Both admissible exponents $R$ are at least one since $k\ge2$.
Bernoulli's inequality yields $1-Rj/T$ as a lower bound for the ratio.
The samples of $(u-Rt)_+$ at $j/T$ bound its integral on $[1/T,1+1/T]$ from above after division by $T$.
Since $u/R\le1$, this integral equals $(u-R/T)_+^2/(2R)$, including $T=1$ and the vanishing range.

### Source scope

I verified the height convention against Smy08, arXiv math/0701397v2, equations (2) and (5) on pages 322–323.
I checked the cited parts of Che26c, Hexagon 2612.04014v1, against Lemma 2.1 on page 4 and §§6.1–6.2 through (6.4) on pages 14–15.
I accept the growth estimate and the capped multiplicity comparison at the applications above.
The latter uses an integer lift, and its local proof covers the maximizing test even when its support omits endpoints.
The full rank passage in Che26c uses one prime, a unit leading coefficient at $N$, levels through $q$ and depths capped at one.
It supplies the column construction and the original row estimate as used in the comparison.
The reduction pivot, simultaneous summation, unrestricted depths and box comparison have their own justifications in the candidate.
I found the source evidence sufficient for these uses.
The review excludes the rank-deficient case of Chen's argument, the numerical optimization after (6.4) and companion materials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0948_v2.md#statement) | I checked the indexed hypothesis, all test choices, the two charges and both shape bounds. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0948_v2.md#origin) | I checked the mathematical comparison with the earlier wording and Chen's single prime construction. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0948_v2.md#determinant) | I checked rank, the choice of minor, the norm identity and the averaged bound (5). |
| [Finding](#finding) | [Local argument](../../claims/Yin_C_G0948_v2.md#local) | I checked every level, the unit determinant, translated valuations, convexity and the limits in (2). |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0948_v2.md#gcd) | I checked the maximizing lifts, minors, exterior powers, cap and Jensen step in (3). |
| [Finding](#finding) | [Successive sizes](../../claims/Yin_C_G0948_v2.md#shape) | I checked telescoping, the box coupling, (6), the cardinality bound and (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0948_v2.md#limits) | I checked the common support restriction and the threshold for invisible depths. |
| [Finding](#finding) | [Earlier wording](../../claims/Yin_C_G0948_v1.md#statement) | I compared only the set of values in (1) with the indexed family in version two. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the monic specialization of the absolute logarithmic height in (5). |
| [Finding](#finding) | [Che26c U001 growth](../literature/Che26c/Yin_U001.md#growth) | I checked Lemma 2.1 and its singleton offset application to all required levels. |
| [Finding](#finding) | [Che26c U001 multiplicity](../literature/Che26c/Yin_U001.md#multiplicity) | I checked Lemma 6.1 for monic integral input and an integer lift with the cap at one. |
| [Finding](#finding) | [Che26c U001 columns](../literature/Che26c/Yin_U001.md#columns) | I checked the full rank construction and archimedean estimate through (6.4) at their stated scope. |
