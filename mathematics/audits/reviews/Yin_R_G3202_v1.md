---
author: Yin
---

# Independent review of dyadic congruences between two binary words

## Finding

At 2027-01-01T07:11 UTC I found **no mathematical gap** in the complete working [C931 v14](../../claims/Yin_C_G0931_v14.md#statement), including (1) through (10), the controls and the conditional implication for strict records.
I checked all 326 lines of the 20,278-byte file at SHA-256 `FE45138D4DE3E2FEE92B7E4EC1CA6C595B43AC42C5E66A115AF7F92F67AC9C6F`.
The existence of a pair satisfying (10) on the required records and the proposed upper bound for $p_Q$ remain open.
This finding concerns the intermediate Claim alone and makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed input, the requested checks, the objective and the main agent's startup information.
I formed my first findings from the candidate and the available mathematical bodies of its cited inputs with assessment histories withheld.
For C287 and C220 the first pass used their statements and the candidate's own arguments because the older proofs follow the assessment histories.
I then inspected those exact proof passages, the selected input decisions, the relevant prior review evidence and the local source audits.
I used no development dialogue, drafts or author defenses.

### Conditioning on the pair

Write $\pi_x$ for the probability of residue $x$ and $u_x$ for the mean of $U$ on that residue when $\pi_x>0$.
The common residue on $E_q$ has weights $\pi_x^2/p_q$, with $p_q>0$ from the identical pairs.
Fixing that residue separately restricts each independent word, giving $\mathbb E[UV\mid E_q]=\sum_{\pi_x>0}\pi_x^2u_x^2/p_q\ge0$.
Thus the conditional second moment of $U-V$ is bounded by that of $U+V$.
Given the full difference, the still random sums $X_j+Y_j-1$ are independent centered signs exactly at its zero digits.
The remaining sums vanish, and $E_q$ is measurable in the difference.
This gives the stated upper bound $\sum_j c_j^2$ for every real direction.
The conditional difference is centered by exchange of the words, and adding the real and imaginary estimates costs $\sum_{j<n}|\beta_i|^{2j}$ at embedding $i$.

On $E_q\setminus E_\infty$ the nonzero algebraic integer $D(\alpha)/q$ has absolute norm at least one.
On this event the arithmetic mean of the normalized squares is at least $q^2\exp(-2(n-1)\mu/d)$.
Its expectation conditional on all of $E_q$ is at most $n$, so $q^2\exp(-2(n-1)\mu/d)(p_q-p_\infty)/p_q\le n$.
This proves the relative loss in (1), including $q=1$, and nesting gives the same bound for any later multiple.
The power basis gives $q^d$ classes even in a nonmaximal order, so $\sum_x\pi_x^2\ge q^{-d}$.
The first dyadic integer at least $2R$ is below $4R$ and loses at most a quarter of its mass.
This proves the lower bound for $p_\infty$ without multiplying losses across levels.

### The weighted inequality

C345 v987 applies with parameter $2n$, degree $d\le n$, one squarefree layer and nonzero constant coefficient.
Its damping factor squared is $e^{-1/n}$ and its folded roots are precisely $z_i$.
The discriminant term can be dropped since the monic separable polynomial has nonzero integral discriminant.
The remaining degree and diagonal costs in (1) of that input are bounded by $d/(2n)$ and $\log(4n)$ inside the factor $d$.
Absolute convergence follows from $|s_h|\le d$ and exponential damping.
The constant term of the averaged kernel is $d/n$, and $e^{-2h/n}/n\le e^{-h/n}/(eh)$ gives exactly (5).

The first $n$ outer products in $K$ each have coefficient greater than $e^{-2}$.
The entrywise conjugate of $K$ is positive semidefinite, giving the middle comparison in (6).
Writing $W=\Re K$ entrywise, I obtain
$$
 u^*(nL-W)u=\tfrac12\sum_{i,\ell}W_{i\ell}|u_i-u_\ell|^2\ge0 .
$$
Each entry of $W$ is positive, so all diagonal weights in $L$ are invertible even if folded roots coincide.
Conjugating (6) by $L^{-1/2}$ bounds the squared operator norm by $2e^2n$.
For an exterior root the reversed polynomial at $1/\overline{\beta_i}$ equals $\overline{\beta_i}^{\,1-n}\overline{D(\beta_i)}$ because the coefficients are real.
Both vectors have squared norm $w(D)$, including padding by zeros.
Keeping the indicated disjoint sets of rows costs at most $4e^2w(D)$ after division by $n$.
The geometric mean of the weighted squares is at least $q^2/(R^2B)$ by the norm and $(\prod_iL_i)^{1/d}\le B$.
Their sum is at least $d$ times this bound, proving (2) and the strict cutoff from $w(D)\le n$.

### Depth and count

The floor plus one puts the modulus strictly above the cutoff even at a power of two.
With $C$ fixed and $\mu\to0^+$, the logarithm of $R$ is $\tfrac12\log n+o(\log n)$ and $nB/d$ has order $(\log n)^2$.
Thus $j_0=(1/2+o(1))\log_2 n$ is sufficient, and $k=3\log_2 n+O(1)$ exceeds it eventually.
Splitting each residue into $2^d$ possible lifts bounds the ratio below by $2^{-d}$, and the ratios are one after stabilization.
The product starts at $p_1=1$.

Taking logarithms of the two bounds on $p_\infty$ under the premise of (4) gives
$$
 (n-1)\mu\ge 2d\log(16n)-d\log(4\sqrt n)+\log(3/4).
$$
The right side equals $d(\tfrac32\log n+\log64)+\log(3/4)$, giving $\liminf\mu\ge3/(2C)$ along sequences satisfying the premise.
The earlier value count $h_n\le(16n)^d e^{n\mu}$ gives $p_Q\ge p_\infty\ge1/h_n$ and the weaker implication quoted from L505.
For $C\le2/\log2$ and $n\ge d$, the rounding cost of at most $\log2$ in $n\log2$ is smaller than $2d\log16$.
For $n<d$ even $d\log2<2d\log(16n)$.
The diagonal probability $2^{-n}$ therefore excludes the premise throughout that range.

### Fourier conditioning

For $n<d$ the difference already lies in the first power coordinates and no nonzero digit is divisible by $q\ge2$.
For $m\ge1$ the characteristic function of one difference is $(1+\cos(2\pi t))/2=\cos^2(\pi t)$.
Dropping the incomplete block increases the integrand weakly.
Multiplication by $\alpha^{bd}$ has integral inverse because $\alpha$ is a unit, so its transpose permutes the finite frequencies.
This justifies the finite version of the block argument even for conjugates on the circle.
The one-coordinate moments at two and four are $1/2$ and $(1+2^{1-m})/4$.
Together with the collision lower bound and $d2^{1-m}\le4d^{1-C\log2}$ these give (7) and its limit.

For $q=rs$ the transpose bijects the lifts of each fixed residue with the lifts of its image, including when $r,s$ share factors.
Uniform averaging there separates the coordinates, killing every nonzero frequency between $-m$ and $m$ when $s>m$.
The remaining coefficient is $4^{-m}\binom{2m}{m}$.
Conditional Hölder needs no independence between blocks and for $m=1$ reduces to direct averaging.
The chosen dyadic $s$ divides $Q$ and satisfies $m<s\le2m<Q$.
The lower bound $b_m\ge1/(2m+1)$ limits the exponent of this upper estimate to $O(d\log\log d)$.
Fixing frequency digits here imposes no conditioning on the original words.

### Short relations and the controls

The odd harmonic partial sums in the finite Euler product give $N/d\to\infty$.
Since $N$ is odd, separability of $T^N-1$ and the divisor factorizations give exact order $N$ for every reduced primitive root, proving (9).
For a relation with at most $b$ terms, fix all components except the one at a prime $p>b$.
The polynomial of degree at most $p-1$ on that component vanishes on all $p-1$ nontrivial roots.
A missing residue coefficient forces the multiple of $1+\cdots+T^{p-1}$ to vanish identically.
Every group of terms obtained this way still vanishes for all choices of the other components.
Iteration separates exponents modulo the product of the primes exceeding $b$, which is eventually larger than $Hd$ because the omitted product is bounded.
A singleton group cannot vanish.
This uses the exponent span even when the smallest prime stays three.

A strict record of positive measure is irreducible and has no root of unity.
For any $a\le Hd$ a binary gcd of degree at least $\epsilon d$ gives $\lambda(a)\ge\epsilon\log2$ in C345 v646.
Writing $B_{646}$ for the function in that cover estimate gives $0<B_{646}(\epsilon\log2)\le a\mu/d\le H\mu$, excluding even a moving choice of such periods on shrinking records.
Removing a monomial preserves full divisibility modulo two since the constant term is a unit.
An even number of reciprocal terms leaves no central term, so two, four, six or eight terms in reflected pairs meet part B of C864 v2 with window constant $H$.
Its fixed positive threshold excludes that supply eventually.
The cyclotomic reductions meet both tests, with the stronger bounded-support exclusion just checked.

The monic factor argument works prime by prime because a product of primitive numerators remains primitive.
If a prime $p\nmid N$ carried a root of $f$ by powering into the complementary factor $g$, then $\bar f\mid\bar g^p$ would contradict separability of $T^N-1$ modulo $p$.
Iteration covers every primitive exponent, giving the required minimal polynomial.
The two coefficient prescriptions agree on the endpoints and respect reflection since $d$ is even.
Coprimality of $Q$ and nine allows all interior pairs and the middle coefficient to be chosen.
The perturbation preserves both congruences, and the monic translate reduces to $T^d$ modulo three with constant term three modulo nine.
This verifies the Eisenstein step.

At fixed $N,Q$ the perturbation dominates strictly on $|T|=2$ for large $t$ since $d\ge8$.
Its $d-1$ zeros lie inside, so Rouché gives exactly one exterior zero of $P_t$ and no boundary zero.
The sum of the roots is affine in $t$ with slope $-9Q$ by the coefficient of $T^{d-1}$, while the interior contribution is bounded by $2(d-1)$, forcing the exterior modulus to tend to infinity.
For each positive power the transitive action on conjugates induces bijections between the fibers over conjugate powers.
The largest modulus gives a singleton fiber, so every power retains degree $d$.
Monic division gives kernels $(P_t,2^j)$ and $(\Phi_N,2^j)$ for the two evaluation maps to the respective quotient orders.
These ideals agree for every $0\le j\le k$, including the trivial quotient at zero.
At the primitive root $\mu=0$, so the common probability exceeds the proposed upper bound by a factor at least $(3/4)(64n^{3/2})^d>1$.
These examples have large measure and furnish no shrinking records.

### The noncentral lift

Each ordered pair has positive probability, so the strict drop is equivalent to one difference in $qA\setminus2qA$.
For even $q$, taking the support indicator $F$ and negative indicator $Z$ gives $D=F-2Z$ and $F(\alpha)\in2A$.
The power basis identifies this last condition with divisibility by the full $\bar P$, including multiplicities.
Cancellation of two in the torsion-free order gives precisely $(q/2)A\setminus qA$ for the half-difference.
Conversely the support inclusion makes $F-Z$ and $Z$ binary and realizes that difference, including at $q=2$.

At the selected level $n^{3/4}\le q<2n^{3/4}$ and $2q\le Q$.
A witness forces $q\le2eR\sqrt{nB/d}$ by (2).
For $\mu\le1$ the term $\log(nB/d)$ is $O(\log\log n)$ uniformly at fixed $C$, and $(n-1)/d\sim C\log n$ gives $\mu\ge1/(4C)-o(1)$.
At bounded degree the coefficient bounds for measure at most $\log2$ give finitely many integer competitors, including the constant two.
Failure of the full gap therefore forces infinitely many strict decreases to zero.
Below $\log2$ the leading and nonzero constant coefficients have modulus one, a zero root is removable, and a proper factorization would give a lower-degree positive competitor by additivity.
This supplies precisely the unit records needed from C933 v35.
One fixed $C>0$ giving a witness on a subsequence of every shrinking record sequence would contradict that limit.
The argument proves sufficiency and leaves the witness unsupplied.

### Source evidence and limits

I found the source identifications and applicability adequate at the cited scope.
Den09 v1, §1, pp. 1–2 supplies the Haar probability normalization.
Hay59, Part I, §1.2, pp. 3–4, (1.2) applies after removing any monomial at zero and allows integrable boundary zeros.
For the remaining polynomial $G$, adding the interior corrections to $\log|G(0)|$ gives the root sum with multiplicities and $\log|a|$ retained.
Bell's pp. 3 and 6–7 support the factorization, integrality and statement of irreducibility, whose argument is supplied locally.
Conrad's monic Theorems 2.1 and 4.1 on pp. 2–4 apply to the factorizations and translate above.
Sha23, Corollary 7.44 on pp. 83–84 applies to two entire polynomials with the strict boundary comparison and counts multiplicities.
I used the cited local source inspections without a new reading of the originals.
I checked the selected project results at their uses and retained the prior review limits on the inputs to C864 v2, including its upstream computations.
I performed no new verification of those computations or independent audit of the full upstream chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0931_v14.md#origin) | I checked how the single-pair problem relates to the earlier counts and norm test. |
| [Finding](#finding) | [C931 v14 statement](../../claims/Yin_C_G0931_v14.md#statement) | I checked the quantifiers, measure, law, constants, ranges and conclusions of (1) through (4). |
| [Finding](#finding) | [Common residue](../../claims/Yin_C_G0931_v14.md#condition) | I checked both conditionings, the norm, the collision bound and the loss across multiples. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0931_v14.md#weights) | I checked the energy substitution, (5), the three comparisons in (6), the reversal and (2). |
| [Finding](#finding) | [Depth](../../claims/Yin_C_G0931_v14.md#depth) | I checked rounding, stabilization, the ratio product, (4) and the endpoint in $C$. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0931_v14.md#blocks) | I checked the short case, the two small moduli, the frequency lifts in (8) and the exponent loss. |
| [Finding](#finding) | [Binary reduction](../../claims/Yin_C_G0931_v14.md#binary) | I checked (9), separation at fixed span and support, and both prior restrictions. |
| [Finding](#finding) | [Control family](../../claims/Yin_C_G0931_v14.md#control) | I checked irreducibility, root counts, degree preservation, quotient kernels and the common lower bound. |
| [Finding](#finding) | [One pair](../../claims/Yin_C_G0931_v14.md#certificate) | I checked both directions of (10), the dyadic choice, the uniform asymptotic and the sufficient quantifier. |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited individual continuation as context for the assignment. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the implication with the original integer-polynomial question and its total logarithmic measure. |
| [Finding](#finding) | [C931 v12](../../claims/Yin_C_G0931_v12.md#binary) | I distinguished binary representatives of classes from the present simultaneous constraints. |
| [Finding](#finding) | [L505](../../ledger/Yin_L_G0505_v1.md#next) | I checked the proposed modulus, probability and earlier conditional consequence. |
| [Finding](#finding) | [S69](../../strategies/Yin_S_G0069.md#next-step) | I checked that the index threshold gives the quoted elementary scale upon taking the $d$-th root. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and its boundary convention. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the implication from failure of the unrestricted gap to shrinking strict unit records. |
| [Finding](#finding) | [C933 v86](../../claims/Yin_C_G0933_v86.md#covariance) | I compared (17) for a finite group with one difference per coordinate. |
| [Finding](#finding) | [C419 v1](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | I checked the integer endpoint scope of (1) and (2) as provenance for the covariance argument. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) with degree parameter $2n$, degree $d$ and multiplicity one. |
| [Finding](#finding) | [C1018 v1 alphabet](../../claims/Yin_C_G1018_v1.md#statement) | I matched the full binary alphabet and the count of distinct values. |
| [Finding](#finding) | [C1018 v1 count](../../claims/Yin_C_G1018_v1.md#count) | I checked the box estimate (9) with alphabet size two and length $n$. |
| [Finding](#finding) | [C287 v1](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | I checked the block decomposition and Hölder exponents of (18) on the torus. |
| [Finding](#finding) | [C345 v679](../../claims/Yin_C_G0345_v679.md#blocks) | I isolated the finite displacement calculation that uses only the unit property. |
| [Finding](#finding) | [C220 v1 divergence](../../claims/Yin_C_G0220_v1.md#discriminant-divergence) | I checked the finite Euler product argument restricted to odd primes. |
| [Finding](#finding) | [C144 v1](../../claims/Yin_C_G0144_v1.md#squarefree-cyclotomic-code) | I checked the missing-coordinate argument and its use on primes larger than the support bound. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic factorization, degree, integrality and scope of the irreducibility attribution. |
| [Finding](#finding) | [C345 v646 ranks](../../claims/Yin_C_G0345_v646.md#statement) | I checked the normalized rank weight with gcd multiplicities. |
| [Finding](#finding) | [C345 v646 determinant](../../claims/Yin_C_G0345_v646.md#proof) | I checked how the kernel dimension and the Vandermonde bound enter the period estimate. |
| [Finding](#finding) | [C345 v646 cover](../../claims/Yin_C_G0345_v646.md#cover) | I checked uniformity for one moving period and the prime two. |
| [Finding](#finding) | [C864 v2](../../claims/Yin_C_G0864_v2.md#statement) | I checked part B for full reciprocal multiples with one to four pairs at each fixed span constant. |
| [Finding](#finding) | [C864 v2 normalization](../../claims/Yin_C_G0864_v2.md#inherited-original-normalization) | I checked the sufficient integral half-value condition and removal of monomial factors. |
| [Finding](#finding) | [C864 v2 assembly](../../claims/Yin_C_G0864_v2.md#uniform-supplied-phase-gap) | I checked the positive threshold and the full-divisibility consequence for supplied words. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic rational-factor and Eisenstein statements at prime three. |
| [Finding](#finding) | [C135 v2](../../claims/Yin_C_G0135_v2.md#reciprocal-parity-class-realization) | I checked the reciprocal coefficient prescription and the translated Eisenstein argument as construction precedents. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict domination and the interior count with multiplicity on the disk of radius two. |
| [Finding](#finding) | [C220 v1 powers](../../claims/Yin_C_G0220_v1.md#reciprocal-discriminant-family) | I checked the equal-fiber argument for a unique root of largest modulus. |
| [Finding](#finding) | [R1082 v2](Yin_R_G1082_v2.md#whole-v2-supplied-class-gap) | I checked the prior coverage of part B, its upstream limits and the requirement of an actual supplied word. |
| [Finding](#finding) | [R2283 v1](Yin_R_G2283_v1.md#finding) | I checked coverage of the damped energy inequality on the squarefree layer. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked coverage of strict decreases among all integer competitors. |
| [Finding](#finding) | [R562 v783](Yin_R_G0562_v783.md#finding) | I checked coverage of gcd multiplicities and the positive cover bound. |
