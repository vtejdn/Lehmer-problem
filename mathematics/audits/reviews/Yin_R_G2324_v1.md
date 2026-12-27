---
author: Yin
---

# Independent review of shifts of a permuted recurrence block in C933 v191

## Finding

At `2026-12-27T14:11` UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v191.md#statement) or the complete argument of C933 v191, including the conditional consequences for strict records.
I reviewed the entire working file `mathematics/claims/Yin_C_G0933_v191.md` at SHA-256 `5129854FA0C55277F5962199F29F4B8FCC5E06C8AAC84E0ED9EF8D8CBE4580D3`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical sections of the cited inputs with assessment histories and earlier verdicts withheld.
I then checked the selected input decisions, the corresponding findings and the source evidence at the interfaces used below.
I used no development dialogue or author defense.
This review covers the intermediate claim and leaves Task completion outside its scope.

### Recurrence, additive subgroups and periods

The two unit end coefficients determine the recurrence in both time directions for every initial block in $\mathbb T^d$.
In the ascending basis, multiplication by $\xi$ on coefficient columns acts by $C$, so $\langle \xi^j,x\rangle=z_j$ and moving a factor of $\xi$ to the block acts by $T=C^\top$.
Column $i$ of $\Pi^\top$ is $e_{\lambda(i)}$, giving the relation matrix $C^d-\Pi^\top$ and its transpose $A-\Pi$ in the torus equations.
Multiplication on the left by $\Pi^\top$ preserves the absolute determinant and kernel of the latter matrix.

In a full rank generator matrix, clearing each row by integral invertible column operations leaves a triangular block and zero columns.
Its positive pivots count both the successive residues of the additive quotient and the successive choices in the transposed torus system.
A real line orthogonal to deficient generators gives infinitely many torus points, already on a short segment.
Thus $N_\Pi$ is the finite order exactly when positive.
Adding the generators $\xi^a L_\Pi$ through $a=j$ imposes precisely (9), so each successive subgroup index equals the corresponding additive index.
On $H^{(j)}$ the map $(T\Pi-\Pi T)T^j$ equals $(A-\Pi)T^{j+1}$ and has image contained in $(T\Pi-\Pi T)H_\Pi$.
Its kernel is $H^{(j+1)}$, which proves the first shift formula and the bound (10) by multiplying indices.

The union over all shifts is the generated ideal since the nonnegative powers span $\mathcal O$ additively.
Removing the units $\xi^{\lambda(i)}$ of $\mathcal O$ preserves the generated ideal, as does each Euclidean subtraction on the binomials.
For $g=\gcd_i(d+i-\lambda(i))>1$, a primitive $g$th root $\zeta$ gives $(1-\zeta^d)\sum_{i=0}^{d-1}\zeta^i=0$ by permuting the indices.
The geometric sum forces $\zeta^d=1$, and $g=1$ also divides $d$.
Reindexing by $i=\pi(j)$ now gives $g=h$.
Pairing the principal ideal with $x$ imposes $(T^h-I)x=0$.
Evaluation at the simple roots gives index $\Delta_h$, positive by $h\mid d$ and $\Delta_d>0$ and at most $2^d e^{h\mu}$ by the individual root bounds.
For $N_\Pi>0$ the additional factor in $N_\Pi$ is exactly the index of the additive subgroup $L_\Pi$ inside that ideal.

### Equalities at consecutive starts

Subtracting the two multiplicity equations for successive starts gives $2\delta_{z_{d+a}}=\delta_{z_a}+\delta_{z_{2d+a}}$ in the free abelian group on the values.
Comparing the coefficient of $\delta_{z_{d+a}}$ forces both endpoint equalities even for points of even order.
Hence both blocks rotate under $U$ up to the last specified start.
Since $(Uy)_i=y_{s(i)}$, the two coordinates in the commutation test are $\lambda(s(i))$ and $s(\lambda(i))$.
The permutation $\pi^{-1}s\pi s^{-1}$ sends the second to the first.
For one shift, cycle agreement and the two endpoints also suffice because they give $T\Pi x=U\Pi x=\Pi Ux=\Pi Tx$ on $H_\Pi$.
This proves the kernel statement for (12) and the image order for every restriction to $J$ by the first isomorphism theorem.
The two removed coordinates together take at most $E(J)^2$ values on the enlarged kernel.

