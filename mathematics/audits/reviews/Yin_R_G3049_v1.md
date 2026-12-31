---
author: Yin
---

# Mixed exterior powers and conjugate pairings in C1008 v10

## Finding

At 2026-12-31T05:37 UTC I found no mathematical gap in the entire working version of [C1008 v10](../../claims/Yin_C_G1008_v10.md#statement) with SHA-256 `BD74B4737AFA9C54323F45E90212AE69666741EB0FC708472BF770F4B6D60F5A`.
This finding covers the intermediate result under (2) and (3), including both examples with their separate hypotheses.
It makes no Task assessment.

I acted for Sheng Yin as an isolated Codex reviewer in a fresh context and had no role in developing the proof.
The delegation supplied the target, scope, research context and adoption metadata for earlier inputs.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories excluded.
For C230 the general determinant statement was available at that stage and the cited proof follows the assessment history in the file.
I then checked that proof, the relevant input decisions and review passages, and the local source evidence.
No proposer discussion or defense entered the review.

### Construction and exact orders

At a root $\beta$ of $P$, the coordinate $z=\beta\exp t$ preserves orders since $\beta\ne0$, and $\theta$ becomes differentiation in $t$.
For $K=\operatorname{ord}_\beta F\ge u$, the functions in the Wronskian columns have orders $K-j$ for $0\le j<r$.
Their leading determinant is a product of nonzero leading coefficients and the determinant of monic falling factorials of degrees $0,\ldots,r-1$ at these distinct orders.
This gives order $r(K-r+1)$ and proves nonvanishing for the actual $r$.
Each entry of $C$ loses at most $2r-2$ factors of $P$, and the last diagonal entry has exact order $q$ when $K=u$.

The balanced groups of the v7 digit construction kill the all-ones term in the binary Gram matrix.
Eliminating the balancing and auxiliary variables leaves unit triangular successor equations, even for consecutive digits in one group.
The cost before the fresh output forms is $rm_T+Q_0\lceil rm_T/(Q_0-2)\rceil$.
The signed digits cost $O(L\log Q_0)$ more, with one distinct output per row.
The strict digit bound includes entries equal to a power of $b_0$.
Transposition gives $B_2^{\mathsf T}v'=V^{\mathsf T}w=-Cx$, so the closing rows use no extra variables.
Since $\log b_0=\log n+O(h)$, (3) bounds $r(m_U+m_V)$ by $O(n)$.
The contribution from the powers of $e$ is $O(r^2\log L/\log n)=o(n)$ and the grouping, output and rounding costs are $o(n)$.
Thus the strict slack in (3) leaves room to pad to $n-2$ and add two rows and columns.

The $L$ middle rows include $e=0$ and gain exactly one row of exponent one in (11).
The $y_e$ supply one copy of each exponent from $1$ through $L-1$, with $y_0$, the padding and both new columns of exponent zero.
This gives precisely the two v9 lists.
Subtracting the matching added rows gives $(-2W,0)$ above $(G,K_0)$, with $\det K_0=-2$.
Clearing $G$ and the defining blocks uses polynomial inverses over $\mathbb Q[z]$.
The residual block is $-C$ after removing unit scalars.
The identity block gives rank $n-r$ modulo $P$, and the minors of size $n-r+1$ generate the same ideal before and after the operations by expansion in both directions.
Every nonzero term uses the residual block, and bordering the identity isolates the entry of exact order $q$ when $K=u$.
Monic division gives the asserted integral divisibility.

### The two lifts and the coefficient spaces

Over $\mathcal R$ the residual block vanishes.
The right equations determine $p,w,v'$ from $x$ with $S_1p=Ux$ and $w=-ZUx$.
On the left the successive solutions are $\delta=-A_2^{-1}B_2\eta$, $k=-V\eta$ and $g=A_1^{-\mathsf T}S_1^{\mathsf T}ZV\eta$.
The last constraint is $B_1^{\mathsf T}g=-C^{\mathsf T}\eta=0$.
In (11) the bottom rows force $-K_0^{-1}G\xi$ on the right, and the last columns force $-S^{\mathsf T}\lambda$ on the left.
These substitutions cancel $SG\xi$ and $G^{\mathsf T}S^{\mathsf T}\lambda$ respectively.
The projections onto $x$ and $\eta$ invert the parametrizations, proving freeness.

Only the $y_e$ contribute to the difference between the two entries of $G\xi$, giving the sum of the entries of $(Z-I)Ux$.
Thus both the original and the $D$-multiplied right frames are constant linear images of $J_U$ with recovery from $x,-w$.
In the left frame, $\eta$ and $S_1A_1^{\mathsf T}g=ZV\eta$ recover $J_V$.
The added exponent-one multiplier $-\sum_e k_e$ cancels the common ones and the new pair $(1,-1)$ in the constant rows of $B$.
The two selected positions in each row retain $-2k_e$, including at $e=0$.
After multiplication by $D$ this gives exactly $(2ZV\eta,2V\eta)$ on $(y,w)$ and zero elsewhere.
Since $V$ has full column rank, this also recovers $J_V$.
The two kernel equations give the stated inclusions, in particular $DB^{\mathsf T}Y_{\beta,1}=-A^{\mathsf T}Y_{\beta,2}$ for the remaining row block $Y_{\beta,2}$.

These constant injections admit left inverses which persist on exterior and tensor powers.
A change of basis over the truncated ring acts by invertible convolution on the coefficient columns through order $q-1$.
This also works separately in the two variables of the pairing, with coefficient conjugation in the left variable.

### Relations at one parameter

The divided derivative determinant of C230 applies to arbitrary distinct nodes with unequal positive multiplicities.
Changing to $\rho^e e^j$ has diagonal $j!\rho^j$, invertible at every node used here.
Taking initial orders with total length $L$ in the short case, or the first square set of coordinates in the long case, gives the claimed minimum rank.

The two sorted exponent lists give an alternant basis with $C_{a,b}(r)$ elements, including an empty group.
The polynomial rows on the first summand span its dual, and coordinate rows span the second dual.
Their exterior products in each group and tensor products across groups therefore detect all relations.
With grid slots $I$, the factors $f_{e_i}$ occur only in the first group and are nonzero.
The common point and common parameter give one factor $\beta^{\sigma_I}\exp(t\sigma_I)$, hence precisely $\sigma_I^j/j!$ in the coefficient test.
Repeated grid coordinates within a group already give zero by alternation, so the entire Cartesian grid is available.

For nonempty $I$ each grid variable has polynomial degree at most $q+r-2$ and $L\ge du+1\ge d(q+r-1)$.
Tensoring the one-variable left inverses separates the terms even on the subcollection using the same node in every slot.
This yields the polynomial identities for each node separately.
Only the empty test retains a sum over nodes.
The distinct nonempty subset sums are roots over the rational function field, and monic division gives a polynomial quotient by $H_s$.
The symmetry of $H_s$ preserves alternation in the quotient.
Its degrees $2^s-1$ in $T$ and $2^{s-1}$ in each $x_i$ leave strict degree bounds $m_0=q-2^s+1$ and $m_1=r-2^{s-1}$ respectively.
Conversely these bounds on the quotient suffice.
For $m_0>0$, cancellation of $H_s(0,x)\ne0$ imposes one surjective sum of the constant coefficients onto $\mathcal A_{m_1}$.
The nullity is $(dm_0-1)C_{a,b}(m_1)$, with zero nullity if $m_0\le0$ or the alternant space vanishes.
This proves (4), including $q=1$ and the specialization $R_{1,0}=d(q+r-1)+r-1$ for $q\ge2$.

### Pairing at two parameters

The factor $1/2$ cancels the surviving $2$ in the left lift.
The $y$ and $w$ coordinates contribute $V^{\mathsf T}Z(\overline\zeta)Z(z)U$ and $-C(z)$ respectively, and the latter vanishes modulo $t^q$.
With $v$ fixed by conjugation, the first contribution at $t^kv^p$ has entries $\theta^{i+j+k+p}F(\beta\overline\gamma)/(k!\,p!)$.
The four indices realize every order from zero through $2q+2r-4$.
At the nonzero product point the Euler change of derivatives has nonzero diagonal, proving both directions of the order test in (6).
The displayed identity uses the chosen bases and the vanishing test holds for every basis.
The variables remain independent even when $\gamma=\beta$.

Before summing the $y$ coordinates, the nonzero diagonal weights $f_e$ and the scalar factorials preserve the confluent rank at the distinct product nodes.
This gives (7) over all pairs.
Full dimension there gives no size estimate for a summed pairing.
The two spaces in the cross pairing can be orthogonal while each has a positive definite inner product.

### Full support and the two orders of growth

The floor errors are negligible uniformly for $1/100\le c_d\le h$.
Using $\log n\sim2l$ gives $r/q=O(1/(lh^2))$, $u\sim q$, $du/L\sim4c_dh^2/l^7=o(1)$ and $rq/(n\log n)\sim c_d$.
Also $d^2q/L\to\infty$.
The identity $P^{[2]}(z^2)=(-1)^dP(z)P(-z)$ keeps all squared roots with multiplicity and doubles the total logarithmic measure for monic $P$.
Degree preservation makes the square polynomial irreducible, and positive measure separates it from $P$ and excludes a root at one in either polynomial.

In (8) the term of amplitude three fixes alternating signs at the $m$ test points.
The resulting $2m-2$ circle roots and the reciprocal pair supplied by $P(3)=-8$ exhaust the degree with simple roots.
For a torsion root, the product of $\xi^{d-1}+\xi$ over its conjugates is integral by symmetry and has modulus strictly below one.
A zero factor forces $\xi^{d-2}=\xi^d=-1$, incompatible with $\xi^2=1$ for even $d$.
A nonconstant monic rational factor missing $\rho$ is integral by primitivity and has nonzero constant term.
All its roots lie in the closed unit disk.
The bounded integral coefficients of the polynomials on positive powers then force torsion, ruling out the factor.

Transitivity sends each chosen inverse-pair representative in turn to $\rho$ and all the others to the circle.
Taking absolute values isolates its exponent even for a torsion-valued product, including the real pair.
The signed coordinate vectors remain distinct after multiplication by any positive integer, so every power has $d$ conjugates.
Complex conjugation permutes the roots, and their products give $1+2m+4\binom m2=1+d^2/2$ distinct sums of exponent vectors.
This saturates (7).

Expanding $(1+z^d)^2-9(z^{d-1}+z)^2$ gives the middle coefficient $-16$ of $P^{[2]}$.
Odd $m$ makes the factors in (16) coefficientwise nonnegative after $z\mapsto-z$.
Since $N_0\ge D_0$ eventually, the endpoint contributions cover all $L$ positions.
The final geometric sum has only torsion zeros and the other added factors are coprime to $P$, giving precisely $K=u$.
The coefficient sums $8,36,2$ give the bound $2(\log 8+2\log 72)/100<1$ in (3).
The product point is one for $\gamma=1/\overline\beta$ and is one or a real root's square for $\gamma=\beta$.
The order there is at least $2u\ge2q+2r-3$.

Under (9), $Q$ is squarefree and monic of degree $D_1=2d+1$ and measure $3\mu$.
The finite estimate (4) of v9 allows a reducible squarefree input.
Here the divided derivative rows annihilate the shifts, their first square block has determinant of modulus at least one by the nonzero integral discriminant, and the last shift block has determinant one.
Normalizing these blocks gives complementary arrays with equal Gram determinants.
The Gram bound sums $j+1/2$ over $0\le j<2u$ to $2u^2$ per root.
The logarithmic volume is thus at most $6u(N_1-1)\mu+2D_1u^2\log N_1$.
For $t_1=N_1-2uD_1\sim N_1$, write $V_1$ for the covolume of the shifts.
Translating the pieces of the v7 cube of volume $2^{t_1}V_1$ into one fundamental cell gives overlap, hence a nonzero lattice difference of norm at most $2\sqrt{t_1}V_1^{1/t_1}$.
This proves (17) using only finite inequalities.

Removing initial zero coefficients preserves divisibility because $Q(0)\ne0$.
The remaining degree satisfies $g<N_1$, so $N_2\ge g$ and at least one endpoint enters each coefficient form.
The excluded assignments number at most $L(L+1)^{N_2}<(L+1)^{N_2+1}$, and the height cost is at most a factor $L^2$.
After division by $q$ and multiplication by $c_d$, the three error terms are bounded in order by $\sqrt\mu$, $h^4/l^6$ and $\log L/(\sqrt n\,h\log n)$, all tending to zero.
Thus (3) holds with limit zero, $\log H(F)=o(q)$ and $rq/(n\log n)\to\infty$ conditionally.
The exponent $q$ is a lower bound here.
The guaranteed product points are one and the squares of roots, which gives no general same-point assertion for a nonreal root off the circle.
Example (8) has measure $\log\rho>\log3$ and (9) assumes shrinking positive measures.
The uniform bound at nontorsion points remains open.

### Input and source scope

I checked the [v7 decision](../../claims/Yin_C_G1008_v7.md#decision-sharp-order) and the [v9 decision](../../claims/Yin_C_G1008_v9.md#decision-fixed-rank) against the relevant passages of [R3037](Yin_R_G3037_v1.md#finding), [R3038](Yin_R_G3038_v1.md#finding), [R3041](Yin_R_G3041_v1.md#finding) and [R3042](Yin_R_G3042_v1.md#finding).
The construction uses their finite arguments at the parameters above and needs no uniform estimate for the least measure from v9.
I also checked the selected [C230 decision](../../claims/Yin_C_G0230_v1.md#decision-complete-retained-proof-adoption) and [C165 decision](../../claims/Yin_C_G0165_v1.md#decision-current-complete-pair-orbit-home) at the uses covered by [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) and [R391](Yin_R_G0391_v1.md#whole-salem-monomial-finding).
I verified both local arguments directly, including cancellation of the within-node Vandermonde factors in C230.
I used these earlier findings only to check the scope of the inputs.

The cited passages support the uses listed below.
I used the local inspection records at statement and attribution depth without reopening the original editions or auditing their proofs.
Den09 supplies Haar probability and the root sum follows from Hay59 after removing any monomial at zero, retaining $\log|c|$ and counting boundary zeros with zero correction.
No division by degree occurs.
The v7 decision identifies the closed disk criterion in MV226, and the Graeffe calculation uses its forward transform with all multiplicities.
Dub23 attributes independence for the neutral pairs only.
The local argument supplies the real pair.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1008_v10.md#origin) | I checked which tests use one parameter and which allow two independent orders. |
| [Finding](#finding) | [C1008 v10](../../claims/Yin_C_G1008_v10.md#statement) | I checked (1) through (9) with the full support, height and sequence hypotheses. |
| [Finding](#finding) | [Equations](../../claims/Yin_C_G1008_v10.md#equations) | The Wronskian order, transposed block and size estimate give the required padded system. |
| [Finding](#finding) | [Kernel lifts](../../claims/Yin_C_G1008_v10.md#lifts) | I checked (11) through (13), both projections, the sign scalars, the minor ideal and basis invariance. |
| [Finding](#finding) | [Mixed ranks](../../claims/Yin_C_G1008_v10.md#rank) | The spanning tests and node separation give the exact dimension of the relation space. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G1008_v10.md#pairing) | I checked both Taylor orders, the conjugation convention, the equivalence in (6) and the span in (7). |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G1008_v10.md#scales) | I checked the uniform estimates in (15) and the conditions for the minimal polynomial of a square. |
| [Finding](#finding) | [Conjugates](../../claims/Yin_C_G1008_v10.md#roots) | I checked the root count, irreducibility, degrees of powers and the product set. |
| [Finding](#finding) | [Example (8)](../../claims/Yin_C_G1008_v10.md#example) | I verified full support in (16), the height cost, exact order and both specified pairings. |
| [Finding](#finding) | [Example (9)](../../claims/Yin_C_G1008_v10.md#conditional) | I verified (17), full support and the limiting estimates under the sequence assumption. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1008_v10.md#limits) | I checked the special ranks and the restrictions on conclusions from the two examples. |
| [Finding](#finding) | [C1008 v9](../../claims/Yin_C_G1008_v9.md#statement) | I matched both exponent lists and the three rounded sizes. |
| [Finding](#finding) | [C1008 v9](../../claims/Yin_C_G1008_v9.md#minors) | Polynomial equivalence transfers rank and divisibility at the stated size. |
| [Finding](#finding) | [C1008 v9](../../claims/Yin_C_G1008_v9.md#transpose) | I checked the binary transpose with direct closing conditions. |
| [Finding](#finding) | [C1008 v9](../../claims/Yin_C_G1008_v9.md#orders) | I checked the defining pivots and the residual block before sign conversion. |
| [Finding](#finding) | [C1008 v9](../../claims/Yin_C_G1008_v9.md#volume) | I applied (4) to $Q^{2u}$ with length $N_1$ and shift count $t_1$. |
| [Finding](#finding) | [C1008 v7](../../claims/Yin_C_G1008_v7.md#hankel) | The calculation in (5) applies at the present column count. |
| [Finding](#finding) | [C1008 v7](../../claims/Yin_C_G1008_v7.md#equations) | I checked the cost of fresh outputs and the unit triangular binary operations. |
| [Finding](#finding) | [C1008 v7](../../claims/Yin_C_G1008_v7.md#digits) | Balancing and unit triangular elimination give the counts in (7) and (8). |
| [Finding](#finding) | [C1008 v7](../../claims/Yin_C_G1008_v7.md#signs) | I checked padding, row types and the two added pivots. |
| [Finding](#finding) | [C1008 v7](../../claims/Yin_C_G1008_v7.md#upper) | The closed disk argument applies to a monic integral factor with nonzero constant. |
| [Finding](#finding) | [C1008 v7](../../claims/Yin_C_G1008_v7.md#multiple) | I checked the finite lattice comparison in the image space of the shifts. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | The coefficient argument for (2) permits unequal positive multiplicities. |
| [Finding](#finding) | [C165 v1](../../claims/Yin_C_G0165_v1.md#off-pair-salem-ratio-proof) | Section 1 isolates each exponent modulo torsion, including the real pair. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit's deduction of the total one-variable root sum. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the sign and preservation of multiplicities in revision 25cfec7, Section 2(g). |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the attribution for the v7 closed disk criterion in revision 25cfec7, Section 3. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for primitive products over the integers. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 in the Kea Books edition, page 100, for the integral product over conjugates and the power polynomials. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked Theorem 3.10 and Remark 3.14 in the Kea Books edition, pages 44–46, for the orbit of a root. |
| [Finding](#finding) | [Dub23](../literature/Dub23/Yin_U001.md#dub23-u001) | I checked the neutral-pair attribution in Section 2 on page 863 before Lemma 5. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the divided derivative normalization in the Russian edition, pages 416–417, Lemma 4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention in arXiv v2, Section 9, for the squarefree input in v9. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the singleton comparison in arXiv v2, Theorem 1.1, for the positive definite row Gram matrix in v9. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | I checked the strict volume attribution in the Spring 2019 notes, Section 1.3, pages 10–11, with the image lattice argument proved in v7. |
