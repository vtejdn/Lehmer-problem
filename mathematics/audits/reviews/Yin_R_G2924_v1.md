---
author: Yin
---

# Independent review of the fiber cut in C933 v247

## Finding

At 2026-12-30T17:10 UTC I found **no mathematical gap** in (1), (2) or the resulting deficit comparison in [C933 v247](../../claims/Yin_C_G0933_v247.md#statement).
I reviewed the entire 7,506-byte working candidate with SHA-256 `DD38EAD08CEAAE0D6B0AF062C6692C159679101B8B281F5B7E81BEE6B3D53067`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing the proof.
The assignment supplied the fixed candidate, the questions to check, the Task context and earlier adoption references.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant input decisions, earlier findings and local source records.
I used no development dialogue, author defenses or private materials.
This finding covers the intermediate claim alone and gives no Task verdict.

### The layer identities and the choice of cut

Galois conjugation preserves the fiber sizes, so the layers, both sides of the cut and each difference of nested layers are invariant sets of units.
The monic evaluation product for disjoint sets is a nonzero rational integer by invariance and integrality.
This proves the lower bound for $R$, including zero for an empty side.
Each image $y$ occurs in exactly $r_y$ layers, giving $\sum_l n_l=n$ and $\sum_l m(F_l)=p\mu$.
In the ordered completion identity of v238 the extra product $Q$ is a nonzero integer.
The entropy of the layer proportions is at least the average of $\log r_y$ with weights $r_y/n$, since those proportions mix the uniform laws on the first $r_y$ indices.
The chord inequality $\log r_y\ge (r_y-1)\log p/(p-1)$ absorbs the within-fiber contribution.
Thus $\sum_l A(F_l)+\log|Q|\le A(T)$ holds also for $p=2$ and for an entirely torsion list, without forming a distribution on an empty nontorsion part.
Squarefreeness applies to the cyclotomic factors throughout.

The squared Vandermonde bound gives $A(T)\ge-2n\mu$ and $A(F_l)\ge-2n_l p\mu$, with the degree one and empty conventions respected.
Hence $X\ge4+2p\mu$, $H_l\ge(4+2p\mu)n_l$ and $\sum_l H_l\le nX$.
For the minimizer over the prescribed nonempty set,
$$
 B j H_j \le \sum_{i\in\mathcal J}\frac{iH_i}{i}\le nX .
$$
This works for every $B>0$, including $\mathcal J=\{p\}$ with $B=1/p$.
An empty $F_j$ gives an empty $T_j$ and settles (1).

### The common depth within each pairing

For $n_l>0$ the choice $v=1/n_l$ lies in $(0,1]$.
The integral of rank-one forms and the rank-one term in C147 v272 (7) give positivity for each radial matrix, and conjugation by the angular phases preserves it.
The weights $e^{-2kv}/k$ are summable for every such $v$, so the real logarithmic kernel in v236 defines a positive semidefinite form on all real vectors.
The diagonal estimate follows from $1-e^{-2v}\ge v/2$, and the off-diagonal comparison costs $v$ because $|1-e^{-2v}\xi|^2\ge e^{-2v}|1-\xi|^2$ for $|\xi|\le1$.

Write $z=|Z|>0$ and use the absolute discriminant of the monic product on $Z$ in (3).
This formula also makes sense for a noninvariant subset, and the proof uses it only on invariant layers.
The maximum of two log radii is bounded by the sum of their positive parts.
Summing the ordered entries gives
$$
 \mathcal Q_l(\mathbf1_Z)
 \le A(Z)+z\log(n_l/z)+z\log 2+
       \frac{z(z-1)}{n_l}+2(z-1)p\mu .
$$
The empty vector has zero cost.
For $Z=F_j$ and $l<j$ this gives $b_{lj}\le H_j+n_j\log(n_l/n_j)$ at the depth of $F_l$, including equality of the two layers.
Taking $Z=F_l$ gives $a_l\le H_l$.
Thus $\sum_{l<j}a_l\le nX$ and $\sum_{l<j}b_{lj}\le nX/B+n/e$ by $t\log(1/t)\le1/e$ for $t=n_j/n_l$.

The disjoint pairing costs at most $n_j(n_l-n_j)/n_l+n_l p\mu$ in depth and positive radii.
Rearranging the entry bound gives the minus sign in (4), and the negative pairing equals $b_{lj}-\langle\mathbf1_{F_l},\mathbf1_{F_j}\rangle_l\le b_{lj}+\sqrt{a_l b_{lj}}$.
Both vectors use the same form for each $l$.
Only the resulting scalar estimates are combined across depths.
For $r_y<j\le r_{y'}$ completing the second fiber gives exponent $r_y$, precisely the number of occurrences of $y$ below the cut.
The restricted ordered collection is invariant, so its extra factors have nonnegative total log modulus.
This proves the upper comparison with the sum of layer resultants with no factor of two.
Scalar Cauchy–Schwarz bounds the sum of square roots by $n\sqrt{X(X/B+1/e)}$.
Splitting this square root and using $X\ge1+p\mu$ absorbs both $\sqrt X$ and $1+p\mu$ into the last term of (1).
The term $X/B$ remains available even when $B<1$.

### Counting at the specified prime scale

For fixed $0<a<b<1/2$ the rounded interval eventually lies in $[2,p]$ and has $B\sim(b-a)\log p$.
The prime scale gives $p\mu=o(1)$, so $E(T)=O(M)$ and $M\to\infty$ yield $X=O(M)$ and the bound $o(nM)$ in (1).
The count concerns the full product $Q$ over distinct images, including pairs on the same side of this cut.

Eventually $p$ is odd and $2\le l=r_y\le p^b$ implies $l<p/2$.
For $ul+wp=1$, the unit $\beta_y=(\prod_{x^p=y,\ x\in\Omega}x)^u y^w$ is fixed by the stabilizer of $y$ and satisfies $\beta_y^p=y$.
The factors $1-x/\beta_y$ with $x\ne\beta_y$ in the fiber give a product in $\mathbb Q(y)$ of valuation $k/(p-1)$, where $k=l-1$ or $l$ according as $\beta_y$ belongs to the fiber or lies outside it.
With $v(p)=1$, the positive integer $e_y k/(p-1)$ forces $e_y\ge(p-1)/l$.
The inertia stabilizer index is $e_y$ by the local tower formula even for a nonnormal intermediate field.
In v238 (9), simultaneous residue-field powering increases the depth of the difference until comparison with the original elements gives $v(\beta_y-h\beta_y)\ge1/e_y$.
Together with the twist depth $1/(p-1)$ this bounds each additional valuation below by $1/\max(e_y,p-1)$.

Each of the $e_y-1$ other images gives $l(p-l)$ occurrences because equal sizes require completion of the second fiber.
The ordered pairs are distinct as the first image varies, and all uncounted factors are integral at this place.
Per original point the contribution to $v(Q)$ is at least
$$
 \frac{(p-l)(e_y-1)}{\max(e_y,p-1)}
 \ge \frac p4\min\left(1,\frac{e_y}{p-1}\right)
 \ge \frac p{4l}.
$$
Here $e_y\ge2$ eventually, including the case $e_y>p-1$.
Since $Q$ is a nonzero rational integer, $v(Q)\log p\le\log|Q|\le A(T)+2np\mu=O(nM)$.
The stipulated $p\asymp\mu^{-2/3}L$ gives
$$
 \frac{p^{1-b}\log p}{M}\asymp \mu^{-(1-2b)/3}L^{1-b}\longrightarrow\infty .
$$
Hence the count is $o(n)$ uniformly over this interval, including all of $S_j\setminus S$ for the selected $j$.

The union identity adds $n$ times the entropy of the two degree fractions to $A(S_j)+A(T_j)$ and subtracts $2R(S_j,T_j)$.
This gives the stated one-sided comparison even with an empty part.
I read the measure qualification as saying that the proof requires no $o(\mu)$ bound on $m(S_j\setminus S)$.
The count alone gives no such relative estimate, and the argument supplies no example of failure.
The choice depends on the layer deficits, so (2) carries no guarantee for a prescribed adjacent pair.

### Source evidence

I found the local source evidence sufficient for the conventions and established inputs used here.
I checked the cited passages in the source records at the scopes below without reauditing the original works.
The selected decisions for v236 and v238 identify R2908 and R2911 respectively.
Their recorded SHA-256 values match the mathematical prefixes of the current files through the final newline before the blank line preceding each assessment history.
I rechecked the kernel and arithmetic arguments at the scope used here, including the stronger count obtained from the valuation denominator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v247 statement](../../claims/Yin_C_G0933_v247.md#statement) | I checked the polynomial class, quantifiers, uniform constant, both estimates and the deficit consequence. |
| [Finding](#finding) | [C933 v247 kernel](../../claims/Yin_C_G0933_v247.md#kernel) | I checked (3) and (4) at the outer layer depth, including the nested error and the sign of the pairing. |
| [Finding](#finding) | [C933 v247 layers](../../claims/Yin_C_G0933_v247.md#layers) | I checked harmonic minimization, empty layers, restricted completion and the scalar sum for every positive $B$. |
| [Finding](#finding) | [C933 v247 scale](../../claims/Yin_C_G0933_v247.md#scale) | I checked the single-place count, the prime scale, the common cut and the entropy comparison. |
| [Finding](#finding) | [C933 v247 question](../../claims/Yin_C_G0933_v247.md#origin) | I checked that the choice follows the prime and may depend on the layer deficits. |
| [Finding](#finding) | [C933 v241 comparison](../../claims/Yin_C_G0933_v241.md#statement) | I checked the exceptional pairs in (3) solely as context for the distinction from a prescribed pair. |
| [Finding](#finding) | [C933 v236 kernel](../../claims/Yin_C_G0933_v236.md#radii) | I checked positivity and the two entry bounds for arbitrary distinct nonzero points. |
| [Finding](#finding) | [C147 v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | I checked the rank-one decomposition in (7) underlying v236. |
| [Finding](#finding) | [C933 v238 conventions](../../claims/Yin_C_G0933_v238.md#statement) | I checked the total measure, absolute discriminant and empty product. |
| [Finding](#finding) | [C933 v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked the multiplicity sums and the entropy argument for all roots. |
| [Finding](#finding) | [C933 v238 completion](../../claims/Yin_C_G0933_v238.md#completion) | I checked the ordered product, invariant restrictions, tie rule and bounds from (6) and (7). |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the distinguished root, the twist valuation and the individual contributions behind (8). |
| [Finding](#finding) | [C345 v728 orbit count](../../claims/Yin_C_G0345_v728.md#weights) | I checked the inertia subgroup index in the tower at the chosen place. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant normalization in the record for arXiv v1, Section 2. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable natural logarithm convention of arXiv v1, Section 1. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant and the Vandermonde estimate in arXiv v2, Section 9 (33). |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked that Theorem 5.10 gives transitivity on primitive prime-order roots over the rationals. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the inertia and restricted value group conventions in the record for Tags 09EC, 09ED and 09E8. |
| [Finding](#finding) | [R2908](Yin_R_G2908_v1.md#finding) | I compared the prior kernel check and its binding to v236 after forming my findings. |
| [Finding](#finding) | [R2911](Yin_R_G2911_v1.md#finding) | I compared the prior layer, completion and inertia checks and their bindings to v238 after forming my findings. |