In the additive quotient by $L_\Pi+\xi L_\Pi$, apply the same count to the classes of the individual powers to get every generator on the right of (13).
Conversely, modulo that right side, the two endpoints permit replacing $d+i+1$ by $d+s(i)$ and $s(\lambda(i))$ by $\lambda(i)+1$ in the respective power classes.
The initial matching followed by cycle agreement connects the two middle classes.
This proves both inclusions without multiplying classes in an additive quotient.

The partition for $\mathcal V_1$ has $r$ classes, and each strict step merges at least two classes.
Equality at a step gives $U\mathcal V_j\subseteq\mathcal V_j$ by $\mathcal V_{j+1}=\mathcal V\cap U^{-1}\mathcal V_j$, hence invariance by $U^d=I$.
After $r-1$ strict steps just one class remains, so $\mathcal V_r$ is invariant in every case, including $r=1$.
Independent assignments on distinct classes show that $s$ permutes the final classes transitively.
With $u\le r$ such classes, $U^u x=x$ there and commutation on successive rotations gives $U^u\Pi x=\Pi x$.
For $x\in H^{(r)}$, the $r$ transitions give agreement of the first $r$ entries of $x$ and $\Pi x$.
Period $u$ then gives $Ax=\Pi x=x$.
Uniqueness of the recurrence gives period $d$ at all times, so every later shift is a rotation and still satisfies the same matching.
This proves stabilization at $r$ even when $H_\Pi$ is infinite and proves (2) by (10) in the finite case.

With varying matchings, the endpoint map alone has kernel $\widehat H^{(j)}$ because each step restores the removed value in each block.
The matching there is $U^a\Pi U^{-a}$ at start $a$, and intersecting with $\mathcal V_j$ restores the given permutation by induction.
The $2j$ endpoint coordinates give the exponent bound on the full group or on its small prime summand, with the other image bounded by $|H_{>d}|$.
Coprime annihilators split the summands, and comparing the coefficients of their two nonnegative costs gives the stated maximum multiplying $T_\Pi$.
In the quartic example the trace polynomial has two distinct roots different from $\pm2$, and the values at $1,-1,\mathrm i,-\mathrm i$ are $-1,3,3,3$.
The four recurrence rows with second block $(x_0,x_2,x_3,x_1)$ force exactly $x_0=0$ and $x_1=x_2=x_3=v$ with $3v=0$.
Their identical blocks repeat, while the shifted block starts with $v$ and belongs to $H_\Pi$ only at zero.

### Cycle counts, projection and singular values

Uniform conjugation followed by right multiplication by $s^{-1}$ gives uniform measure on a subset of size $(d-1)!$.
Its density relative to the full permutation group is bounded by $d$.
Each vector of color multiplicities contributes one to the expected number of fixed colorings for a uniform permutation.
The resulting moment bound $d(d+1)^m$ at $m=\lfloor d/(\log d)^2\rfloor$ gives (4) since $m\log(d+1)=O(d/\log d)$ and $\log m=\log d-2\log\log d+O(1)$.
Only the permutation enters the exceptional set, and the decreasing intersections stay equal after stabilization.

The entry of $K_1$ in position $(i,j)$ is $p_{d+j-i}$ with zero coefficients above degree $d$.
Thus $K_1$ is unit lower triangular and $KR^\top=0$ gives $KJ_\Pi=K_1(\Pi-A)$.
In particular $\det(KK^\top)=\det(I+AA^\top)=\det(I+A^\top A)=D$.
For $N_\Pi>0$ the columns of $B_0=KJ_\Pi Y$ are independent.
Reading one coordinate per cycle embeds $H^{(1)}$ in the torus kernel of $B_0$.
Retaining any nonsingular set of $r$ rows enlarges this kernel weakly and gives a square kernel of order the absolute minor.
The sum of squared minors therefore gives (15).
The squared lengths $2n_i$ of the orthogonal columns of $J_\Pi Y$ have sum $2d$.
After normalization, Cauchy–Binet in the eigenbasis expresses the compressed determinant as a weighted average of products of $r$ eigenvalues with nonnegative weights summing to one.
The largest product and the arithmetic mean bound on the squared lengths give (16).

