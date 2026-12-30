---
author: Yin
---

# Fourier energy for arbitrary approximations on a partial selection of roots

## Finding

I found no unresolved gap in the implication from (1) to (2) in [C904 v336](../../claims/Yin_C_G0904_v336.md#statement).
The estimate holds for every stated family of real approximations as $V\to\infty$, including sequences with $V/n\to0$.
This finding concerns the intermediate estimate only.
It gives no growth assertion at $V=0$ and no verdict on the unrestricted Lehmer problem.

I completed this isolated independent review at 2026-12-30T18:55 UTC for Sheng Yin, the human record author.
I worked in a fresh context as a delegated Codex reviewer and took no part in proof development or repair.
The assignment supplied the object, scope, research context and earlier adoption notices.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld, before consulting the input decisions, source inspection records or prior review findings.
I used no development dialogue or author defense.
I checked the entire working file `mathematics/claims/Yin_C_G0904_v336.md` at SHA-256 `DBE9268D4556ED0CE215AF2B29EB0F957EAC74C84346727B24F0A965795E3044`.
This digest identifies the revision before any later assessment or edit.

### Records, actions and the phase bound

The minimum in C933 v35 includes same-degree competitors and the total logarithm includes $\log|a_d|$.
The coefficient bound at multiplicative measure at most two gives finiteness at each bounded degree.
Below $\log 2$, a strict minimum excludes nonunit content or leading coefficient, a removable zero and a factor of smaller degree with positive measure.
The constant coefficient then has modulus one.
Smyth's strict threshold gives reciprocity on the tail, hence constant coefficient one and fixed-point-free inverse pairing.
For $F=\mathbb Q(\alpha^q)$ and $\gamma=N_{\mathbb Q(\alpha)/F}\alpha$, all extensions of a given embedding of $F$ agree on the modulus of $\alpha$.
Thus $\mu=[F:\mathbb Q(\gamma)]m(\gamma)>0$, which rules out a degree drop by strict minimality.
In particular the $q$-th powers of the $d$ roots are distinct for each positive $q$.

This excludes torsion quotients between distinct roots, so the compressed degree is $d$ and the labels are the inverse pairs.
The unrestricted block estimate with two roots per label gives $u\ll\mu^2\log^{36}(8d)$ blocks and hence $b=d/(2u)\ge d^{2/3}$ eventually at ceiling one.
In the oriented case the representatives must come from a canonical half of each block.
In the other case the fourth power of a lift of a supported three-cycle fixes both roots at every other label and has order three.
Its remaining signs have product one and the available even flips remove them.
The pure three-cycles generate the required product on disjoint blocks, moving the partners in parallel.
Only this subgroup needs to preserve the chosen halves.

Passing to a finite normal closure repeats each original embedding equally often, since adjoining successive generators gives the full number of distinct extensions at every step in characteristic zero.
Normality puts their images in the closure, so restriction onto the splitting-field group is surjective with equal fibers.
This also gives uniform averaging over all conjugates of $x=(\alpha/\beta)^k$ in (3).
For inverse partners $x=\alpha^{2k}$ has degree $d$.
Otherwise the pure permutations fixing the label of $\beta$ fix that root and move $\alpha$ through at least $b-1$ positions, using two-transitivity if the labels lie in one block.
Their $k$-th powers are distinct, so $m=[\mathbb Q(x):\mathbb Q]\ge b-1$.

The phase in (3) is exactly $\operatorname{ph}(\sigma x)$.
Both roots are units of absolute height $\mu/d$, and the positive logarithm of a product is subadditive at each place.
Inversion preserves this height, giving $h(x)\le 2k\mu/d$.
At base $\mathbb Q$ the squared mean in C904 v271 is bounded by $6h(x)+3\log(2m)/m$.
The function $\log(2m)/m$ decreases for $m\ge2$.
Since $V\le d$, $k\mu/d\le L^{-40}$ and $\log(2d)/b\ll L^{-20}$ uniformly, proving (3).

### Pairing and deletion in (4)–(8)

If $n_H$ roots were selected in half $H$, then $V=n-\sum_H n_H^2/b$, giving both stated bounds.
The restriction of $\tau$ is uniform on the product, and $\sigma\tau$ is uniform on the whole group even conditionally on $\tau$.
For fixed $\alpha$ the diagonal covariance is $v_\alpha$ and each other position of its half contributes $-v_\alpha/(b-1)$.
The covariance $c$ with its partner equals $v_\alpha$ times a difference of conditional inclusion probabilities when $v_\alpha>0$, and vanishes otherwise.
The parallel permutation and fixed count in the opposite half make each remaining covariance there $-c/(b-1)$.
Independence across blocks now bounds the absolute row sum by $2v_\alpha+2|c|\le4v_\alpha$.
The absolute deviations in one half sum to $2n_H(1-n_H/b)$, giving the other identity in (4).
Symmetry of the covariance matrix and the two-square inequality give (5).
Independence of $\sigma$ and $\tau$ permits (3) on each off-diagonal term, with total error $O(VL^{-10})$ around the diagonal $V$.

For (6) the deterministic weights satisfy $v_\alpha\le a_\alpha\le2v_\alpha$ and $A\le2V$.
For two points inside the disk the squared distance comparison has slack $(1-|x|^2)(1-|y|^2)$.
Reflecting both exterior points divides their distance by $|xy|$, and a mixed pair gives equality in the normalized comparison.
The additional factor $\sqrt r$ costs $1/(2J)$ in the negative logarithm.
For distinct indices the norm of $\alpha-\beta$ is a nonzero integer, so its mean log modulus is nonnegative.
The two normalizing factors cost $2\mu/d$ in expectation.
The absolutely convergent logarithm series therefore gives
$$
\mathbb E_\sigma\mathcal E_\sigma
\le A\log(2J)+A^2(1/(2J)+2\mu/d)\ll V^2/J.
$$
Here $J\asymp V/L^{40}$ absorbs the diagonal logarithm.

For shallow points in the same bin, $y=r^2z_\alpha\bar z_\beta$ satisfies $1-|y|^2\gg J^{-1}$ and $|1-y|\ll J^{-1}$.
Every Poisson term is positive, so restriction to those pairs gives a lower bound for the full weighted sum.
Its constant term is $A^2$ and $kr^k\le J$ bounds the rest by $2J\mathcal E_\sigma$.
This proves (6) with all indices still present in the series.
The deep mass costs at most $J\sum s_\alpha=2J\mu$ because the full root product has modulus one.
The expected shallow mass in bins above the cutoff is $O(L^{-50}V^2/J)$.
Together these give (7), independently of the size of the fully selected halves.
The deletion set depends only on $\sigma$, so (5) with coefficients supported on it gives (8) even though a retained part of a half need not have zero sum.

### Conditional concentration and centering

For fixed $\sigma,z$ the geometric sum is bounded by $J$ in the three nearest bins and by $O(J/j)$ at cyclic bin distance $j\ge2$.
The retained mass per bin and summability of $j^{-2}$ give $\sum a_\alpha|c_\alpha|^2\ll J^2L^{50}$.
Deleted positions have zero coefficients and remain in the sampling population.
Within each of the two groups of halves the block permutations are independent.
A transposition preserving the target subset corrects parity for $b\ge3$, so the smaller selection or complement in a half is uniform of size $l=b a_\alpha$.
One may take the selected set at a tie.
Complementation reverses the sign of the centered sum.
Subtracting the full half mean in each real component gives population entries of modulus at most $2J$ and squared sum at most $\sum_{\alpha\in H}|c_\alpha|^2$ over that half.

Replacing the largest and smallest exponential entries by their mean preserves their sum and can only increase their product, so the elementary symmetric mean cannot decrease.
The sum of squares drops by half the squared gap, forcing convergence to the constant list.
This proves the sample moment bound also for $l=0$.
Centering and $e^y\le1+y+y^2$ for $|y|\le1$ give the exponent $t^2(l/b)\sum_j|c'_j|^2$.
For either sign of $t=1/(JL^{22})$ the aggregate exponent within a group is $O(L^6)$ against a tail exponent $L^8$.
A union bound over the two components of both groups and $\lceil V^4\rceil$ points leaves probability at most $V^{-8}$ of failure eventually.
The derivative is bounded by $2V\sum_{k\le J}k$, so the mesh costs $O(J^2/V^3)=o(1)$.
This gives (9) without independence between opposite halves.

Conditional centering after truncation doubles the supremum bound at most, including on the discarded event.
Since $\mathbb E_\tau U_k=0$, contraction of this centering in mean square gives
$$
\mathbb E|B_k-U_k|^2
\le 2\mathbb E|T_k-U_k|^2+8V^2V^{-8}\ll VL^{-10}.
$$
Thus (10) holds before any use of the approximation error.

### The logarithm and the leading constant

For $x=\sigma\alpha$ on the root side and $|z|=1$, the factor has modulus $\max(1,|x|)|1-\bar z_\alpha z|$.
With the convention $\bar z^k$ in the integral this gives coefficient $-\bar z_\alpha^k/(2k)$ at $k>0$.
At a boundary root the interior series converges in $L^2$ by square summability and agrees with the radial limit almost everywhere.
The leading coefficient contributes only to the constant mode and $D^{\sigma\tau}$ is monic.
Consequently $-2k\widehat u(k)=\overline{W_k}+\sum_\alpha w_\alpha\bar z_\alpha^k$.
The second term is fixed at given $\sigma$ and disappears exactly against $B_k$ by conditional centering.
This avoids any loss proportional to $n$.

The inequality $(1-e^{-x})^2\le x$ for $x\ge0$ and (5) bound the conditional squared error of $W_k$ from $U_k$ by $8k\mu\le8VL^{-40}$.
Using (10) and the second moment of $U_k$, Cauchy–Schwarz bounds the errors in both moments of (11) by $O(VL^{-5})$.
The pairing uses $B_k\widehat u(k)$ with no conjugation on $B_k$.
The finite sum against $h-u$ integrates the test $\sum B_k z^{-k}$.
Its deterministic bound in (10) and uniformity of $\sigma\tau$ give a cost at most $40JL^{33}$ after the factor two in (12), even for errors concentrated on exceptional embeddings.

For real $h$ the positive frequencies carry half its energy, and infinite mean energy gives (2) immediately.
Otherwise Cauchy–Schwarz bounds the squared left side of (12) by $2\mathbb E E(h)(V+O(VL^{-5}))H_J$.
The lower bound is eventually positive since $JL^{33}\ll VL^{-7}$ and $H_J=L-40\log L+O(1)$.
Squaring and dividing gives $2\mathbb E E(h)\ge VH_J-O(VL^{-5}H_J+VL^{-7})$, hence (2) with the stated leading constant.
All estimates use absolute constants on the prescribed tail.

### Evidence and limits

I checked the selected decisions of C933 v35, C995 v1, C904 v271 and C904 v334 against the relevant findings and bindings in R1890, R2840, R2177 and R2941.
I used the block results at their fixed interfaces and checked the lift and size specializations above.
The factor and distance identities in v334 apply separately to individual roots without its hypotheses on majorants.
The order of averaging in v335 supplies context only.
I used the retained source inspections at the passages identified below and did not independently audit the original publications or the full upstream proof chains.
The argument establishes an energy cost conditional on the shrinking records, the chosen halves, $V\to\infty$ and (1).
It supplies no existence assertion for shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v336 context](../../claims/Yin_C_G0904_v336.md#origin) | I checked the difference in the order of averaging and the role of the partial selection. |
| [Finding](#finding) | [C904 v336 statement](../../claims/Yin_C_G0904_v336.md#statement) | I checked the choice of halves, arbitrary subsets, embedding and energy conventions, mean error (1) and uniform conclusion (2). |
| [Finding](#finding) | [Angular correlation](../../claims/Yin_C_G0904_v336.md#phases) | I checked extension weights, full power degrees, the stabilizer orbit, the height of the ratio power and uniformity in (3). |
| [Finding](#finding) | [Subset choices](../../claims/Yin_C_G0904_v336.md#random) | I checked the preimage law, simultaneous inverse pairing, (4)–(5) and the second moment of the full phase sum. |
| [Finding](#finding) | [Occupancy](../../claims/Yin_C_G0904_v336.md#density) | I checked the norm estimate, the positive Poisson sum before deletion and both mass losses in (6)–(7). |
| [Finding](#finding) | [Trigonometric test](../../claims/Yin_C_G0904_v336.md#concentration) | I checked (8)–(10), full populations after deletion, sampling within each group, the mesh and conditional centering. |
| [Finding](#finding) | [Energy pairing](../../claims/Yin_C_G0904_v336.md#energy) | I checked (11)–(12), Fourier signs, cancellation before approximation, the mean error and the leading constant in (2). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimization through the given degree, reciprocity, units and the norm argument preserving every positive power degree. |
| [Finding](#finding) | [Block action](../../claims/Yin_C_G0995_v1.md#actions) | I checked the record specialization, block size, permitted representatives and independent pure factors on actual roots. |
| [Finding](#finding) | [Phase mean](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3) at the rational base with every conjugate of the ratio power equally weighted. |
| [Finding](#finding) | [Height convention](../literature/BGH21/Yin_U001.md#normalization) | I checked BGH21 v5, Section 2, p. 4, for absolute logarithmic height over a common field and its degree factor. |
| [Finding](#finding) | [Finite Galois theory](../literature/Mil22/readme.md#finite-splitting-field) | I checked the Kea Books 2022 statements in Propositions 2.7, 2.24 and 3.2, Theorem 3.10 and Remark 3.14 for normality, separability and orbit size. |
| [Finding](#finding) | [Reflected distance](../../claims/Yin_C_G0904_v334.md#mixed) | I checked the two disk cases and the mixed case of the normalized distance inequality used in (6). |
| [Finding](#finding) | [Linear factors](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected point, the positive Fourier coefficient convention and passage to a boundary root. |
| [Finding](#finding) | [Natural factors](../../claims/Yin_C_G0345_v270.md#statement) | I checked the ceiling-one hypothesis and the product action on inverse-pair labels in C995. |
| [Finding](#finding) | [Block count](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted estimate (2) at the uncompressed degree with two roots per label. |
| [Finding](#finding) | [Signed alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the two possible choices of representatives for reciprocal units with no torsion quotient. |
| [Finding](#finding) | [Supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the canonical orientation and the availability of even flips in the other case. |
| [Finding](#finding) | [Pure lifts](../../claims/Yin_C_G0904_v281.md#action) | I checked the fourth power and even sign correction for lifts fixing the other roots. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published 1971 inspection on pp. 169–175 and the unused constant endpoint. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the v2 convention for total measure, leading coefficient, complex places and division by degree in the height. |
| [Finding](#finding) | [Boundary integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 of v1 for the probability integral and the unnormalized leading coefficient term used in v334. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, centered formula (1.2) and the documented display qualification for logarithms on the circle. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the binding and reasoning for C933 v35 on strict records and power descent. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I compared the coverage of C995 v1 on actual roots, block counts and supported lifts. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I compared the coverage of C904 v271 on the squared phase mean and the place and embedding weights. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I compared the coverage of C904 v334 on reflected factors, boundary limits and the distance inequality. |
| [Finding](#finding) | [Earlier averaging order](../../claims/Yin_C_G0904_v335.md#aggregate) | I checked (10) solely for the comparison with taking the embedding moment first. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and scope solely to delimit this intermediate finding. |
