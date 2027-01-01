---
author: Yin
---

# Independent review of relative discriminants on unions of conjugate factors

## Finding

I found no mathematical gap in (1)–(11) of [C933 v254](../../claims/Yin_C_G0933_v254.md#statement), including the uniformity in the support, the projected indices and the valuations at every prime.
The equivalence in (4) leaves divergence of the minimum over unions open for unbounded $s$.
This intermediate review makes no Claim assessment or Task decision.

I completed this review at 2027-01-01T22:39 UTC for Sheng Yin, the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 33,843-byte working file `mathematics/claims/Yin_C_G0933_v254.md` with SHA-256 `0F1DAB540100E8AE63B367DA86C424EF26886C44A89A46A2F9B5D28942C73B95`.
This digest identifies the reviewed revision only.
The assignment supplied the objective, the fixed input, the questions to test and the adoption of C933 v253 at its stated scope.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then compared the selected decisions, the applicable earlier findings and the cited local source evidence with the uses below.
I received no prior verdict on v254, proof-development dialogue or author defense.

### Weighted minors and normalization

Removing a power of $X$ leaves the circle integral unchanged and gives a polynomial nonzero at the center.
The interior corrections in Jensen's formula cancel the negative root logarithms, including multiplicities, and the integrable boundary logarithms give zero correction.
This retains $\log|c|$ even for constants.
Each complex embedding extends with multiplicity equal to the relative degree by separability, so for algebraic integers the height is the mean positive logarithm, with $h(0)=0$.
For a nonzero algebraic integer the mean log modulus is the log absolute norm divided by the field degree.

Monic division gives integral remainders for every column exponent, including those beyond the two windows of v253.
The first $k$ columns have nonzero Vandermonde determinant even with a zero node.
Thus the same $b_J$ are nonzero at every embedding.
Writing $\lambda_J=\prod_{j\in J}\lambda_j$, each squared minor of the weighted matrix contributes $|\sigma(\operatorname{disc}Q_S)|\,|\sigma b_J|^2\lambda_J$.
This uses the adjoint after embedding and applying the real weights.
On $b_J\ne0$ the numbers $\lambda_J/B_\lambda$ form one probability law for all embeddings.
Zero probabilities can be dropped, and the positive support contains a basis.
Concavity followed by the norm bound gives a contribution at least $\log B_\lambda$ from the sum after removing the discriminant.
The squared row lengths give the upper bound $k\log W+2(m-1)H(S)$ on the mean log determinant.
Subtracting $k(\log k-E(S))$ gives precisely (1).
The expansion of $W^k$ contains $k!$ orders of each counted product, and $k^k/k!$ is one term of the positive exponential series at $k$.
Unit weights give $B_\lambda=N_m$ and $W=m$.

For example, on $S=\{0,1,-1\}$ with $m=5$ every basis needs column zero, one odd power and one positive even power.
The Gram determinant is $4\lambda_0(\lambda_1+\lambda_3)(\lambda_2+\lambda_4)$, including when some of these weights vanish.
On $S=\{0,1+\sqrt2\}$ the remainder minor for columns zero and two has absolute value below one at the other embedding and mean log modulus zero.
The first example tests counting by position, and the second tests the need for the embedding average.

### Records and selection of rows

The coefficient bound $2\binom ji$ at multiplicative measure at most two gives finiteness at each degree bound and forces $d\to\infty$.
Below $\log 2$ a strict decrease excludes a removable zero, nonunit extreme coefficients and a factor of smaller degree with positive measure.
Smyth's strict threshold gives reciprocity eventually.
For $L=\mathbb Q(x^a)\subseteq F_x=\mathbb Q(x)$ all extensions of a given embedding of $L$ have the same modulus on $x$.
Thus for $\gamma=N_{F_x/L}x$ we have $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$, where $P_\gamma$ is its minimal polynomial.
A proper inclusion gives a smaller degree competitor of positive measure at most $\mu$.
This excludes collisions simultaneously for every positive exponent, including products of exponents.
Consequently $P_a$ is monic, integral and squarefree of degree $d$ with nontorsion unit roots and measure $a\mu$.

The difference quotient is a nonzero algebraic integer, hence $w_a\ge w_1\ge0$ by norms.
Simultaneous conjugation preserves the weights.
Root transitivity and transitivity of a part stabilizer on that part give the full and internal row sums $\log d-E(P_a)$ and $\log n-E_B(a)$.
Their difference gives (12) after averaging over the first part.
The ordered sum over two different parts is $nL_{ij}(a)$, so division by $nr$ gives (13).
Removing just the terms with first root selected and second omitted gives (14), including $X_{\mathcal I}=0$.
For general $S$ this yields $E(S)\ge E(P)-\log(d/k)$.

The record has no torsion quotient of distinct roots, so the compressed degree is $d$ and the labels before partition are the inverse pairs.
The supported actions apply at measure ceiling one and auxiliary degree bound one.
The bound $u<16\mu^2(29920\log(8d))^{36}$ gives $s\le2u$, $n\ge d^{2/3}$ eventually and $\log n=\log d-O(\log\log d)$.
In one block an even permutation matches two ordered distinct labels by correcting parity on spare labels.
Even flips in the full block case prescribe both signs by using another spare label.
In opposite canonical halves the same label permutation acts on both halves, and distinct blocks permit independent choices.
This proves constancy off the diagonal and inverse matching in each rectangle.

Since $x$ is a unit the inverse entry is the mean log modulus of $1-x^2$.
The chord estimate with height $2\mu/d$ and $M=\lceil\sqrt d\rceil$ gives $\tau=O((\log d)/\sqrt d)$.
The full polynomial estimate of C933 v245 applies directly to $P$ and gives $E(P)\to\infty$ independently of the selection.
Thus each ordinary entry is at most $\log d/(n-2)$ by nonnegativity and the full row bound.
Each row has at most two exceptional positions across all rectangles together.
Replacing each rectangle row by its mean costs at most twice its total absolute deviation from its ordinary entry.
Summing gives at most $4\log d/(n-2)+2\tau=o(1)$ per row, unchanged as an upper bound on restriction to arbitrary columns.
Averaging over the selected rows introduces no factor $s$ or $1/\rho$ into this error, even for $k=1$.

The internal contribution becomes $(\log n-E_B)\sum_i t_i^2/\rho$ and the other contribution is $\sum_{i\ne j}t_it_jL_{ij}(1)/\rho$.
Using $\sum_i t_i^2=\rho(1-V/k)$ gives (2).
Symmetry, $2t_it_j\le t_i^2+t_j^2$ and (12) bound the combined contribution by $(\log d-E(P))(1-V/k)$ up to that same error.
This gives (3) with the positive coefficient of $V/k$.

### Growth and the random union

For $k\le\sqrt n$ the loss $k\log d/(n-2)+\tau$ tends to zero.
For $\sqrt n\le k\le n/2$ concavity reduces the lower bound to the endpoints, where the leading terms are $\frac12\log n$ and $\log n-\frac12\log d$.
Both diverge.
On a growing sequence with $E(S)\le C$ we therefore have $\rho>1/2$ eventually and $0\le E(P)\le C+\log(2s)$.
The denominator $\log d-E(P)$ is asymptotic to $\log d$, so (3) gives the first estimate in (4).

Independently choosing labels with probabilities $t_i$ gives $\mathbb E R=\rho$ and $\operatorname{Var}R=V/n$ even with deterministic inclusions or exclusions.
Multiplication of (13) by $R$ before averaging gives the cross term with exactly the factors $t_it_j$ for $i\ne j$.
Hence
\[
 \frac{\mathbb E[R E(T_U)]}{\rho}-E(S)
 =-(\log n-E_B)\frac Vk+\frac{\mathbb E[R\log R]}{\rho}-\log\rho+o(1).
\]
The two products involving $R$ are assigned zero on the empty outcome.
For positive $R$, multiplying $\log(R/\rho)\le R/\rho-1$ by $R/\rho$ bounds the mean correction by $\operatorname{Var}R/\rho^2=V/(k\rho)=o(1)$.
For example, probabilities $1-t,t$ with all others zero give $\rho=1$, equal probabilities $t(1-t)$ for zero and two labels, and correction $2t(1-t)\log2$.
The internal row sum is nonnegative, and the nonempty outcomes have weights $|U|\Pr(U)/\rho$ summing to one.
This proves the minimum estimate.
Any failure of divergence gives a subsequence bounded above, and a minimizing union always has size at least $n\to\infty$.
These are the two directions of the equivalence.

### Projected coefficient lattices

The stabilizer of $B_i$ fixes the coefficients of its monic polynomial pointwise and conversely.
For $i=1$ it contains the stabilizer of $\alpha$ and has index $s$, giving $K\subseteq F$ and $[F:K]=n$.
Restriction to $K$ identifies the $n$ extensions of $\iota_i$ with the roots in $B_i$.
This uses distinct embeddings even when their image fields coincide.
Since $\mathbb Q(\alpha^a)=F$, the relative minimal polynomial has degree $n$ and integral coefficients, with powered roots as asserted.

Finite integral closure over $\mathbb Z$, spanning after clearing denominators and the subgroup argument give a free additive lattice of full rank for each ring of integers.
Successive coordinate reduction gives index equal to the absolute determinant on integral bases.
Avoiding the finitely many proper subspaces on which two embeddings agree gives an element of $N$ with $D$ distinct images, since $\mathbb Q$ is infinite.
Its powers give the invertible embedding matrix by the Vandermonde formula.
Thus the rational determinant of the action of $V_0$ is the product of $\sigma(\det V_0)$ over all $D$ embeddings, proving (15) with both members of each complex pair.

Restricting the rows of the integral basis matrix of $K$ leaves rank $r$.
A nonzero minor of size $r$ gives a sublattice of finite index in $\mathcal O_N^U$ contained in $\mathcal C_U$.
For two labels $i,j$, subtracting the first coordinate from the second carries $\mathcal C_U$ onto $\mathcal O_N\oplus\mathfrak a$, where $\mathfrak a$ is generated over $\mathcal O_N$ by $\iota_j(c)-\iota_i(c)$ for $c\in\mathcal O_K$.
Indeed diagonal scalars supply the whole first summand, and subtracting them isolates every such difference.
This tests the possible index from the simultaneous coefficient restriction.

Monic division over $\mathcal O_K$ allows each of the $n$ relative coefficients to vary separately.
After scalar extension and projection each coefficient ranges over one copy of $\mathcal C_U$.
Injectivity of the block Vandermonde on the ambient lattice preserves the index of this product of copies.
Consequently the contribution to the log index divided by $D$ is $nc_U$, with no need for a free $\mathcal O_N$-basis of $\mathcal C_U$.
The single Vandermonde for $\mathcal A_U(a)$ uses all $nr$ powers starting at zero by monic division on the selected set.
Subtracting the log indices gives
\[
 nJ_U(a)=\frac{nr}{2}\bigl(\log r+E_B(a)-E(T_U^a)\bigr)-nc_U.
\]
Comparison with (13) gives $2(c_U+J_U(a))=\sum_{i,j\in U,\ i\ne j}L_{ij}(a)$ with both orders counted.
In particular $J_{\{i,j\}}(a)=L_{ij}(a)-c_{\{i,j\}}$ for two labels and $c_U=J_U(a)=0$ for one.
The coefficient term cancels in (6).
On all labels the trace pairing gives the square of the integral basis determinant, so $2c_{\mathcal I}=\log|\operatorname{disc}K|$.
The change from products of an integral basis and the relative powers to the absolute power basis has absolute determinant $I_a$ over $\mathbb Z$.
It has additive index $I_a^D$ after extension to $\mathcal O_N$, giving $nJ_{\mathcal I}(a)=\log I_a$ and the index sign of v234.

### Inertia and passage to the bounds

For either $M=\mathbb Q(x)$ or $M=\iota_i(K)$ the stabilizer in inertia is the inertia subgroup for $N/M$ at the chosen place.
In each Galois step the decomposition group has order $ef$ and its residue image has order $f$, by the degree count and residue surjectivity.
The quotient of the two inertia orders is the ramification index in $M$ by the tower law.
This gives $e'$ and $e_O$ even for nonnormal intermediate fields.
The equivariant map of the root orbit onto $O$ has equal fibers of size $e'/e_O$ by transport in inertia.

For $y=gx\ne x$ in that orbit inertia first gives $t=v(x-y)>0$.
Reduction in $\mathbb Q(x)$ gives depth at least $1/e'$ for $x^{p^{fm}}-x$, and transport by $g$ gives the same for $y^{p^{fm}}-y$.
The mixed terms in the binomial expansion have depth at least $1+t$ and the last term has depth $pt$.
Iteration raises the depth of the common powers by at least the initial positive increment until it reaches $1/e'$.
Comparison at a sufficiently large multiple of $f$ then gives $v(x-y)\ge1/e'$.
This argument works in the splitting field of $P$ also at two.
The odd prime and roots of unity used for other assertions of v238 play no role in this calculation.

At level $j$ the recurrence gives depth at least $\min(1,p^j/e')$, hence an increment at least $\min(1,(p-1)p^j/e')$.
All differences remain nonzero by degree preservation.
Summing the increments and factoring the remaining power proves (16) for the quotient, including equality of the two lower bounds at a transition.
For a first root in a selected label the counts of relevant partners are $(u_O-1)e'/e_O$ and $(e_O-u_O)e'/e_O$.
The entire first label is excluded.
Multiplication by $H_{p,h}(e')/e'$ cancels the varying fiber factor before using monotonicity of $H_{p,h}$.
There are $nu_O$ first roots, so division by $nr$ gives the two coefficients in (7).

As a check of this count, take orbit parameters $e_O=3$, $u_O=r=2$, $p=2$ and $h=3$.
For $e'=3$ there is one partner in each category with lower increment $6/3$.
For $e'=6$ there are two in each category with lower increment $7/6$ apiece.
Both give at least two in each category per first root before the prime weight, as in (7).
This checks the coefficients for these orbit sizes without asserting their realization on a shrinking sequence.

At a prime above $p$ the product formula gives weight $ef/D$ to $v$ normalized by $v(p)=1$.
These weights are uniform over places since $N/\mathbb Q$ is Galois.
All discarded terms have nonnegative valuations by integrality of the quotient.
The selected and omitted sums therefore give (8) via (6) and $X_U$ respectively, with zero gains at $a=1$.

The internal differences give $E_B-E_B(a)\ge0$.
Subtracting (5) at the two exponents thus retains $\Gamma_U(a)$ in the lower bound for $E(T_U)$.
In v253 (7) the input size is $nr\ge2$ and the total height is $nra\mu/d$, giving the loss $(4nr-2)a\mu/d$ in (9).
Equation (14) at $a$, monotonicity and the omitted sum in (8) give the second line of (9).
The squared row bound for $P_a$ gives the loss $2(1-1/d)a\mu$.
For $0<a\mu\le1$ the second line of (10) uses v245 (1) on this full integer polynomial.
At a singleton $X_U(1)=E_B-E(P)+\log s$ cancels the corresponding terms in (9), giving $\Lambda_U(a)\le E(P)-E(P_a)$ separately for each label.
Averaging and inserting (5) for all labels with $a=1$ gives (11), including $-2\log I_1/d$ and the relaxed upper error $2a\mu$.
The full union has no omitted terms and the singleton has no internal cross terms.
General unions can have nonrational polynomials, so the loss $\log(s/r)$ remains.
The ceiling in (1) concerns counting alone and the selection in (4) carries no prescribed moments.

### Prior decisions and source scope

I checked the selected proved decisions and the relevant independent findings for the cited Claim versions.
I compared each mathematical body before the assessment history with one terminal line feed.
The digest of C933 v253 matches both [R3468](Yin_R_G3468_v1.md#finding) and [R3469](Yin_R_G3469_v1.md#finding), and that of C933 v245 matches [R2921](Yin_R_G2921_v1.md#finding).
I used these results at their powered subset and full polynomial scopes.
For the record, actions and chord estimate I checked [R1890](Yin_R_G1890_v1.md#finding), [R562 v274](Yin_R_G0562_v274.md#finding), [R2840](Yin_R_G2840_v1.md#finding) and [R1826](Yin_R_G1826_v1.md#finding).
The supported factors and the exponent $36$ have separate evidence in [R562 v270](Yin_R_G0562_v270.md#finding) and [R562 v1210](Yin_R_G0562_v1210.md#finding).
I checked the order and row interfaces in [R2901](Yin_R_G2901_v1.md#finding) and [R2913](Yin_R_G2913_v1.md#finding).
For inertia, iteration and local weights I checked [R2911](Yin_R_G2911_v1.md#finding), [R562 v1373](Yin_R_G0562_v1373.md#finding), [R1374](Yin_R_G1374_v1.md#finding) and [R2875](Yin_R_G2875_v1.md#finding).
The projection onto several labels, the use of the individual orbit length in (16) and the two partner counts were checked directly here.

I found the source identifications and applicability sufficient at the indicated scopes.
I relied on the local inspections of the stated editions and did not independently re-audit the original source proofs or the entire ancestry of the adopted Claims.
Den09 supplies the normalized integral, Hay59 the centered Jensen formula and Smy08 the degree divisor for height.
The monic resultant, ordinary Vandermonde, conjugated minor expansion and diagonal determinant bound have the conventions checked below.
I accept the finite splitting field facts, finite integral closure and local number field statements at their recorded scopes.
Theorem 1.1 of AV12 enters the earlier block count with ambient dimension two and curve dimension one.
The source parameters give $935\cdot2^5=29920$ and exponent $18$ before squaring.
The scope of [R2943](Yin_R_G2943_v1.md#finding) concerns variation within halves and supplies context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and scope](../../claims/Yin_C_G0933_v254.md#origin) | I checked the distinction between the counting question, the selection problem and the order comparison. |
| [Finding](#finding) | [C933 v254 statement](../../claims/Yin_C_G0933_v254.md#statement) | I checked the hypotheses, quantifiers, normalizations, constants and conclusions in (1)–(11). |
| [Finding](#finding) | [Weighted minors](../../claims/Yin_C_G0933_v254.md#count) | I checked arbitrary supports, positivity, the two log determinant bounds and the ceiling in (1). |
| [Finding](#finding) | [Ordered rows](../../claims/Yin_C_G0933_v254.md#pairs) | I checked degree preservation, integrality, transitivity and both decompositions (12)–(14). |
| [Finding](#finding) | [Partial selections](../../claims/Yin_C_G0933_v254.md#selection) | I checked both actions, the exceptional positions, uniform errors and (2)–(3). |
| [Finding](#finding) | [Complete groups](../../claims/Yin_C_G0933_v254.md#unions) | I checked small sets, the variance estimate, the empty outcome and both directions of (4). |
| [Finding](#finding) | [Projected orders](../../claims/Yin_C_G0933_v254.md#orders) | I checked the fields, the additive lattices, (15), the index identities and recovery on all embeddings. |
| [Finding](#finding) | [Inertia](../../claims/Yin_C_G0933_v254.md#inertia) | I checked the two stabilizers, the individual depth, (16), both pair counts and the averaging in (7)–(8). |
| [Finding](#finding) | [Deficit bounds](../../claims/Yin_C_G0933_v254.md#bounds) | I checked both lines of (9) and (10), the singleton average and the full index in (11). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v254.md#limits) | I checked the counting restriction, the loss for partial unions and the unresolved growth question. |
| [Finding](#finding) | [C933 v253 statement](../../claims/Yin_C_G0933_v253.md#statement) | I checked the scope of the two windows and the constant and hypotheses of (7). |
| [Finding](#finding) | [C933 v253 embeddings](../../claims/Yin_C_G0933_v253.md#heights) | I checked the extension count and the nonzero integral norm in (13). |
| [Finding](#finding) | [C933 v253 minors](../../claims/Yin_C_G0933_v253.md#volume) | I checked (14)–(15) and which steps extend to arbitrary lengths and weights. |
| [Finding](#finding) | [C933 v253 records](../../claims/Yin_C_G0933_v253.md#records) | I checked the substitution of the union size and exponent and the simultaneous distinctness condition. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the relative norm argument. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the reciprocal unit hypotheses and the two transitive partitions. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the even sign changes and the action in parallel on the two canonical halves. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the degree bound one specialization, trivial compression, block sizes and supported permutations. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the underlying independent alternating factors used in the lift argument. |
| [Finding](#finding) | [C901 v150 block bound](../../claims/Yin_C_G0901_v150.md#statement) | I checked that (2) applies to any nontrivial block of compressed labels. |
| [Finding](#finding) | [C901 v150 constants](../../claims/Yin_C_G0901_v150.md#curve) | I checked the height parameters and the passage to the bound on the number of blocks. |
| [Finding](#finding) | [C904 v281 supported cycles](../../claims/Yin_C_G0904_v281.md#action) | I checked the fourth power and the correction by flips behind C995 v1. |
| [Finding](#finding) | [C926 v29 estimate](../../claims/Yin_C_G0926_v29.md#chord) | I checked (8) on the square of a nontorsion unit with the stated integer parameter. |
| [Finding](#finding) | [C933 v234 normalization](../../claims/Yin_C_G0933_v234.md#statement) | I checked (1), the part degrees and the resultant at equal exponents. |
| [Finding](#finding) | [C933 v234 index](../../claims/Yin_C_G0933_v234.md#index) | I checked the stabilizers, the product basis and the full index convention. |
| [Finding](#finding) | [C933 v234 powers](../../claims/Yin_C_G0933_v234.md#powers) | I checked nonvanishing and monotonicity of the internal and cross differences. |
| [Finding](#finding) | [C933 v234 local tower](../../claims/Yin_C_G0933_v234.md#local) | I checked the coefficient stabilizer, ramification ratio and residue approximation. |
| [Finding](#finding) | [C904 v331 subsets](../../claims/Yin_C_G0904_v331.md#subset) | I checked that each difference from a selected root to an omitted root is counted once. |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the orbit calculation and the proof of (9) at the individual field depth. |
| [Finding](#finding) | [C901 v260 prime powers](../../claims/Yin_C_G0901_v260.md#discriminant) | I checked the binomial iteration with the initial depth supplied in v254. |
| [Finding](#finding) | [C147 v121 doubling](../../claims/Yin_C_G0147_v121.md#local) | I checked the successive valuation increments in (4) at two. |
| [Finding](#finding) | [C904 v313 product formula](../../claims/Yin_C_G0904_v313.md#places) | I checked the local degree weights, scalar norm formula and extension invariance. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked (16) for integral quotients with the valuation of the rational prime equal to one. |
| [Finding](#finding) | [C933 v245 deficit](../../claims/Yin_C_G0933_v245.md#statement) | I checked (1) on the full polynomial and the minimal polynomials of its powered roots in the allowed measure range. |
| [Finding](#finding) | [C904 v336 comparison](../../claims/Yin_C_G0904_v336.md#statement) | I checked the definition of variation on halves as motivation only. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 of v1 for natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient after removing zero roots. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, (1.2) and the treatment of boundary zeros in the TIFR edition. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree divisor, complex pairs and the zero convention in v2. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant and the exponent in Section 9, (33). |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product by evaluation in Section 2 of v1. |
| [Finding](#finding) | [Mat96 Vandermonde](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 on printed page 417 at multiplicities one. |
| [Finding](#finding) | [Kni14 expansion](../literature/Kni14/readme.md#edition) | I checked the transpose convention of v3, (1) and Corollary 8, with conjugation for the Gram matrix. |
| [Finding](#finding) | [Nay18 determinant](../literature/Nay18/readme.md#edition) | I checked the singleton principal blocks of Theorem 1.1 in v2 for a positive definite matrix. |
| [Finding](#finding) | [Mil22 Galois action](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field and conjugate orbits in the 2022 book. |
| [Finding](#finding) | [The26b finite module](../literature/The26b/Yin_U006.md#the26b-u006) | I checked Lemma 161.8, Tag 032L, revision ed88ff78, for the integral closure of the integers in a number field. |
| [Finding](#finding) | [The26b local statements](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09EC, 09ED and 09E8 for inertia, residue surjectivity, the degree sum and value groups. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict inequality on printed page 169 for the eventual irreducible record. |
| [Finding](#finding) | [Con26d monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked Theorem 2.1 for integrality of the minimal polynomials in the norm calculation. |
| [Finding](#finding) | [AV12 height](../literature/AV12/Yin_U001.md#av12-u001) | I checked the parameter substitution behind the unrestricted block count in C901 v150. |
| [Finding](#finding) | [AV12 degree](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked the projective degree of definition in that substitution. |
| [Finding](#finding) | [BGH21 valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from integer prime orders to the normalized local valuations. |
| [Finding](#finding) | [Varying supports](../../strategies/Yin_S_G0104.md#moments) | I checked the question of support for integral moments as context only. |
| [Finding](#finding) | [Varying fields](../../strategies/Yin_S_G0041.md#principal) | I identified the construction setting as context only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the unchanged objective of the cited decision. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure, multiplicities and leading coefficient with the unrestricted question. |