On any rotated grid the normalized columns of $F_0$ are orthonormal and evaluation of the shifts gives (17).
In the span of the first $i$ eigenvectors of $KK^\top$, the $i-1$ vanishing conditions at the largest sampled moduli admit a unit vector.
Its quadratic form lies between $s_i(K)^2$ and $a_i^2$, even with ties or zero samples.
Taking positive logarithmic parts gives an upper bound on the sum of the first $r$ logarithms.
The tie rule is measurable and the $2d$ half-open arcs are disjoint, so the selected set has measure $r/(2d)$ and the probability average of the sum is $2d\int_E\log^+|P|\,d\nu$.
Adding $\Lambda_\Pi$ proves (3).
For fixed $c$, the function $x\log(2d/x)$ increases up to $2d/e$, so the remainder on $r\le cd/\log d$ is uniformly $O_c(d\log\log d/\log d)$.

### The two minors and the coefficient in (5)

The adjoint in $(FK^\top)^*FJ_\Pi$ conjugates the first minor on the same row set $V$.
The two squared sums are $D$ and $2^d$ because $F$ is unitary and $J_\Pi^\top J_\Pi=2I$.
This gives the global bound $2^{d/2}\sqrt D$ and both individual bounds (19), since the squared minors of $F_0$ sum to one.

