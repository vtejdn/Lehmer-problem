---
author: Yin
---

# Independent review of relative discriminants on unions of conjugate factors in C933 v254

## Finding

At 2027-01-01T22:36 UTC I found **no mathematical gap** in (1)–(11) of [C933 v254](../../claims/Yin_C_G0933_v254.md#statement), their proofs or the stated limits of the reduction.
The remaining question is whether the least deficit among nonempty unions diverges when the number of groups is unbounded.
This finding concerns the intermediate Claim only and makes no adoption or Task decision.

Sheng Yin is the human record author.
I reviewed the entire working file as a separate agent in a fresh context with no role in developing the proof.
The SHA-256 of the file was `0F1DAB540100E8AE63B367DA86C424EF26886C44A89A46A2F9B5D28942C73B95`.
The assignment identified v253 as adopted and specified the interfaces to check.
I formed my initial findings from v254 and the cited mathematical sections with assessment histories and selectors withheld.
I then checked the selected decisions of the fixed inputs, the relevant portions of their adopted findings and the cited local source evidence.
I used no development dialogue, author defense or earlier review of v254.

### Weights, norms and powers

The Haar probability integral gives total natural logarithmic measure.
After removing the zero roots, the constant term contributes $\log|c|+\sum_j\log|z_j|$ and Jensen adds $\log(1/|z_j|)$ once per interior root with multiplicity.
Boundary singularities are integrable and the removed monomial has modulus one.
Every complex embedding has as many extensions as the relative degree, so both members of each complex pair count and the averages are unchanged by extension.
An algebraic integer has height equal to its minimal polynomial's measure divided by its degree.
A nonzero algebraic integer has nonnegative mean log modulus by its absolute norm.

Monic division works at every column position and leaves integral remainder coordinates even with a zero node.
The first $k$ columns have a nonzero Vandermonde determinant whose square is the discriminant.
Consequently the nonzero remainder determinants $b_J$ select exactly the same bases at every embedding.
Applying the real square roots of the weights after embedding gives the squared minors $|\sigma(\operatorname{disc}Q_S)|\,|\sigma b_J|^2\prod_{j\in J}\lambda_j$ in the Gram expansion.
A positive $B_\lambda$ gives full row rank and $W>0$.
Zero products may be dropped, and the remaining products divided by $B_\lambda$ give one probability law for all embeddings.
Concavity and the norm inequality thus give the lower bound $k(\log k-E(S))+\log B_\lambda$ on the mean log determinant.
The product of the squared row lengths gives the upper bound $k\log W+2(m-1)H(S)$.
Their comparison yields (1), including $B_\lambda=N_m$ and $W=m$ for unit weights.
Each retained set of distinct positions occurs in $k!$ orders in $W^k$, also when some columns elsewhere coincide.
The positive terms of the exponential series give $k^k/k!<e^k$.
This ceiling concerns the contribution of the count alone.

For measure at most $\log 2$ the coefficient bound $2\binom ji$ at degree $j$ gives finiteness in bounded degree, so the record degrees tend to infinity.
A zero root could be removed, and any proper factorization would give a lower degree factor of positive measure at most $\mu$ by additivity.
Both possibilities contradict strict decrease.
The nonzero constant term has modulus at most $e^\mu<2$ eventually and hence is a unit.
The Smy71 theorem gives reciprocity once $e^\mu$ falls below the root of $X^3-X-1$ greater than one.
Positive measure excludes torsion roots.
For $L=\mathbb Q(x^a)$ all extensions to $\mathbb Q(x)$ of a given embedding of $L$ have the same modulus on $x$.
Thus $\gamma=N_{\mathbb Q(x)/L}(x)$ satisfies $[L:\mathbb Q(\gamma)]m(\gamma)=\mu>0$, with $m(\gamma)$ taken on its minimal polynomial.
A proper drop would give a lower degree competitor even in the equality case.
This proves simultaneous injectivity for every power, excludes torsion quotients and gives the monic irreducible $P_a$ of degree $d$ and measure $a\mu$.
Each powered root has height $a\mu/d$.

### Rows and rounding

For distinct roots the quotient of powered and original differences is a nonzero algebraic integer.
Hence $w_a\ge w_1\ge0$ pointwise after averaging.
Galois transitivity makes the full row sum $\log d-E(P_a)$ and the stabilizer of a group acts transitively on its roots, giving the internal sum $\log n-E_B(a)$.
Each rectangle of distinct groups contributes $nL_{ij}(a)$, by the monic resultant formula.
Subtracting the internal row and averaging over its first group gives (12).
Division by $nr$ counts both directions of an internal cross pair in (13) and only the selected first root of a boundary pair in (14).
The latter argument gives $E(S)\ge E(P)-\log(d/k)$ for arbitrary nonempty selections at exponent one.

The record tail satisfies $\mu\le1$ and has no identifications under torsion compression.
With auxiliary degree bound one the estimate $u<16\mu^2(29920\log(8d))^{36}$ gives $s\le2u\ll(\log(3d))^{36}$ and $n=d/s\ge d^{2/3}$ eventually.
For two distinct pair labels in a block an even permutation can realize any prescribed ordered pair of distinct images by correcting parity off both images.
In the inversion case a spare label also corrects the parity of the prescribed flips.
In the oriented case the same permutation acts on opposite halves in parallel, and different blocks admit independent choices.
This proves constancy on each rectangle after deleting the diagonal and inverse matching.
There is just one inverse position per full row, including when that position lies in the opposite half.

The inverse weight is the mean log modulus of $1-x^2$ since $x$ is a unit.
C926 v29 (8) with $M=\lceil\sqrt d\rceil$ and height $2\mu/d$ gives $\tau=O((\log d+\mu)/\sqrt d)=o(1)$.
C933 v245 (1) on $P$ already gives $E(P)\ge0$ eventually, independently of the selection.
Each rectangle has at least $n-2$ regular positions per row, so $q_{ij}\le\log d/(n-2)$.
The total absolute deviation from the respective regular values is at most $2\log d/(n-2)+\tau$ per full row.
Replacing those values by the rectangle row means costs at most twice this deviation in total by the triangle inequality.
Restriction to any selected columns and averaging over selected rows preserve this uniform error without a factor $s$.

The resulting mean row sum has coefficients $t_it_j/\rho$ on $M_{ij}$, including $t_i^2/\rho$ on the diagonal rectangles.
Using $\sum_i t_i^2=\rho(1-V/k)$ gives (2).
Symmetry and $2t_it_j\le t_i^2+t_j^2$ bound the cross sum by $(\log s+E_B-E(P))\sum_i t_i^2$ via (12), proving (3).
For $k\le\sqrt n$ the loss $k\log d/(n-2)+\tau$ is uniformly negligible.
On $[\sqrt n,n/2]$ concavity places the minimum of the stated lower bound at an endpoint, and both endpoint values diverge since $\log n=\log d-O(\log\log d)$.

A growing selection with $E(S)\le C$ therefore has $\rho>1/2$ eventually and $0\le E(P)\le C+\log(2s)$.
The coefficient of $V/k$ in (3) is then asymptotic to $\log d$, giving the first estimate in (4).
For independent inclusion of whole labels, multiplying (13) by $R$ before averaging gives the cross probabilities $t_it_j$ exactly for $i\ne j$.
The empty outcome contributes zero and the nonempty outcomes have weights $R\Pr(U)/\rho$ summing to one.
The excess $\mathbb E[R\log R]/\rho-\log\rho$ is at most $\operatorname{Var}(R)/\rho^2=V/(k\rho)=o(1)$ by $\log t\le t-1$ on positive outcomes.
The remaining correction is $-(\log n-E_B)V/k\le0$, proving the second estimate in (4).
Failure of divergence yields a subsequence with deficits bounded above, and conversely each minimizing union has size at least $n\to\infty$.
This proves the equivalence without any requirement that rounding preserve weights or moments.

### Projected orders

The setwise stabilizer of $B_1$ equals the subgroup fixing all coefficients of its monic polynomial and contains the stabilizer of $\alpha$.
Its index in the full group is $s$ and its orbit on $\alpha$ has size $n$.
Thus $K\subseteq F$, $[K:\mathbb Q]=s$ and $[F:K]=n$, and the extensions of $\iota_i$ are labelled by $B_i$.
Since $\mathbb Q(\alpha^a)=F$, the relative minimal polynomial has degree $n$ and roots $B_1^a$.
Its coefficients lie in $\mathcal O_K$ by invariance and integrality.

Finiteness of integral closure applies over the normal Noetherian domain $\mathbb Z$ in each finite separable number field.
Clearing denominators gives full rational span and embeds the finite module after scaling in an integer lattice of the right rank.
Successive coordinate projections give a triangular basis whose absolute diagonal product counts cosets at full rank.
For (15) the embedding matrix is invertible because a rational tuple outside finitely many proper equality subspaces gives an element with distinct images and hence an invertible power matrix.
The rational action therefore splits over $\mathbb C$ into all $\sigma V_0$, so the absolute additive determinant is $|N_{N/\mathbb Q}(\det V_0)|$.
This accounts for $D$ in (15).

The $r$ selected rows of the integral basis matrix of $K$ remain independent over $N$.
The columns of a nonzero maximal minor span a submodule of $\mathcal C_U$ of finite additive index in $\mathcal O_N^U$.
For each of the $n$ relative powers the coefficient can vary independently over this same projected image by monic division over $\mathcal O_K$.
Reordering coordinates identifies $\mathcal B_U(a)$ with the image of these $n$ copies under the injective block Vandermonde map.
Its normalized log index in the ambient lattice is $n c_U+(nr/2)(\log n-E_B(a))$, since injection preserves the index inside the image of the full coefficient lattice.
This works for proper projections without any freeness assumption on $\mathcal C_U$ over $\mathcal O_N$.
Division by the monic polynomial on $T_U^a$ gives the single square Vandermonde image for $\mathcal A_U(a)$ with normalized log index $(nr/2)(\log(nr)-E(T_U^a))$.
The diagonal scalars give $\mathcal A_U(a)\subseteq\mathcal B_U(a)$, so subtracting the normalized log index of $\mathcal B_U(a)$ from that of $\mathcal A_U(a)$ gives $nJ_U(a)$.
This proves (5), and comparison with (13) gives $2(c_U+J_U(a))=\sum_{i,j\in U,\ i\ne j}L_{ij}(a)$ with ordered indices.
The term $c_U$ cancels in (6).

For all labels the trace pairing is the transpose product of the embedding matrix with itself.
Thus $2c_{\mathcal I}=\log|\operatorname{disc}K|=s\log\operatorname{rd}(K)$.
The change from the relative basis times an integral basis of $K$ to the absolute powers has integer determinant of modulus $I_a$.
On extension to $\mathcal O_N$ the index becomes $I_a^D$, so $nJ_{\mathcal I}(a)=\log I_a$.
For one label the projected coefficient algebra already contains all scalars, giving $c_U=J_U(a)=0$ as required.

### The two inertia contributions

Normalize $v(p)=1$ in the splitting field.
For each Galois step, transitivity on primes and the degree sum give decomposition group order $ef$.
Surjectivity on finite residue fields then gives inertia order $e$.
Intersecting with the stabilizer of $x$ gives the relative inertia group over $\mathbb Q(x)$.
Taking the ratio in the tower gives $e'=|\mathfrak I_v x|$ as the index at the restricted place in $\mathbb Q(x)$.
The same argument for the label gives $e_O$ in $\iota_i(K)$.
Both arguments allow nonnormal intermediate fields.
The equivariant map from the root orbit onto $O$ has equal fibers of size $e'/e_O$ by transport in inertia.

For $y=gx\ne x$ in the orbit, inertia gives positive initial depth.
Reduction in $\mathbb Q(x)$ gives $v(x^{p^{fm}}-x)\ge1/e'$ for its residue degree $f$ and every $m\ge1$.
Transport by $g$ gives the same estimate for $y$.
The binomial expansion raises positive finite depth $t$ by at least $\min(1,(p-1)t)$ per step, hence by at least the first positive increment throughout.
Comparison at a sufficiently large $fm$ by the ultrametric inequality gives $v(x-y)\ge1/e'$ even when $y$ lies outside $\mathbb Q(x)$.
The surrounding construction in C933 v238 assumes an odd prime and includes roots of unity.
The displayed reasoning in v254 proves exactly the needed orbit and depth facts for every prime in $N$, including two.

Writing $t_j=v(x^{p^j}-y^{p^j})$, the same recurrence gives $t_j\ge\min(1,p^j/e')$ and $t_{j+1}-t_j\ge\min(1,(p-1)p^j/e')$.
All depths are finite by degree preservation.
Summing the increments for $0\le j<h$ gives $H_{p,h}(e')/e'$ above the original depth.
The remaining exponent $a/p^h$ introduces an integral difference quotient, proving (16).
At $p=2$ this gives the successive bound $\min(1,2^j/e')$, including the transition at equality.

For a fixed first root over a selected label in $O$, the other selected labels give $(u_O-1)e'/e_O$ eligible partners, and the omitted labels give $(e_O-u_O)e'/e_O$.
The first count excludes the entire original label, whose internal differences already belong to the separate group deficit.
After multiplication by (16) the variable $e'$ cancels outside $H_{p,h}$, whose monotonicity permits replacement there by $e_O$.
The $n u_O$ choices of first root and division by $nr$ give respectively $u_O(u_O-1)/(re_O)$ and $u_O(e_O-u_O)/(re_O)$ multiplying $H_{p,h}(e_O)$.
Each retained ordered pair has a unique first root and belongs to a unique label orbit at a given place.
The two directions in the first sum agree with the factor two in (6), and no reverse boundary direction enters $X_U$.

For a nonzero integral quotient the norm gives finite weights $e_v f_v\log p/D$ on $v$ normalized by $v(p)=1$.
Normality makes $e_v f_v/D$ the reciprocal of the number of places over $p$.
Thus pairs retained at different places charge distinct terms of the norm formula, even when the same pair occurs again.
All discarded terms are nonnegative.
This proves (7)–(8) and gives zero increments for $a=1$, zero internal contribution for one label and zero boundary contribution for all labels.

### Final bounds and source scope

Subtracting (5) gives the internal index increment plus $E_B-E_B(a)\ge0$ by the within-group quotient norms.
C933 v253 (7) applies on the same record tail with $k=nr\ge2$ and $q=a$ since every further power separates the selected roots.
Its error is $(4-2/k)ka\mu/d=(4nr-2)a\mu/d$ and its gain is $\log(5/4)/24$.
This gives the first line of (9).
The inequality $E(T_U)\ge E(T_U^a)$, (14) and the boundary increment give the second line.

The squared Vandermonde bound gives $\log|\operatorname{disc}P_a|\le d\log d+2(d-1)a\mu$.
For $0<a\mu\le1$ the squarefree integer polynomial $P_a$ also meets the unit constant term and nontorsion hypotheses of C933 v245 (1), with the same absolute $c_*$ and subtraction of four.
This proves (10) with its two different ranges.
For a singleton, $X_{\{i\}}(1)=E_B-E(P)+\log s$ cancels the group and size terms in (9), giving $\Lambda_{\{i\}}(a)\le E(P)-E(P_a)$.
Averaging labels independently of the places gives the left side of (11).
The full index formula at one and $-E(P_a)\le2(1-1/d)a\mu\le2a\mu$ give its right side with $-2\log I_1/d$.
A nonempty proper union of the powered roots cannot be Galois invariant by transitivity.
Two translates can intersect, for instance when $s/2<r<s$.
Applying the squarefree bound to the full polynomial in the second line of (9) retains the loss $\log(s/r)$.

I found the source evidence adequate for these uses at the editions and passages bound below.
I accepted the recorded external statements within those scopes and checked their application and the local deductions.
I used the existing source inspections without a new reading of the originals or an independent audit of their proofs.
I verified the cited fixed Claim decisions and their selected review coverage at the interfaces used here.
In particular the selected decision for v253 covers (7), and the reviewed decision for C345 v274 covers the two actions.
I did not re-audit the complete proofs of the predecessor Claims or the full Task chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and context](../../claims/Yin_C_G0933_v254.md#origin) | I distinguished the count and variation comparisons from the question about growing selections. |
| [Finding](#finding) | [C933 v254 statement](../../claims/Yin_C_G0933_v254.md#statement) | I checked the domains, quantifiers, normalizations, constants and all conclusions in (1)–(11). |
| [Finding](#finding) | [Weighted minors](../../claims/Yin_C_G0933_v254.md#count) | I checked monic division, invariant support, the two log determinant bounds, zero weights and the ceiling in (1). |
| [Finding](#finding) | [Ordered differences](../../claims/Yin_C_G0933_v254.md#pairs) | I checked degree preservation, both row sums and the distinct pair conventions in (12)–(14). |
| [Finding](#finding) | [Partial selections](../../claims/Yin_C_G0933_v254.md#selection) | I checked both group actions, the two exceptional positions per row and the uniform error in (2)–(3). |
| [Finding](#finding) | [Rounding to unions](../../claims/Yin_C_G0933_v254.md#unions) | I checked both small size ranges, the variance bound, the empty outcome and both implications following (4). |
| [Finding](#finding) | [Projected orders](../../claims/Yin_C_G0933_v254.md#orders) | I checked the fields, finite indices, projected coefficient images, determinant formula (15), (5)–(6) and both full indices. |
| [Finding](#finding) | [Inertia orbits](../../claims/Yin_C_G0933_v254.md#inertia) | I checked the restricted value groups, the recurrence in (16), both partner counts and the prime and place weights in (7)–(8). |
| [Finding](#finding) | [Deficit bounds](../../claims/Yin_C_G0933_v254.md#bounds) | I checked the two applications in (9), both ranges of (10) and the singleton and full substitutions in (11). |
| [Finding](#finding) | [Scope of the reduction](../../claims/Yin_C_G0933_v254.md#limits) | I checked the ceiling, the loss for a proper union and the unresolved minimum for unbounded group count. |
| [Finding](#finding) | [C933 v253](../../claims/Yin_C_G0933_v253.md#statement) | I checked the gain in (6)–(7) and its uniform power hypothesis. |
| [Finding](#finding) | [C933 v253 embeddings](../../claims/Yin_C_G0933_v253.md#heights) | I checked the conjugate multiplicities, integrality and normalized norm in (13). |
| [Finding](#finding) | [C933 v253 minors](../../claims/Yin_C_G0933_v253.md#volume) | I checked the remainder and Gram calculations in (14)–(15) as used with more columns and real weights. |
| [Finding](#finding) | [C933 v253 powers](../../claims/Yin_C_G0933_v253.md#records) | I checked the substitution of the union size and exponent into (7). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum through degree $d$ in (9), the strict threshold and norm descent for every positive power. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked the ceiling, exclusion of torsion quotients and the two transitive partitions. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the double flips and pure motions of opposite halves. |
| [Finding](#finding) | [C995 v1 hypotheses](../../claims/Yin_C_G0995_v1.md#statement) | I matched the record and auxiliary degree hypotheses at bound one. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the numerical bound for the number of blocks and the independently supported actions on roots. |
| [Finding](#finding) | [C904 v336](../../claims/Yin_C_G0904_v336.md#statement) | I compared the motivating variation on halves with the choice of groups in v254, without using the energy estimate. |
| [Finding](#finding) | [C933 v234](../../claims/Yin_C_G0933_v234.md#statement) | I checked the actual factor degree and the normalizations of (1) and the powered resultants. |
| [Finding](#finding) | [C933 v234 index](../../claims/Yin_C_G0933_v234.md#index) | I checked stabilizers, the embedding basis and the sign of the full order correction. |
| [Finding](#finding) | [C933 v234 powers](../../claims/Yin_C_G0933_v234.md#powers) | I checked nonvanishing and monotonicity of the internal and cross differences. |
| [Finding](#finding) | [C933 v234 local tower](../../claims/Yin_C_G0933_v234.md#local) | I checked the inertia stabilizer of a label and reduction at the restricted place for arbitrary primes. |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I checked the squarefree unit hypotheses, absolute constant, total measure range and ordered normalization of (1). |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#subset) | I checked the selected first root calculation and the single copy of each omitted partner. |
| [Finding](#finding) | [C926 v29](../../claims/Yin_C_G0926_v29.md#chord) | I checked (8) on the square of a nontorsion unit with the stated integer parameter. |
| [Finding](#finding) | [C933 v238](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the orbit index and the proof of (9) at the individual field, including the scope of the odd prime assumption. |
| [Finding](#finding) | [C901 v260](../../claims/Yin_C_G0901_v260.md#discriminant) | I checked the binomial iteration for the depth up to one at every prime. |
| [Finding](#finding) | [C147 v121](../../claims/Yin_C_G0147_v121.md#local) | I checked the individual dyadic increments underlying (4) and the distinction between index and ordered discriminant counts. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the conversion of the scalar product formula to the uniform average over places in a Galois field. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit's deduction of the root sum with the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and boundary zeros in the TIFR edition, Part I, Section 1.2, (1.2), pages 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height of an algebraic integer in arXiv math/0701397v2, Sections 1–4. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant and the row bound in Section 9, (33), of the same preprint. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the published edition and recorded inspection scope behind the strict record reduction. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 as used by C933 v35. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked monic evaluation and the absolute resultant convention in arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 on printed page 417 of the Russian original with all multiplicities one. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked (1) and Corollary 8 of arXiv 1306.0062v3 with conjugation in the transposed factor. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the singleton diagonal blocks of Theorem 1.1 in arXiv 1704.05421v2 on the positive definite weighted Gram matrix. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field and conjugate orbit statements in Chapters 2–3 of the 2022 book. |
| [Finding](#finding) | [The26b U006](../literature/The26b/Yin_U006.md#the26b-u006) | I checked Lemma 161.8, Tag 032L, page 442 of revision ed88ff78, over the integers for finite separable fields. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09EC, 09ED and 09E8 in the 15 October 2026 snapshots for inertia, residue surjectivity, local degrees and valuation normalization. |
| [Finding](#finding) | [R3468](Yin_R_G3468_v1.md#finding) | I verified coverage of the v253 count, embedding norms and powered selection in (7). |
| [Finding](#finding) | [R3469](Yin_R_G3469_v1.md#finding) | I verified the second selected v253 finding on uniform separation and the height error. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified coverage of strict records and the degree drop contradiction in C933 v35. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I verified coverage of the signed lifts and canonical halves of C345 v274. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I verified coverage of the block estimate and pure permutations used from C995 v1. |
| [Finding](#finding) | [R2901](Yin_R_G2901_v1.md#finding) | I verified coverage of the order comparison and ramified calculation in C933 v234. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I verified coverage of the uniform squarefree bound (1) in C933 v245. |
| [Finding](#finding) | [R2913](Yin_R_G2913_v1.md#finding) | I verified coverage of the ordered subset identity in C904 v331. |
| [Finding](#finding) | [R1826](Yin_R_G1826_v1.md#finding) | I verified coverage of the single difference estimate in C926 v29. |
| [Finding](#finding) | [R2911](Yin_R_G2911_v1.md#finding) | I verified coverage of the individual orbit and depth argument in C933 v238. |
| [Finding](#finding) | [R562 v1373](Yin_R_G0562_v1373.md#finding) | I verified coverage of the prime power iteration in C901 v260. |
| [Finding](#finding) | [R1374](Yin_R_G1374_v1.md#finding) | I verified coverage of the successive dyadic valuations in C147 v121. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I verified coverage of the local degree convention and product formula in C904 v313. |
