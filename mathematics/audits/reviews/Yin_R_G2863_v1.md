---
author: Yin
---

# Independent review of the Mahler gap for two integral Szegő outputs

## Finding

At 2026-12-30T11:01 UTC I found no mathematical gap in the full statement and proof of [C999 v10](../../claims/Yin_C_G0999_v10.md#statement).
I reviewed all 11,840 bytes of the working file `mathematics/claims/Yin_C_G0999_v10.md` at SHA-256 `23C56491ED75F57352E8ED581DF707410F9C6B5A7EFFB6335196C857FCF293D9`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I received the fixed candidate, the mathematical scope, the requested checks and the main agent's startup information.
I formed my initial findings from the candidate and the needed mathematical bodies with assessment histories withheld and without proposer dialogue or defenses.
I then checked the relevant decisions, selected findings, bindings and local source evidence.

### Boundary specialization

The elementary symmetric functions have diagonals $\binom Nj z^j$, so the symmetric multiaffine polarization is unique and evaluation at the $a_l X$ gives exactly the unsigned composition.
The equal partial derivatives on the diagonal sum to $Q'$, giving (3) by affinity.
A boundary assignment always starts with $m\ge2$ because an interior slot remains.

For a root $w$ of $Q$ the transformed factor is $(u-w)t-\mathrm i(u+w)$.
It is a nonzero constant for $w=u$ and has real zero $\mathrm i(u+w)/(u-w)$ otherwise, since both $u$ and $w$ have modulus one.
Distinct finite roots stay distinct under this change of variable.
The identity $(t+\mathrm i)z'=u-z$ gives the asserted derivative formula.
When $e=m$ the new diagonal vanishes identically.
For $d=m-e>0$ the transformed polynomial is a constant times a real polynomial of degree $d$.
If there are $s$ distinct finite roots, their inherited derivative multiplicities sum to $d-s$.
Rolle's theorem supplies at least one root in each of the $s-1$ open gaps, exhausting degree $d-1$ and making all these new roots simple.
This includes $d=1$, when the derivative is a nonzero constant.
The change of variable has nonzero derivative at every finite real point, so these multiplicities transfer unchanged.
At $u$ the first nonzero Taylor coefficient is multiplied by $1-e/m$.
This accounts for exactly $m-1$ roots and proves the propagation rule even for a pure power centered away from $u$.

Immediately before the first zero diagonal the root $v$ has order $m\ge2$.
Tracing backwards, each earlier assignment at $v$ preserves this order and each other assignment adds one to the order being traced.
A new simple root cannot enter this count.
If $h_v$ earlier assignments were at $v$, then $e_v=m+(N-m-h_v)=N-h_v$ and $b_v\ge h_v+1$, giving $e_v+b_v>N$.
Uniqueness of polarization makes a zero diagonal sufficient for vanishing of the specialized polynomial in all remaining slots.
If all boundary steps survive, every interior assignment preserves nonvanishing in the open disk.
Indeed for $|z|<1$ the closed disk $|zw-1|\ge |w|$ contains zero and each $w=1/(z-\gamma)$ from a root $|\gamma|\ge1$.
The average padded with zeros stays in the disk, whereas $1/(z-u)$ lies outside for $|u|<1$ and $z\ne u$.
At $z=u$ the value is $Q(u)\ne0$.
This also covers the last slot and the case with no boundary slots.

### Exact order and the common point

Comparing Taylor coefficients on the diagonal gives the divisor $j!\binom Nj=(N)_j$ in (4).
For $q=e+b-N>0$, degree $j>e$ in the shifted slots forces at least $q+1$ vanishing factors.
At $j=e$ only the choices taking all $N-b$ nonvanishing factors and $q$ of the other $b$ contribute to order $q$.
They have the same nonzero leading product since each vanishing factor has slope $v/z_0$.
Their sum gives the stated binomial coefficient, including $e=N$ and $q=b$.
Two strict excesses are impossible since $\sum_v(e_v+b_v)<2N$.
The necessity argument excludes even a simple zero when the largest sum equals $N$.

Positive measure and monicity give $\rho>1$.
Reciprocity supplies both extreme circles, so there is an interior argument at every point of the smaller circle.
For each root $\alpha$ on that circle the corresponding boundary value is $-z_0/\alpha$, an injective function of $\alpha$ preserving the counts.
Choose $z_0$ of maximal multiplicity $b_*$ there before choosing an embedding or a kernel.
It is algebraic, nonzero and nontorsion.
Every kernel with two or more distinct roots has $e_v\le N-1$, giving output order at most $b_*-1$ at this same point.
The symmetric binomial coefficients preserve reciprocity, and inversion preserves orders at nonzero points.
For a kernel with at least two distinct roots, (2) excludes zeros anywhere on either extreme circle when all extreme roots of $R$ are simple.
In the degree six example the smaller root has three slots at $-1$ and three interior slots, giving order $4+3-6=1$.

### An occupied internal even index

The two end coefficients are one in all three entries.
Each embedding preserves distinctness and rank, so the relation has full support and its coefficients sum to zero.
Equality of two entries in one coefficient forces equality of all three there.
A real pure power has root $1$ or $-1$ and gives multiplier one at the occupied even index.
For any internal index $l$, equality in modulus for the subset average forces every product to coincide.
For any two slots one can choose $l-1$ common slots among the other $N-2$ and cancel their product.
Thus the kernel is pure, and the only possible outputs from pure kernels are $R$ and $R(-X)$.
Consequently a pure kernel at even one embedding contradicts distinctness.

If the gap failed in this branch we could select $0<m(R)\to0$ with all data varying.
These are exactly the arithmetic hypotheses of C999 v9 (2), including those inherited from v7.
At the first occupied positive position the two real normalized multipliers are distinct and strictly inside $(-1,1)$.
The smaller deficit from one divided by the larger lies in $(0,1)$ and gives the local affine parameter on the entire line.
The norm estimates in v7 concern the two fixed algebraic integers $r_q-[X^q]B_i$ and their difference, where $q$ now denotes the first occupied positive index.
Together with the bounds on $T_{i,v}$ and $\log^-T_{i,v}$, the mean logarithmic bounds in v7 give $\mathbb E_v W_v=O(1)$ in v9 independently of the field degree.
Local permutations preserve the triple maximum.
Both members of a complex pair count in the average over the $[k:\mathbb Q]$ embeddings, and at every finite prime the coefficient maximum is one by integrality and the constant term.
Thus the original pair satisfies $0\le m(R)\le T(B_1,R)\le T(R,B_1,B_2)\le H$ eventually for one absolute $H$, before any cancellation.

With $F=B_1$ and $G=R$, every embedding has positive pole order at $z_0$ by (5).
This gives the positive minimum required by C904 v309 (8), allowing different pole orders and different common factors.
Galois conjugation permutes the embeddings as it moves the point, so the maximum pole multiplicities are Galois invariant.
They are bounded by the multiplicities of $R$ since $R$ is rational.
The monic product with these multiplicities and its complementary factor in $R$ have rational coefficients that are algebraic integers.
Thus $P_{\max}$ is nonconstant and divides $R$ integrally.
The quotient has nonnegative measure, so $m(R)\ge m(P_{\max})\gg(1+H)^3 e^{-36H}$ contradicts the sequence.

### No occupied internal even index

Write $D$ for the monic gcd of $R(X),R(-X),1+X^N$.
It has measure zero since it divides $1+X^N$.
The three quotients are nonzero integer polynomials with unit common gcd and still satisfy the full rational relation with coefficients $1,1,-2$.
Reflection preserves measure, so the sum in C345 v1036 (1) is exactly $2m(R)$.
This gives the asserted alternative with $\epsilon/2$, including $N=2$.
With no odd term the input is $1+X^N$ itself.
Otherwise the odd coefficients distinguish $R$, $R(-X)$ and $1+X^N$, and the identity gives rank two.
For even $N$ the real monic reciprocal circle kernels $(1-X)^N$ and $1+X^N$ give $R(-X)$ and $1+X^N$, respectively.
Taking the smaller of the two branch bounds gives an absolute gap.
The padding conclusions follow because integral padding has nonnegative measure and the sums stay positive and tend to zero whenever the padded inputs meet the stated hypotheses.

### Evidence and limits

For all nine input Claim versions in the bindings I matched the mathematical text before assessment history, with LF endings and one final LF, to the hash in the selected independent finding.
I checked the selected proved decisions and used [R2858](Yin_R_G2858_v1.md#finding) and [R2862](Yin_R_G2862_v1.md#finding) for the arithmetic mean and joint height, [R2861](Yin_R_G2861_v1.md#finding) for the varying pole orders and [R2619](Yin_R_G2619_v1.md#finding) for the rational three-line bound.
The uniform-order hypothesis of C904 v309 (7) and the bounded length estimate for its (3) are unnecessary here.
I checked the input interfaces without repeating every upstream proof.

I found adequate source evidence for the normalization used here.
I accept the local Den09 U001 inspection of Deninger, arXiv:0905.0604v1, Section 1, pages 1–2, for the one-variable formula with natural logarithms, probability arclength, leading coefficient, multiplicities and integrable circle zeros.
The questioned identification with normalized Weil height is unused.
I did not reopen the original literature or audit its proofs.
This intermediate review establishes the gap under the two-output hypotheses and leaves their availability for general inputs open.
It gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v10 context](../../claims/Yin_C_G0999_v10.md#origin) | I checked the change from distinct boundary points to repeated directions and the role of a common pole. |
| [Finding](#finding) | [C999 v10 statement](../../claims/Yin_C_G0999_v10.md#statement) | I checked all quantifiers, the composition, the absolute alternative and both padding consequences. |
| [Finding](#finding) | [C999 v10 boundary](../../claims/Yin_C_G0999_v10.md#boundary) | I checked the circle transformation, multiplicities under differentiation, the first zero diagonal and the remaining interior slots. |
| [Finding](#finding) | [C999 v10 order](../../claims/Yin_C_G0999_v10.md#order) | I checked the Taylor normalization, strict threshold, uniqueness and noncancellation of the leading term in (2). |
| [Finding](#finding) | [C999 v10 poles](../../claims/Yin_C_G0999_v10.md#poles) | I checked the choice before all embeddings, both radii, tied roots, (5) and the repeated-root example. |
| [Finding](#finding) | [C999 v10 even index](../../claims/Yin_C_G0999_v10.md#even) | I checked the affine relation, exclusion of both pure powers, uniform height, common pole and integral divisibility. |
| [Finding](#finding) | [C999 v10 missing even indices](../../claims/Yin_C_G0999_v10.md#odd) | I checked the gcd, the rational relation, both kernels, rank and the two branch bounds. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic root formula and its agreement with the circle integral in Section 1 of the preprint. |
| [Finding](#finding) | [C917 v193](../../claims/Yin_C_G0917_v193.md#operators) | I checked the unsigned binomial normalization and the kernel convention in (2). |
| [Finding](#finding) | [C999 v6](../../claims/Yin_C_G0999_v6.md#polarization) | I checked uniqueness, evaluation and the one-slot identity (3) for arbitrary specialization. |
| [Finding](#finding) | [C999 v2](../../claims/Yin_C_G0999_v2.md#composition) | I checked the convex disk argument for successive interior specializations, including a drop in degree. |
| [Finding](#finding) | [C999 v8 statement](../../claims/Yin_C_G0999_v8.md#statement) | I compared the simple extremal case of (1) with the padded irreducible hypotheses. |
| [Finding](#finding) | [C999 v8 radii](../../claims/Yin_C_G0999_v8.md#radius) | I checked the distinct boundary directions and reciprocal exclusion used for comparison. |
| [Finding](#finding) | [C999 v7 arithmetic hypotheses](../../claims/Yin_C_G0999_v7.md#statement) | I checked the occupied even position, unrestricted kernels across embeddings and the mean estimate (1) incorporated in v9. |
| [Finding](#finding) | [C999 v7 local order](../../claims/Yin_C_G0999_v7.md#inputs) | I checked the strict deficits and the affine parameter at the first occupied position. |
| [Finding](#finding) | [C999 v7 averages](../../claims/Yin_C_G0999_v7.md#norms) | I checked which fixed coefficient differences enter the norms and how they control local ordering costs. |
| [Finding](#finding) | [C999 v9](../../claims/Yin_C_G0999_v9.md#statement) | I checked every hypothesis and the uniformity of (2) along the proposed sequence. |
| [Finding](#finding) | [C999 v9 average](../../claims/Yin_C_G0999_v9.md#signs) | I checked the return to the original outputs, local permutations and the full height average. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the uncancelled joint height in (1), the embedding weights and the finite maxima. |
| [Finding](#finding) | [C904 v309 conventions](../../claims/Yin_C_G0904_v309.md#statement) | I checked the height bound and the field and variable conventions carried into the pole estimate. |
| [Finding](#finding) | [C904 v309 pole bound](../../claims/Yin_C_G0904_v309.md#orders) | I checked the signed order, positive minimum, maximum multiplicities and exact lower bound in (8). |
| [Finding](#finding) | [C904 v309 order comparison](../../claims/Yin_C_G0904_v309.md#minima) | I checked how (9) permits different minimizing embeddings for the two lists. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the use of a positive minimum and the divisibility comparison for (8). |
| [Finding](#finding) | [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) | I checked the gcd and rational coefficient conditions of (1) and the unscaled sum of the three measures. |