For $v$ consecutive columns the squared Vandermonde product counts each off-diagonal ordered pair once.
With $a=e^{-2/d}$, (20) costs at most $1/d$ per such pair.
The absolutely convergent series over all pairs gives $-\mathcal E(V')$, so removing the diagonal and including the normalization costs $-v\log(2d(1-a))+v(v-1)/d\le v$.
Here $1-a\ge2/(d+2)$ and $v\le d$.
Column $j$ of $J_\Pi$ has ones in rows $j$ and $d+\pi(j)$, giving the factor $1+\zeta^{d+a_\ell}$ common across each translation interval in a fixed Fourier row.
The expansion uses at most $b^d$ ordered partitions and at most $2^d$ in absolute row factors per partition.
Cauchy–Schwarz at each frequency gives $\sum_\ell\mathcal E(V_\ell)\ge\mathcal E(V)/b$.
Taking square roots in (21) thus gives the negative term $-\mathcal E(V)/(2b)$ in (22).

The finite comparison of v181 applies since $|P(0)|=1$.
Its radial bounds give $A_{2d}/d\le G+2\mu$ and $\gamma_l\le A_l/d+2\mu$.
Each of the next $254d$ projected increments is at most the average $A_{2d}/d$ by the nested prediction minima.
At length $256d$ the arc estimate gives $K_{256d}/d\le256(A_{2d+1}-A_{2d})$.
The common grid persists under distinct approximations within open cells, with cancellation before taking limits, so coincident projected roots cause no additional assumption.
Substituting in the arbitrary length comparison yields (23), including its $4\mu$ term.

Reality and reciprocity pair each exterior root with $1/\bar\beta_i$ inside the circle and permit the required conjugate ties and circle singletons.
For $l=1536Md$ with $M=10^6$, the lower bound in v183 (2) applies since $l\ge51200d$.
Its parameter $t=l/512$ gives $t/(3d)=M$ and its logarithmic loss is at most $1/32$.
In that estimate the complement retains at least $(1-\sqrt{1/64})^2$ of the boundary evaluation density after truncation.
The stationary gain after the dimension cost is at least $(0.48\cdot49/64-1/100)t\sigma>t\sigma/3$ when $\sigma>0$, with equality of the zero costs at $\sigma=0$.
The comparison uses the lower estimate at a minimizing list, hence bounds the infimum of $A+M\sigma$ from above by $\gamma_l+1/32$.
An interior list within one of that infimum exists because positive displacements give a finite value and boundary lists have infinite cost.
Since $\log(6M)<16$, the bracket in (23) is at most $7422$.
The bound $1.04+7422(1.02)+1+1/32<8000$ proves (24) using $G\ge1$.
The absolutely convergent interior series is nonnegative, giving $A\le8000G$ and $\sigma\le0.008G$ separately.

Reflection extracts $e^\mu$, and (20) at $e^{-s_i-1/d}$ costs $(\sigma+1)/2$ in logarithms per sampled point.
The remaining series has weights $e^{-j/d}/j$, so Cauchy–Schwarz gives precisely $\sqrt{dA\mathcal E(V)}$.
A sampled zero kills the entire minor product.
For $\mathcal E(V)\le dG/200000$ the square root costs at most $0.2dG$, and the displacement costs at most $0.004dG+d/2$.
Adding $(d/2)\log 2$ for the other minor gives the first bound after (25).
Above this cutoff (22) saves $dG/(400000b)$ from the coefficient bound supplied by $\sqrt D$.
The resulting upper bound also covers the first range since $0.204<1/2-1/(400000b)$ and $(\log 2)/2\le\log(2b)$.
At most $4^d$ terms change $\log(2b)$ to $\log(8b)$, proving (5) with the stated constants, including the zero determinant convention.

For rotations the integer displacement changes only at the wrap, so at most two nonempty intervals occur.
Reversing the padded reciprocal shifts intertwines $K$ with the two reversals, and $\Pi W_d\Pi=W_d$ gives $W_{2d}J_\Pi=J_\Pi W_d\Pi$.
For even $d$ and odd $a$, exactly two indices solve $2i\equiv d-1-a\pmod d$.
The fixed dimensions are therefore $d/2+1$ for $W_d\Pi$ and $d/2$ for $W_d$, including $d=2$.
The intertwining forces a real kernel regardless of $G$ or $\mu$.
For $X^3+1$ the three roots cube to $-1$, giving $\Delta_3=8$, and the three-cycle has $|\det(I+\Pi)|=2$.

### Population and strict records

I used (7) as an explicit hypothesis throughout the population argument.
For fixed $c>5$, the exceptional probability divided by $e^{-5d}$ tends to zero by (4).
Subtraction retains at least $(1-o(1))e^{-5d}$ of all permutations, with singular cases still in the denominator and all prime bounds on that same set.
There $r\Lambda_\Pi\ge d(G/2-2-\log 2-\mu)$ and $r\le cd/\log d$.
This gives the first bound of (8) since $\mu=O(1)$ and $G\to\infty$.
The probability for a uniform point to survive one shift is the reciprocal of the index in (2).
Dividing (3) by $dG$ and using the same determinant threshold gives the second bound of (8), hence the alternatives with coefficients $1/4$ and $1/8$.

Multiplication by $p^{a-1}$ has kernel $H_\Pi[p^{a-1}]$ on $H_\Pi[p^a]$, so each successive quotient has at most $p^{r_p(\Pi)}$ elements.
Multiplication of these bounds over the prime powers in the exponent gives $\log N_\Pi\le(16d/\log d)\log E_\Pi$ and hence the coefficient $G/32-1/8$ on $\log d$.
For $5<c<8$ and $1/32<\theta<1/(4c)$, the additional upper hypothesis on $\log E_\Pi$ costs at most $2c\theta dG+2\theta G\log d$ for the endpoints.
At $j=\lceil cd/\log d\rceil$ the specified matching leaves exactly $\Delta_h$ points, so the resulting logarithmic index has lower coefficient $1/2-2c\theta-o(1)$.
Existence below that exponent threshold stays open.
Direct comparison of (5) with (6) requires $G/(400000b)\le\mu+\log(8b)+5/2$, excluding each fixed bound on the number of intervals eventually without using (7).

The ceiling supplied by the constant two bounds the degree-$j$ coefficients by $2\binom ji$ at position $i$, giving attainment and forcing $d\to\infty$ as the positive minima tend to zero.
Failure of the unrestricted gap would supply infinitely many strict decreases.
Below $\log 2$ a minimizer has unit leading coefficient up to sign, and strict decrease excludes zero roots and proper factorizations by removal and additivity.
The absolute constant coefficient is then one by the root product.
Smyth's strict multiplicative threshold applies eventually to the nonzero algebraic integer root distinct from one.
Reciprocity and exclusion of both fixed points of inversion give even degree, and irreducibility in characteristic zero and positive measure give simple nontorsion roots.
For $L=\mathbb Q(\alpha^e)$ all extensions of a given embedding to $\mathbb Q(\alpha)$ have equal modulus on $\alpha$.
The relative norm $\eta$ consequently has total logarithmic measure $\mu/[L:\mathbb Q(\eta)]$ in its minimal polynomial.
A proper subfield would yield a lower degree competitor of positive measure at most $\mu$, even when the displayed index is one.
This verifies every power degree and $\Delta_d>0$ on the required tail.

For even $k\sim(2/\mu)^{1/3}$ the v178 joint bound has coefficient $3/2$ on $k\log k$ after division by $k^2=2S$.
Indeed the prime resultant term is asymptotic to $2k^3\log k$ and the measure cost for the powered blocks to $k^3\log k/2$, while the sampling error is $O(k^3)$ before division.
The logarithmic length sum in v181 is $(3+o(1))\log k$, the prime error is $O(\mu p_S)=o(1)$ and the grid factor is $256$.
Division by $3/2$ gives the coefficient $512$ in v181 (7), with the next excess at most $G$ by nesting.
Thus $G\ge(1/512-o(1))k$, giving the three coefficients $1/(1024c)$, $1/2048$ and $1/4096$ in (26).

For a fixed positive margin $\delta$, the retained mass exceeds $(1-\delta)e^{-5d}$ eventually on the chosen infinite subsequence.
A surviving member outside $\mathcal Y_d$ has positive determinant, so uniform estimate (i) contradicts the first bound, and the two simultaneous estimates in (ii) contradict both alternatives.
A strict inequality without a fixed margin need not absorb the exceptional probability in (4).
The sufficient condition requires a subsequence of every shrinking record sequence under the stated eventual probability hypothesis.
The proposed upper estimates remain unproved.

### Evidence and limits

I checked the selected decisions and the relevant bindings in R1890, R2301, R2302, R2303, R2306, R2307 and R2319 after forming my initial findings.
For each of the seven directly cited C933 versions the mathematical prefix ending at its last sentence and newline reproduced the corresponding review digest.
In particular the finite lower comparison in v183 (2) is independent of the later record application there.
I checked the event and exponent interfaces of v190 and used no proof of its probability estimate to discharge (7).

The local source evidence suffices for the stated uses.
Den09 v1, Section 1, gives Haar probability and the total natural logarithm with integrable polynomial zeros on the circle.
The questioned normalized height sentence plays no role.
JT26 v1, Section 2, supplies the monic product convention, and Kni14 v3, equation (1) on page 1, applies to the rectangular products with conjugation of the first factor for the adjoint.
I used the recorded 1971 Smyth theorem on page 169 at its strict threshold and Kedlaya's Spring 2007 Theorem 4 on page 3 at modulus one for the prime count inside the growth bound.
I checked their applicability from the local inspection evidence and did not re-audit the original external proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v191.md#origin) | I checked the distinction between preserving a matching and testing a lower bound with few intervals. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v191.md#statement) | I checked the polynomial hypotheses, normalizations, singular cases, uniformity in (1) through (5) and conditional quantifiers in (6) through (8). |
| [Finding](#finding) | [Recurrence and indices](../../claims/Yin_C_G0933_v191.md#indices) | I checked (9), the transposed lattice, triangular reduction and the image and index bounds in (10). |
| [Finding](#finding) | [Generated ideal](../../claims/Yin_C_G0933_v191.md#ideal) | I checked exponent subtraction, the gcd, the full intersection and its resultant order. |
| [Finding](#finding) | [Endpoint differences](../../claims/Yin_C_G0933_v191.md#differences) | I checked multiplicities, the orientation of the commutator, the restricted image and both inclusions in (13). |
| [Finding](#finding) | [Number of shifts](../../claims/Yin_C_G0933_v191.md#shifts) | I checked stabilization of the partition, the period of both blocks and the exact shift count for arbitrary torus elements. |
| [Finding](#finding) | [Variable matchings](../../claims/Yin_C_G0933_v191.md#matching) | I checked the endpoint kernel, conjugated matchings, prime summands and the quartic example. |
| [Finding](#finding) | [Cycle count](../../claims/Yin_C_G0933_v191.md#cycles) | I checked the density factor, coloring moment, tail exponent and simultaneous exception in (4). |
| [Finding](#finding) | [Recurrence matrix](../../claims/Yin_C_G0933_v191.md#matrix) | I checked (14) through (16), the injection, the direction of row deletion and the singular value product. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v191.md#samples) | I checked the rotated isometry, eigenvalue comparison, measurable selection and probability normalization in (3). |
| [Finding](#finding) | [Common frequencies](../../claims/Yin_C_G0933_v191.md#minors) | I checked conjugation, the two squared sums and the distinct bounds on the polynomial minor. |
| [Finding](#finding) | [Translation intervals](../../claims/Yin_C_G0933_v191.md#intervals) | I checked the diagonal correction, row factors, ordered partitions and energy loss in (20) through (22). |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_G0933_v191.md#displacement) | I checked the hypotheses for both finite comparisons, the length, tied groups and constants in (23) and (24). |
| [Finding](#finding) | [Sampled products](../../claims/Yin_C_G0933_v191.md#product) | I checked the Fourier weights, sampled zeros, both energy ranges and the sum yielding (5). |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0933_v191.md#rotations) | I checked wraparound, the reversal identities, the two fixed dimensions and the odd degree example. |
| [Finding](#finding) | [Population](../../claims/Yin_C_G0933_v191.md#population) | I checked the simultaneous lower bounds, the exponent comparison with rounding and the exclusion of bounded interval counts. |
| [Finding](#finding) | [Record consequences](../../claims/Yin_C_G0933_v191.md#records) | I checked the arithmetic hypotheses, (26), uniformity outside the exceptional set and the positive margin. |
| [Finding](#finding) | [Scope of the implication](../../claims/Yin_C_G0933_v191.md#limits) | I checked the subsequence requirement and the remaining additive and integral estimates. |
| [Finding](#finding) | [C933 v190 Kernel and event](../../claims/Yin_C_G0933_v190.md#statement) | I matched the permutation action, finite group conventions, prime summands, cost and event in v190 (1). |
| [Finding](#finding) | [C933 v190 Two blocks](../../claims/Yin_C_G0933_v190.md#blocks) | I checked the recurrence in the ascending basis and the inverse permutation on entries. |
| [Finding](#finding) | [C933 v190 Exponent comparison](../../claims/Yin_C_G0933_v190.md#orders) | I checked the all-prime bound against the quotient count in v191. |
| [Finding](#finding) | [C933 v178 Degrees and Gram identity](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the relative norm, the two Gram determinants and the normalization at twice the degree. |
| [Finding](#finding) | [C933 v177 Individual factor](../../claims/Yin_C_G0933_v177.md#complement) | I checked the identity on the closed disk for the grid and the displaced roots. |
| [Finding](#finding) | [C933 v181 Projection and growth](../../claims/Yin_C_G0933_v181.md#statement) | I checked the finite domain of (1) and (2) and the separate arithmetic hypotheses of (7). |
| [Finding](#finding) | [C933 v181 Prediction ratios](../../claims/Yin_C_G0933_v181.md#shifts) | I checked (9), nesting and the comparison of the next increment with the preceding average. |
| [Finding](#finding) | [C933 v181 Radial bounds](../../claims/Yin_C_G0933_v181.md#radii) | I checked scalar cancellation and the bound on the change of the Gram determinant. |
| [Finding](#finding) | [C933 v181 Projected grid](../../claims/Yin_C_G0933_v181.md#grid) | I checked the strict rotation condition and the disjoint run construction. |
| [Finding](#finding) | [C933 v181 Length comparison](../../claims/Yin_C_G0933_v181.md#rows) | I checked the common factors and the logarithmic cost of twelve after cancellation. |
| [Finding](#finding) | [C933 v181 Coincident points](../../claims/Yin_C_G0933_v181.md#repeats) | I checked (13) at length 256 times the degree and passage to coincident labels. |
| [Finding](#finding) | [C933 v181 Joint comparison](../../claims/Yin_C_G0933_v181.md#joint) | I checked the transfer of powered columns and the weights in (15). |
| [Finding](#finding) | [C933 v181 Length weights](../../claims/Yin_C_G0933_v181.md#scale) | I checked the prime scale and the coefficient three in (16). |
| [Finding](#finding) | [C933 v181 Growth at twice the degree](../../claims/Yin_C_G0933_v181.md#linear) | I checked the finite substitution in (17) and the separate deduction of the coefficient 512 in (7). |
| [Finding](#finding) | [C933 v183 Displacement minimum](../../claims/Yin_C_G0933_v183.md#statement) | I checked the allowed lists, the factor of the degree in the penalty and the range of (2). |
| [Finding](#finding) | [C933 v183 Truncation estimates](../../claims/Yin_C_G0933_v183.md#finite) | I checked the determinant lower bound and complementary evaluation estimate with repeated points. |
| [Finding](#finding) | [C933 v183 Gram comparison](../../claims/Yin_C_G0933_v183.md#compare) | I checked the signs, integrability and dimension term in (8). |
| [Finding](#finding) | [C933 v183 Stationary gain](../../claims/Yin_C_G0933_v183.md#stationary) | I checked the tied derivatives, zero displacements and the factor of one third in the gain. |
| [Finding](#finding) | [C933 v183 Infimum bound](../../claims/Yin_C_G0933_v183.md#length) | I checked the direction of (2), the parameter divided by 1536 and the loss of one thirty-second. |
| [Finding](#finding) | [C933 v176 Logarithmic expansion](../../claims/Yin_C_G0933_v176.md#minimum) | I checked absolute convergence, the factor of the degree in (5) and nonnegativity. |
| [Finding](#finding) | [C933 v35 Strict record reduction](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment over all nonzero integer polynomials, reciprocity, the norm descent and the equivalence with shrinking records. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural log convention, the leading coefficient and circle zeros. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the absolute resultant product for a monic first polynomial. |
| [Finding](#finding) | [Kni14 equation (1)](../literature/Kni14/readme.md#edition) | I checked the v3 locator and transpose convention for the real and complex minor expansions. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and inspection scope used in the strict record reduction. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the monic irreducible hypotheses and the strict multiplicative threshold in v35. |
| [Finding](#finding) | [Ked07 prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the modulus one specialization underlying the prime asymptotics used in v181. |
| [Finding](#finding) | [C933 v178 Powered remainders](../../claims/Yin_C_G0933_v178.md#powers) | I checked the integral substitution and the lower bound from the repeated modulus. |
| [Finding](#finding) | [C933 v178 Sampling the repeated block](../../claims/Yin_C_G0933_v178.md#sample) | I checked the sampling weights and the uniform error used in the joint estimate. |
| [Finding](#finding) | [C933 v178 Prime asymptotics](../../claims/Yin_C_G0933_v178.md#primes) | I checked the prime sums and the coefficient in the second bound of (A). |
| [Finding](#finding) | [C933 v176 Constrained lists](../../claims/Yin_C_G0933_v176.md#statement) | I checked the allowed pairs and conjugate ties for the displacement comparison. |
| [Finding](#finding) | [C933 v177 Reflection](../../claims/Yin_C_G0933_v177.md#upper) | I checked the exterior modulus and the boundary means used in v183. |
| [Finding](#finding) | [C933 v177 Model space](../../claims/Yin_C_G0933_v177.md#trace) | I checked the orthogonal basis and coefficient moment used for truncation. |
| [Finding](#finding) | [C933 v177 Shifted tail](../../claims/Yin_C_G0933_v177.md#truncate) | I checked the degree after division and the squared tail estimate used in v183. |
| [Finding](#finding) | [C933 v180 Geometric Gram determinant](../../claims/Yin_C_G0933_v180.md#series) | I checked the evaluation quotient and both Vandermonde factors in the interior determinant. |
| [Finding](#finding) | [C917 v80 arc bound](../../claims/Yin_C_G0917_v80.md#comparison) | I checked (1) at equal node count and multiplier degree. |
| [Finding](#finding) | [Disjoint arcs](../../claims/Yin_C_G0917_v80.md#lower) | I checked the translated disk estimate for the run sizes used by v181. |
| [Finding](#finding) | [Grid volume](../../claims/Yin_C_G0917_v80.md#grid) | I checked the distinct node lower bound and the factors in (7) and (8). |
| [Finding](#finding) | [Divided differences](../../claims/Yin_C_G0917_v80.md#divided-differences) | I checked the recursion and the geometric series coefficient bound used at arbitrary length. |
| [Finding](#finding) | [R1890 scope](Yin_R_G1890_v1.md#finding) | I matched the v35 digest and the recorded coverage of the strict record reduction. |
| [Finding](#finding) | [R2301 scope](Yin_R_G2301_v1.md#finding) | I matched the v176 digest and the recorded coverage of the logarithmic expansion. |
| [Finding](#finding) | [R2302 scope](Yin_R_G2302_v1.md#finding) | I matched the v177 digest and the recorded coverage of the single factor comparison. |
| [Finding](#finding) | [R2303 scope](Yin_R_G2303_v1.md#finding) | I matched the v178 digest and the recorded coverage of the Gram and degree identities. |
| [Finding](#finding) | [R2306 scope](Yin_R_G2306_v1.md#finding) | I matched the v181 digest and the recorded coverage of the finite comparison and arithmetic growth. |
| [Finding](#finding) | [R2307 scope](Yin_R_G2307_v1.md#finding) | I matched the v183 digest and the recorded coverage of the finite lower comparison. |
| [Finding](#finding) | [R2319 scope](Yin_R_G2319_v1.md#finding) | I matched the v190 digest and the recorded coverage of the event and exponent conventions. |
