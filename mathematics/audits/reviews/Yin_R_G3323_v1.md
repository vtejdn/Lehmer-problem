---
author: Yin
---

# Independent review of simultaneous bounds for translated binomials

## Finding

At 2027-01-01T13:18 UTC I found no mathematical gap in the entire [C1028 v10 candidate](../../claims/Yin_C_G1028_v10.md#statement), including the local bounds, the properties of the weighted length, and the global estimate (10).
I checked the working file with SHA-256 `2E06D0022C7593E0925E966CD152837DF804FBCD327AFEC9E041D6620F06E627`.
I acted as an isolated agent reviewer for Sheng Yin in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, review passages and source records at the scopes given below.
I received no proposer discussion or defense and used no earlier verdict to establish a step of v10.

### The cost of separating the roots

Monic division gives $R$ a basis of $d$ powers of $X$ over $O/\pi^m O$, and the unit constant term expresses $X^{-1}$ in that basis.
This gives length $dm$ and permits every Laurent substitution.
Imposing $D(X^T)$ alone modulo $\pi^m$ gives a free module of rank $qT$ surjecting onto $N=R/D(X^T)R$, proving the second local bound.
For multiplication by $A$ on any finite module, dividing its cardinality by the image cardinality counts both the kernel and the cokernel.
A submodule induces an injection of kernels and a quotient induces a surjection of cokernels.
These two facts give the required inequalities for $l$ on all subquotients.

Write $\delta=v(\Delta)$.
Each root $z_\lambda$ of $B=D(Z^g)$ is a unit since $z_\lambda^g$ is a unit.
Monic division gives an integral cofactor after scaling $H$ to have a unit coefficient.
At any unit $z$ the scaled coefficient vector with entries $a_j z^{g n_j}$ still has a unit entry.
The Euler derivatives of orders $0$ through $r-1$ multiply this vector by the Vandermonde matrix on $g n_j$ with determinant $\Delta$.
If all these values had valuation greater than $\delta$, applying the integral adjugate would give that same strict inequality for $\Delta$ times this vector.
The determinant is nonzero in characteristic zero, and its product with the unit entry has valuation exactly $\delta$.
In the coordinate $S=Z-z$, each application of $(z+S)d/dS$ lowers the order of a monomial by at most one with integral coefficients.
Thus a Taylor coefficient of index below $r$ has valuation at most $\delta$, even when the residue characteristic divides a factorial or $g$.

In each product contributing to coefficient $i$, at most $i$ indexed linear factors can supply $S$ in place of their constant differences.
For $i<r$ the retained differences contribute at least the sum left after deleting the largest $r-1$ valuations, with empty tail allowed.
If an infinite entry survived deletion, each of these coefficients would vanish.
The tail sum is at most $\delta$ by the coefficient just found.
By the ultrametric inequality the condition $v(z_\lambda-z_\kappa)>\delta$ defines an equivalence relation.
At a root in a class of size at least $r$ the tail would still contain a valuation greater than $\delta$.
All coincident positions are among the deleted ones there.
At most $r-2$ deleted positions lie outside the class, each costing at most $\delta$ including equality.
The exterior sum per position is at most $(r-1)\delta$, so the whole class costs at most $(r-1)^2\delta=h$.

I tested the strict separation at $v(2)=2$ with $g=2$, $z_*=1+\pi^{17}$ and $D=H=(Z-1)^2(Z-z_*^2)$.
All four coefficients are nonzero and $\delta=v(2^6\cdot12)=16$.
The two classes consist of $1,1,z_*$ and their negatives, all in one residue class.
Within each class the difference valuations are $+\infty,17,17$.
The nine cross differences all have valuation $2$ since $v(2+\pi^{17})=v(2z_*)=2$, giving determinant valuation $18$ for each class.
Taking $L=1$, $P=B$ and $m>288$ gives $N=R$ with $\pi^{2h}N\ne0$ since $h=144$.

### The two module maps

For a partial product $Q$ of the class factors and next factor $Z-z_\lambda$, cancellation of $Q$ in $O[Z]$ identifies the successive ideal quotient with $O[Z]/(Z-z_\lambda)$.
The filtration therefore gives determinant $\prod_{\lambda\in C}B_{\neg C}(z_\lambda)$ for the complementary multiplication, including every repeated position.
That determinant is nonzero and divides $\pi^h$.
Applying the adjugate to the class of one and scaling by the integral quotient gives the required multiplier of $B_{\neg C}$.
Each identity in (4) holds modulo every $B_C$ by its prescribed residues.
Pairwise coprimality over the fraction field gives divisibility by their product, and monicity brings the division back to $O[Z]$.

On $N$ the sum of $\pi^h E_C x$ equals $\pi^{2h}x$.
Thus the cokernel of the addition map from $\bigoplus_C U_C$ to $N$ is generated over $O$ by at most $d$ elements and killed by $\pi^{2h}$.
Its length is at most $2dh$, and the image has length at most $\sum_C\lambda(U_C)$, proving (5) without injectivity.
For the other map, write $y=\sum_C y_C$ in the internal sum of the $N_C$.
Multiplication by $E_C$ kills $N_{C'}$ for $C'\ne C$ and acts by $\pi^h$ on $N_C$.
Hence $E_C y=\pi^h y_C$ for every decomposition, so each output is well defined even on overlaps.
Every tuple in $\bigoplus_C U_C$ has preimages $y_C$ under the individual multiplications by $\pi^h$, and their sum maps to that tuple.
This $R$-linear surjection realizes the entire external sum as one subquotient of $N$.
Taking cokernels componentwise and using the kernel and cokernel inequalities gives (6) with a single $l_R(A)$.
This also covers $h=0$ and $2h\ge m$.

### Width on the successive quotients

The image $U_C$ of the cyclic module $N$ is cyclic and $B_C E_C$ annihilates $N$.
Multiplication by the preceding partial product followed by projection maps $U_C$ onto each $V_\lambda$, giving $l_{V_\lambda}(A)\le l_{U_C}(A)$.
On this quotient $Z=z_\lambda$ and $X=Y^a z_\lambda^{(1-ua)/L}$, so a cyclic generator works over the Laurent ring in $Y$ even for negative powers or $L=1$.
If every specialized coefficient is zero modulo $\pi^m$, then $A V_\lambda=0$.
Otherwise let $t<m$ be the minimum valuation of the specialized coefficients.
The polynomial with coefficients $f_i(z_\lambda)/\pi^t$ applied to $\pi^t x$ gives exactly (1) applied to $x$.
This uses division in $O$ before acting and requires no cancellation of $\pi^t$ on the module.
The nonzero reduction, shifted to have nonzero constant term, has degree at most $w$.
Its Laurent quotient has dimension at most $w$ since the variable is already invertible in the polynomial quotient, including the zero quotient for a monomial.
The cyclic module $\pi^t V_\lambda$ consequently needs at most $w$ generators modulo $\pi$, and the quotient by their lifted span equals its own multiple by the nilpotent $\pi$.
Since $A V_\lambda\subseteq\pi^t V_\lambda$ and $\pi^{m-t}$ kills this latter module, $\lambda(A V_\lambda)\le\lambda(\pi^t V_\lambda)\le w(m-t)$, also for $w=0$.
Adding image and cokernel lengths through the filtration counts exactly $qg$ positions for the width term and at most $r-1$ copies of each $l_{U_C}(A)$.
Together with (5) and (6) this proves (2) for every designated coefficient, including zero.

### Extension of the field and the norm bound

Dividing by a coefficient of minimum valuation leaves a nonzero reduction in the residue Laurent polynomial ring.
This ring is a domain, so primitive products remain primitive and any change of the normalizing coefficient costs only a unit.
Scalars disappear under normalization and powers of $X$ act invertibly.
For integral factors the map from $R/G_2R$ to $G_1R/G_1G_2R$ induced by multiplication by $G_1$ is onto.
This last module is the kernel of the projection from $R/G_1G_2R$ onto $R/G_1R$, giving both product subadditivity and monotonicity under divisibility after normalization.

The multiplication matrix on the free module $O[X]/(P)$ admits elimination because a nonzero entry of minimum valuation divides every entry.
Invertible row and column operations split off that entry, and iteration leaves diagonal entries $b_i$ with any remaining zero block allowed.
Reduction modulo $\pi^m$ gives length $\sum_i\min(m,v(b_i))$, including $m$ for a zero entry.
Over an extension prime the same primitive representative remains primitive, and the same diagonalization works.
The relative ramification index multiplies both arguments of the minimum and the relative residue degree multiplies the logarithmic weight.
The products of these two indices sum above each prime to the extension degree, as follows also by counting extensions of each local embedding in (16).
Division by the absolute field degree therefore removes the extension factor even for a ramified splitting field.

For (9) the matrix uses the actual integer subsum $A$, retaining its content.
Irreducibility and nonvanishing at $\alpha$ give nonvanishing at every conjugate, and evaluation at the distinct roots diagonalizes multiplication in characteristic zero.
The integral determinant has local order at least the truncated length.
The normalized weighted sum over primes dividing $M$ is bounded by the log absolute determinant by (16), hence by $dJ_0$.
This includes a unit determinant and makes no separability assumption on reduced $P$.

### A common coefficient and the constants in (10)

The $B_0^{t-1}+1$ fractional vectors in $B_0^{t-1}$ half-open boxes give a positive index difference $a_1\le B_0^{t-1}$ satisfying every coordinate inequality at once.
Thus $g\le B_0^{s-1}$ and $a_1/T=a/L$ with $\gcd(a,L)=1$.
After splitting $D(Z^g)$, the factors $X^T-c$ of $D(X^T)$ with $v(c)>0$ or $v(c)<0$ have primitive reductions $X^T$ or $-1$ respectively.
Both lift to units because $X$ is invertible and $\pi^m=0$ in $R$.
The product of $Z-c$ over the remaining positions is monic of degree at most $q$, divides $H(Z)$ with all retained multiplicities and splits after the substitution $Z\mapsto Z^g$ over the chosen field.
An empty product has zero loss.
Summing the degree bound uses the normalized weighted sum $\log M$ for $m$.
If $L\le W$, then $T=gL\le B_0^{s-1}W$, giving the first term of the maximum.

If $L>W$, a relation with all exponents divisible by $L$ would annihilate $\alpha^L$ in degree at most $dW/L<d$.
The full degree assumption rules this out, making the zero residue subsum nonempty and proper since it contains the constant term.
One representative per residue of $ae_i$ modulo $L$ suffices even at $B_0=2$.
The approximation gives $|k_i|\le L/B_0$ and the inverse congruence gives $h_i=(e_i-uk_i)/L\in\mathbb Z$.
The zero representative occurs exactly for $L\mid e_i$, so grouping $F$ gives the same $A$ at every place, even when its reduction vanishes.
Divisibility by $P$ makes the grouped relation zero in $R$, and the range of the $k_i$ bounds its width by $2L/B_0$.

The width contribution in (2) is at most $2qTm/B_0$ and (9) charges at most $(r-1)dJ_0$ in total.
Each of the $\binom r2$ positive integral factors of $\Delta$ is at most $B_0^{s-1}n_r$.
Applying (16) to the positive integer $\Delta$ bounds the normalized sum over primes dividing $M$ by $\log\Delta$.
The term $2dh$ therefore contributes at most $2d(r-1)^2\binom r2\log(B_0^{s-1}n_r)$, giving the second entry of the maximum in (10).
The bounds retain the displayed dependence on $d$ and require no lower bound on the residue characteristic in terms of $d$, $r$ or the exponents.
No step requires the residue characteristic to be prime to $T$, and no splitting degree or additional count of translates enters the loss in (9).

### Source checks and limits

I checked the finite valuation convention in BGH21, arXiv v5, §2, page 4, through the [recorded edition](../literature/BGH21/Yin_U001.md#bgh21-u001) and normalization below.
The ideal order gives $v(p)=e$ and the logarithmic weight is $f\log p$.
The EPF26 record identifies the simultaneous Dirichlet statement on PDF page 8 of the EPFL DISOPT lecture.
Multiplying its coordinate error by the common denominator gives the required residual with dimension $t-1$ and parameter $B_0$.
The candidate proves this case by the box argument.
I found the evidence sufficient for these uses and did not inspect the original PDFs or their proofs.

I checked the relevant passages of [R3296](Yin_R_G3296_v1.md#finding) and [R3297](Yin_R_G3297_v1.md#finding) for the common subsum and determinant, [R2875](Yin_R_G2875_v1.md#finding) for the finite weights and [R2203](Yin_R_G2203_v1.md#finding) for the local degree count.
The mathematical bodies before the assessment histories of the three fixed inputs match the recorded review hashes when ended with a single newline.
The earlier coset count concerns distinct roots with $p>d$ and $p\nmid T$.
The earlier estimate $dJ+w\mu\le sdJ$ supplies the model for the bound in (8) with $J_0=sJ$ under those width and length hypotheses.
The proof in v10 assumes (8) and establishes local multiplicity control directly.
Its scope requires the entire product to divide the sparse polynomial with multiplicities.
This finding covers the intermediate estimates only and gives no orbit correction or Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v10 context](../../claims/Yin_C_G1028_v10.md#origin) | I checked how the common sparse multiple and a single subquotient address the cost of separate translates. |
| [Finding](#finding) | [C1028 v10 statement](../../claims/Yin_C_G1028_v10.md#statement) | I checked the DVR hypotheses, both length bounds, the splitting assumption and the arbitrary choice of coefficient in (1). |
| [Finding](#finding) | [C1028 v10 distances](../../claims/Yin_C_G1028_v10.md#distances) | I checked the Euler derivatives, Taylor tail, repeated positions and total exterior valuation in (3). |
| [Finding](#finding) | [C1028 v10 separation](../../claims/Yin_C_G1028_v10.md#separation) | I checked the determinant, integral congruences and both maps giving (4) through (6) at all depths. |
| [Finding](#finding) | [C1028 v10 width](../../claims/Yin_C_G1028_v10.md#width) | I checked the cyclic quotients, division on the image, all cases of (7) and summation to (2). |
| [Finding](#finding) | [C1028 v10 global estimate](../../claims/Yin_C_G1028_v10.md#global) | I checked (8), normalization, divisibility, products, change of field, (9) and the precise range and constants of (10). |
| [Finding](#finding) | [C1028 v10 approximation](../../claims/Yin_C_G1028_v10.md#approximation) | I checked the common approximation, unit factors, both degree ranges, the designated subsum and all weighted contributions. |
| [Finding](#finding) | [C1028 v4 statement](../../claims/Yin_C_G1028_v4.md#statement) | I checked the hypotheses and distinct root scope of the comparison with the earlier coset estimate (3). |
| [Finding](#finding) | [C1028 v4 cosets](../../claims/Yin_C_G1028_v4.md#coset) | I checked the box count, reduction by the common divisor, residue choices and full degree argument reused in v10. |
| [Finding](#finding) | [C1028 v4 norm](../../claims/Yin_C_G1028_v4.md#norm) | I checked the nonzero multiplication determinant and the relation between the earlier norm bound and hypothesis (8). |
| [Finding](#finding) | [C904 v313 finite places](../../claims/Yin_C_G0904_v313.md#places) | I checked finite logarithmic weights, their scaling on extension and multiplicativity of primitive reduction. |
| [Finding](#finding) | [C904 v275 formula (16)](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and ideal norm identity for the determinant, the modulus and the exponent product. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer ideal orders and residue norms from arXiv v5, §2, page 4. |
| [Finding](#finding) | [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the denominator and error in the recorded PDF page 8 statement as attribution for the locally proved approximation. |
