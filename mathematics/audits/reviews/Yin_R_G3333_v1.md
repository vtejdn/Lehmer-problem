---
author: Yin
---

# Rotated simple poles and the two correction bounds in C1028 v15

## Finding

I find (1), the exclusion under (7)–(8), and the lower bounds (3), (5) and (6) valid under the stated hypotheses and the source limits below.
The coefficients of $\log\log\log d$ are respectively $1/8$, $1/16$ and $1/8$ in the three lower bounds.
The rational freedom after (4) concerns the admissible congruence, with a qualification for a prescribed denominator explained below.

I completed this intermediate proof review for Sheng Yin at 2027-01-01T13:45 UTC as a delegated Codex reviewer in a fresh isolated context.
Sheng Yin is the human author of this record.
I had no role in developing or repairing the proof.
I checked the entire working file [C1028 v15](../../claims/Yin_C_G1028_v15.md#statement) at SHA-256 `B13876719105D3ACD1260B91BAFE8F6483D00CEB27B8B4920F9FAB1E5493C0B1`.
I first reconstructed the argument from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
Those bodies state their own source limitations.
I then checked the applicable input decisions, earlier findings and local source records.
I used no development dialogue, author defense or prior assessment of this candidate.
The reference to v13 identifies the origin of the trace question and supplies no premise.

### The local quotient and its multiplicities

Gauss's lemma gives integral monic factors in any monic factorization of $\Phi_p(1+Y)$ over the rationals.
Both positive-degree factors would reduce to powers of $Y$, contradicting the constant coefficient $p$.
Thus $\mathbb Z_{(p)}[\pi]$ is free of rank $p-1$ with reduction $\mathbb F_p[Y]/(Y^{p-1})$ modulo $p$.
An element nonzero modulo $\pi$ has invertible multiplication matrix modulo $p$, hence unit determinant over $\mathbb Z_{(p)}$.
The equation for $\pi$ gives $\pi^{p-1}=p$ times a unit.
Separation by the powers of $p$ gives a finite valuation for every nonzero element, and negative valuation precludes integrality by a monic equation.
This identifies the localized integer ring, with one prime, residue degree one and ramification index $p-1$.
The rotated polynomial is primitive since its nonzero coefficients have unit modulus there.
Consequently the dimension of the displayed quotient in $X,Y$ has weight $\log p/(p-1)$.

For any further extension, diagonalize multiplication on the free module modulo the monic $P$ before reducing modulo $p$.
Each diagonal valuation truncated at the valuation of $p$ scales by the relative ramification index, including the full truncation for a zero entry.
The logarithmic weight scales by the residue degree and their products sum to the extension degree above each prime.
This proves invariance for primitive representatives and for fixed integral representatives.
This argument needs no irreducibility of $P$ in (1), and the constant monic case gives zero on both sides.

After scalar extension and decomposition at $z$, put $u=X-z$.
When $b_z<m_z$, at least one coefficient of $(1+Y)^j$ after division by $u^{b_z}$ survives at $u=0$.
Before truncation, the first $r$ coefficients in $Y$ are obtained by a matrix with determinant equal up to sign to the Vandermonde product of the occupied residues divided by $\prod_{i=0}^{r-1}i!$.
This is nonzero even for $r=p$.
Truncation therefore leaves a quotient modulo $u$ of dimension at most $r-1$, including dimension $p-1$ if the entire reduction disappears.
Lifting its generators and iterating modulo the nilpotent $u$ bounds $\dim(C/DC)$ by $m_z(r-1)$.
Multiplication by $u^{b_z}$ maps $C/DC$ onto $u^{b_z}C/u^{b_z}DC$, and $C/u^{b_z}C$ has dimension $b_z(p-1)$.
For $b_z=m_z$ the latter term already accounts for all of $C$.
The chosen class contributes its truncated order at $z$, at least $b_z$, to $l_p(A)/\log p$.
Summing with $\sum_z m_z=d$ proves (1) with all repeated factors retained.

### Reduction to a sparse presentation

I used natural logarithms and probability arclength.
Removing powers of $X$ and applying centered Jensen gives the total root sum with the logarithm of the leading modulus, including multiplicities and zero radial correction for circle roots.
Factoring $G$ out of each maximum leaves its absolute polynomial height, the embedding average of $I(f^\sigma)$ and the sum of positive finite log norms of $f$ divided by the field degree.
The polynomial height is nonnegative by applying the product formula to the leading coefficient.
Finite coefficient maxima multiply by reduction of primitive factors, so $0\le\Lambda_p(f)\le T(F,G)$ for every presentation.
The same local degree count as above and equal replication of embeddings allow any common finite extension.

For fixed $\delta,\epsilon$, an unbounded deficit in (3) gives $k=e^{4T(F,G)}\ge1$ and $k^2/\log x\to0$, since $\log\log\log d=\log\log x$.
The common coefficient $1/p$ at order $-1$ on the whole orbit meets v8 (2) with integer $p$, including in the presence of the other poles.
Its upper bound $O(\log(2+x)+\exp(O(k)))$ for $\log(2+\log p)$ is $x^{o(1)}$, hence eventually at most $x^{\delta/3}$.
For height $H=T(F,G)$, the common box of C904 v309 has dimension and log radius $O(e^{4H})$, with $\log(2s_0)=O(e^{8H})$ for its set of shifts and joint coefficient height at most $2s_0 H$.
These give (7)–(8) uniformly in the field.
In the box argument the averaged squared coefficient mass is at most two, and the exterior row bound with $\tau=c e^{-4H}$ forces a dependence by giving mean log determinant strictly below $-2s_0H$ at full rank.
The signed minors then cost at most $2s_0H$.
No degree or support bound on the original rows enters.

### One relation and the saving in its derivative

Starting with (7)–(8), counting the box gives an integer $s\ge2$ with $\log s=O(k^2)$, so $s$ and the coefficient height are bounded by $x^{o(1)}$.
All roots of $P$ are poles, so $P$ divides $V$ and all coefficient conjugates of $V$.
In their span the pivot-normalized basis is Galois fixed, and each row is represented by signed minors.
The determinant factor at infinity is at most $s!$ and the finite bounds use only products of maxima.
Thus a primitive integral row supported inside $V$ has log length at most $J_0=1+\log s+\log(s!)+s h_{\rm coeff}(U,V)=x^{o(1)}$.

For a minimal vanishing subsum, the suffix beyond a gap $a$ shifted to start at zero has nonzero integral norm at most $\exp(dJ_0-a\mu)$ by using the prefix on exterior roots.
This gives span at most $dW_0$ with $W_0=(s-1)J_0/\mu$.
Each root is a nontorsion unit of height $\mu/d$, so Vou96 gives $\mu^{-1}\ll x^3$.
A minimal rational dependence within those positions, shifted to start at zero, gives $L$.
Its signed maximal minors on independent conjugate rows are a common nonzero algebraic integer times the primitive vector, by an integral combination of its coordinates.
Averaging over the splitting field bounds $\log\ell(L)$ by $J_1=\log(s!)+(s-1)^2J_0$.
Every proper subset of the chosen powers is rationally independent, so $XL'$ is nonzero at $\alpha$ and every nonempty proper subsum has nonzero integral norm.
Evaluation at the conjugates bounds the log norm by $dJ_2$ with $J_2=J_1+W_0\mu=x^{o(1)}$.

Put $B=\lfloor p^{1/(2s)}\rfloor$.
Eventually $B\ge2$ and $W_0B^{s-1}<p$.
For $L=\sum_i c_iX^{e_i}$ the simultaneous box argument gives $1\le j\le B^{s-1}$ and residues $r_i\equiv je_i\bmod p$ of modulus at most $p/B$, with $r_0=0$.
If all vanished, the exponents would be divisible by $p$ and $\alpha^p$ would satisfy an equation of degree at most $dW_0/p<d$.
Thus $L_1=\sum_i c_i r_iX^{e_i}$ is nonzero at $\alpha$ by rational minimality.
Modulo $(p,P)$ the ideal of $L_1$ lies in that of $L'$.
The integral cokernel of multiplication by $L_1$ maps onto the reduced quotient by $L_1$, which maps onto the quotient by $L'$.
The multiplication determinant and $\ell(L_1)\le(p/B)\ell(L)$ give
$$
l_p(L')\le d(\log p-\log B+J_2)\le d\log p-d\log p/(3s),
$$
since $s(J_2+\log2)=o(\log p)$.
This retains the actual derivative.

The length bound gives $\ell(L)<p$, and the same power-degree argument gives at least two occupied residues.
Any one class is a proper subsum with $l_p(A)\le dJ_2$ by the integral determinant comparison.
Every listed rotation is primitive, so (1) bounds the sum in (11) divided by $d\log p/s$ by
$$
\frac{b_0sJ_2}{\log p}+\frac{b_0s^2}{p-1}=o(1).
$$
Here $b_0/\log p\le x^{-\epsilon}$, and the estimate counts repetitions and permits an empty list.

### Projection of the product and preservation of orders

Distinct roots in $\Omega$ have distinct $p$th powers by the degree hypothesis.
Thus distinct rotations give disjoint orbits in characteristic zero.
The third row contains one copy of the original relation and one rotated copy per list entry, so its original image covers every nonzero nontorsion pole to its full order.
Using one representative per position of the two rows permits all these lifts on the same positions of $V$.
The product of all three rows has nonzero image and diameter at most $2(b_0+3)\sqrt m R_0$.
Its image length parameter in v9 can be taken to be
$$
J=1+2h_{\rm coeff}(U,V)+2\log s+(b_0+1)\log\ell(L).
$$
Indeed rotations preserve each coefficient modulus at every embedding and finite prime, the finite log term adds and the archimedean log length is subadditive.
Both $\log W$ and $\log(2+J)$ are $O(\log x)$ even with the whole list.
With $\eta=x^{-10}$ the threshold in v9 has log size $O(\log x)$, and the covolume bound by its $m$th power gives (12).
In particular $2\eta\log(2+Z_0)<\log 2/192$ eventually.

Take $Q$ equal to the full third row on the quotient.
For an irreducible factor of the reduced denominator with order exceeding its order in $Q$, a nontorsion image root of multiplicity $j$ requires another geometric factor through it.
Otherwise the pole order would exceed the covering order after both are multiplied by $j$.
The image radical before removal of repetitions therefore leaves at least $j$ copies after division by the radical of the image.
The two height comparisons in v9 (A) bound the factor height by $2\eta$, so the directional lower bound excludes support rank at least two.
A rank one geometric prime is a binomial in a primitive direction.
In each direction the whole excess product divides the second row, so multiplication within cosets shows it divides the polynomial on the line through any fixed support point.
A second point on that line is necessary and determines its direction up to sign, giving at most $s-1$ directions.
An integral functional nonzero there bounds the line degree by $Z_0$.
This supplies $D_i\mid H_i$ with all multiplicities and $2\le\#H_i\le s$ independently of the expanded third row.

The integer construction in C147 v311 preserves signed values through $T_0$ on the tested ball and avoids that interval for every larger value.
Fixing the free coordinates modulo a pivot determinant gives integral solutions, and a grid with more choices per free coordinate than excluded hyperplanes avoids all exclusions.
In full rank the unique solution already works.
The bound $\lVert w'\rVert_\infty\le T_0(2mR_*)^{O(m)}$ yields
$$
\log(2+N/d)\le\log(1+\log p)+O(\log x+m\log(2mR_*))\le2x^{\delta/3}.
$$
The short kernels agree, so the map descends to $\Gamma$ and v9 applies to it.
The representatives have pairwise distances at most $R_*$, hence preserve both coefficient lists.
Each lifted relation has original span at most $dW_0<T_0$ and is translated intact, so the entire third image changes by a monomial.
Each line has a surviving difference, giving $1\le T_i\le N$ after possible reversal of both polynomials.

At a fixed $\gamma$ let $l$ be the original denominator order.
The simple pole and the Vandermonde matrix on occupied exponents give orders $l,l-1$ for $V,U$ with $1\le l\le s-1$.
Joining positions at distance at most $T_0$ gives the same blocks for both maps, with all internal differences preserved along paths.
For a nonzero partial sum across a gap of length $a$ in a vanishing row, the product formula on that sum gives $a\mu/d\le h_{\rm coeff}+\log s$ by using the lower part at exterior embeddings and the upper part at interior ones.
Finite places use that $\gamma$ is a unit.
Here $T_0\mu/d\gg(1+\log p)x^7$ and the left side of the candidate's gap test is at most $x^{1+o(1)}+x^{o(1)}\log p$.

After removing the block origins, each Euler derivative of order $i$ costs at most $i\log(1+sT_0)$ in height.
Below the order of the sum, each derivative of a translating monomial multiplies a lower block derivative already zero by induction.
The gap test forces the remaining derivatives to vanish block by block.
Identically zero sums split by disjoint supports, and a missing block entry has infinite order.
Thus the order equals the minimum block order for either map, including order zero.
In the coordinate $X=\gamma e^z$, the ratio of leading coefficients is $l\theta^{l-1}U(\gamma)/\theta^l V(\gamma)$ since $e^z-1=z+O(z^2)$.
For the resulting equation $\theta^l V-pl\theta^{l-1}U=0$ at $\gamma$, the translated combination of block derivatives has at most $s$ positions and archimedean multiplier at most $2sp(1+sT_0)^s$.
The integer multipliers do not increase finite maxima.
The same gap test includes the extra $\log s$ and gives the equation on each block.
This proves (2) after reassembly for each root separately, allowing $l=1$ and different $l$ across the orbit.

### The weighted inequality

All factors have nonzero images under the new map.
Specializing the divisibility on $\Gamma$ and cancelling gives
$$
D_*\mid (L/P)\prod_{\xi\in\mathcal E}L(\xi X)\prod_iD_i(X^{T_i})
$$
up to a unit, since the reduced denominator has one copy of $P$.
At a prime above $p$ write $c(A)$ for the minimum coefficient valuation and $r=\max(0,c(V)-c(U))$.
For $f_*=N_{\mathfrak p}/(P D_{*,\mathfrak p})$ with primitive denominator, preservation of coefficient lists and additivity of $c$ give integral $\pi_{\mathfrak p}^rN_{\mathfrak p}$.
The Laurent polynomial $\pi_{\mathfrak p}^r(pN_{\mathfrak p}-XP'D_{*,\mathfrak p})$ vanishes on all $d$ roots in characteristic zero.
Monic division after a shift gives zero integral remainder.
Modulo $(p,P)$ the first term vanishes and $X$ is invertible.
The displayed divisibility persists for primitive representatives by the same content calculation, and $L/P$ is integral and primitive there.
Multiplication by the complementary factor gives the zero product with $\pi_{\mathfrak p}^r$, the actual $L'$ by $P'(L/P)\equiv L'\bmod P$, and the primitive rotated and directional factors.

Writing $e=\operatorname{ord}_{\mathfrak p}p$, the whole ring has length $de$ and the multiplier costs $d\min(r,e)$.
Product subadditivity and extension invariance give (13), since the weights sum on $e$ to $\log p$ and on $r$ to $\Lambda_p(f)$.
This avoids any division by $P'$ modulo $p$.

For v10 (10) the common relation is $L$, the width and norm inputs are $W_0,J_2$, and the sparse multiple is $H_i$ of degree at most $Z_0$.
A nonunit root contributes an invertible primitive reduction, either a monomial or a constant.
For the unit roots the common residue subsum in the large period case is proper by the full power degrees.
The class images in v10 form a subquotient after scaling, so that coefficient is charged at most $(s-1)dJ_2$ per direction.
The exponent difference determinant is a single integer across all primes.
Thus (10) applies with no coprimality condition on $T_i$ and no factor for field degree or for the number of constants on a line.
With $B_0=\lceil\exp(x^{\delta/2})\rceil$, multiplying the three contributions in the candidate's maximum by $s^2$ bounds them respectively by
$$
\exp(-x+x^{\delta/2+o(1)}),\qquad
\exp(-x^{\delta/2}+2x^{\delta/3}+o(x^{\delta/2})),\qquad
x^{-\delta/2+o(1)}.
$$
They all tend to zero.
Summing at most $s-1$ directions, adding (11) and using $s\Lambda_p(f)=o(\log p)$ leaves $o(d\log p/s)$ beyond the derivative in (13).
This contradicts (10) of v15 and proves the exclusion and (3).

### The invariant term and the factor of two

At every prime above $p$, the numerator of $J-A(X^p)/(pB(X^p))$ over $B(X^p)PC$ is integral by (4) in the full ideal.
The denominator has norm one by the local unit condition on $B$ and primitivity of $P,C$.
Rotation is an isometry of the finite Gauss norm and fixes the subtracted fraction.
The ultrametric inequality gives norm at most one for $f$ there.
At every other finite place the integer $p$ is a unit and the original $J$ gives the same conclusion.
Consequently $Df$ is integral for the displayed primitive $D$.
The cyclotomic factors have only torsion zeros, and $XP'/P$ has coefficient one at order $-1$ in the multiplicative coordinate.
The disjointness of the orbits gives coefficient $+1/p$ for $f$ at every original root, and the only other nontorsion poles are simple on the one rotated orbit.

At each embedding the rotation angle can change, while probability arclength and all coefficient moduli under rotation are preserved.
For $q=g/p<1/2$ the reflected kernel of C992 v1 satisfies $\Re K\ge0$ on the regular circle and $|XP'/P-g|=g|\Im K|$ by reciprocity and the root expansion.
Hence $\max(1,|XP'/P-g|/p)\le|1+qK|$.
The right side has log mean $\log(1+q)$ by Jensen on numerator and denominator, since $K(0)=1$ and $1+qK$ has neither zeros nor poles in the open disk.
Thus $I(R/(pP))\le\log 2+\log(1+q)$.
The sum inequality for $I$ and $m(D^\sigma)=2\mu$ give $T(Df,D)\le2h_E+O(1)$ independently of the signed cyclotomic product, even empty or with repetitions.
Since $p>d$, (3) with $(\delta,\epsilon)=(1,1/2)$ and one rotation gives (5) with an absolute constant.

Over $\mathbb Q$, (4) permits any difference $\bar E/\bar C-\bar R/\bar P$ represented by a rational function of $X^p$ over $\mathbb F_p$.
For a fixed $C$, existence of a Laurent $E$ still requires that multiplication of the resulting sum by $\bar C$ clear its nonzero finite poles.
For example a new pole outside the zeros of $\bar P\bar C$ prevents such a lift.
If $C$ may vary, every finite nonzero pole over $\overline{\mathbb F}_p$ has finite multiplicative order, so a sufficiently high power of $X^a-1$ for a common multiple $a$ of those orders clears them all.
This is an allowed cyclotomic product and the resulting Laurent coefficients lift to integers.
The bound (5) only assumes the given data satisfy (4).

### The trace lift and the sharper coefficient

Reciprocity gives $P=\prod_{\gamma\in\Omega}(1-\gamma X)$, so logarithmic differentiation gives $R/P=\sum_\gamma(1-\gamma X)^{-1}$.
The series is integral since $P(0)=1$.
For a positive period $n$ its reduction multiplied by $1-X^n$ terminates, and $V_n=X^{-n}(1+X^n)(1-X^n)$ gives the asserted Laurent property.
The rest uses only that property, even if $p\mid n$.

The identity $\bar P\bar Z=\bar V_n(\bar R-g\bar P)$ and its substitution at $X^p$ transfer from $\mathbb F_p$ to $\mathcal O_K/p\mathcal O_K$.
Clearing both denominators there and using the congruence for $Q$ gives integral $DJ$ in (14) with no division in a nonreduced ring.
The two factors of $D$ have no common root since $h(\gamma^p)=p\mu/d>\mu/d$.
At $\gamma$ the term $-Z(X)/p$ gives coefficient $V_n(\gamma)/p\ne0$, so $J$ is nonzero.
The bounds $I(V_n)\le\log2$ and $g/p<1/2$ with the preceding circle estimate give $I(Z/p)=O(1)$.
The power map preserves probability arclength, so $m(D)=2\mu$ and each of the two $Z$ terms costs $O(1)$.
Integrality of $DJ$ and primitivity of $D$ give $T(DJ,D)\le h_Q+O(1)$ with just one occurrence of $Q$.

In the rotated difference $Z(X^p)$ cancels identically.
Division by $V_n(X)$ restores $1/p$ on $\Omega$ and leaves simple poles on $\zeta^{-1}\Omega$ since $V_n$ is nonzero on both orbits.
Every finite norm of $J$ is at most one, rotation preserves it, and $V_n$ has norm one.
Thus $\Lambda_p(f)=0$ and $P(X)P(\zeta X)V_n(X)$ gives an integral numerator for $f$.
This denominator has measure $2\mu$ at each embedding and $I(1/V_n)=I(V_n)$ since $m(V_n)=0$.
The resulting height is at most $2h_Q+O(1)$.

An unbounded deficit in (6) gives $k=e^{4h_Q}$ with $k^2=o(\log x)$.
At the doubled height v8 (2) still bounds $\log(2+\log p)$ by $O(\log(2+x)+\exp(O(k^2)))=x^{o(1)}$.
For the box use (14) on $J$ before rotation, giving dimension and log radius $O(k)$, a support bound $s_0$ with $\log(2s_0)=O(k^2)$ and joint coefficient height $\exp(O(k^2))$ or less.
A common shift by $a$ in the old rows contributes the common unit $\zeta^a X^{2a}$ to the new rows.
Sums of two old positions double the radius and the shifts by $\pm n$ need only one new generator, with zero coordinate for the numerator.
At each embedding a new coefficient has modulus at most $2s_0^2$ times the square of the old joint maximum.
At each finite prime the square alone suffices.
Thus the joint height is at most twice the old height plus $\log(2s_0^2)$, even with cancellations and changing fields.
The new numerator is nonzero by the pole calculation.
This proves (7)–(8) with the original $k$ and one rotation at $(1,1/2)$, contradicting the exclusion.
It yields the absolute constant in (6) uniformly over all permitted $n,K,Q$, including arbitrary multiples of $p$ added on arbitrary Laurent supports.
It uses no restriction on a grid remainder.

### Source completeness and limits

I found the local evidence adequate at the cited depths.
The twelve input Claim bodies through their last prose line with one final LF match the SHA-256 digests in their selected findings.
I checked the relevant passages in R3314–R3321, R3323–R3324 and R3326–R3327 for C1028 v7–v12, R2861, R2875 and R2224 for C904 v309, v313 and v286, R2555 for C147 v311 and R2829 and R2957 for C992 v1 and v27.
The use of v12 is of specific arguments with full pole coverage supplied here by the product.
It imposes no small total height assumption on the rotated poles.
Likewise the descent and box from C904 v309 use no bounded length gap theorem.
I used the recorded Gauss and centered Jensen inspections and Vou96 Corollary 2 at statement depth.
I retain the first minimum and prime interval evidence limits of v9.

The sparse exclusion starts with the explicit prime ceiling.
For the two deductions of that ceiling from v8, rational descent there precedes the estimates in the auxiliary fields.
The archimedean mean of $\log^-|1-\sigma z|$ is at most the excess in ND26 Theorem 2.1, since subtracting the first finite orders leaves nonnegative remaining orders.
In v8 the auxiliary evaluations and the two distinct images ensure $z\ne0,1$, and the factor $r^{32^{18}}$ multiplies the discriminant term too.
The covering substitution recorded in ND26 U001 suffices independently of the unchecked sharper attribution on page 7.
The two U001 files for ND26 and Ser26 and R2334 match the digests in R2337.

For Ser26 at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, width $27\le32$ is permitted and the point and valuation sets precede both tests.
The first family's simultaneous decay and the strict degree bound on the elimination coefficients give a value of modulus at most $e^{-t}$ on the second set.
A first coordinate of modulus greater than one forces $t>0$ and a dominant leading term of modulus at least one.
Thus the second family can test one, contradicting unitality in the proof of Lemma 2.3.
The range and chain declarations are intermediate theorems outside the direct challenge targets.
Reliance extends to the reported build and external checks, the export's fidelity and correspondence to that release and the checkers' trusted foundations.
J218 traces references without type checking.
I used the local inspections without rereading the original publications, rebuilding the formalization, replaying kernels or independently proving Witt vanishing.
The cost of truncation and the construction of corrections of small cost remain outside the conclusion.
I make no Task determination.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#statement) | The orbit, measure, list and uniform height bound are those of (2)–(3). |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#origin) | Rotation fixes substitution at the prime and has trivial residue. |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#rotation) | I checked the local ring and normalization in (1). |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#multiplicities) | The dimension bound retains both nilpotent variables. |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#frobenius) | I checked the hypotheses and quantifiers of (4)–(6). |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#sparse) | A deficit in (3) implies (7)–(8). |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#relation) | One rational relation supplies (9)–(11) for the full list. |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#product) | The third row covers pole orders and yields (12). |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#compressed) | The moved rows preserve the leading coefficient at every root. |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#charge) | I checked primitive division, (13) and the contradiction. |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#invariant) | Cancellation in (4) gives the doubled cost in (5). |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#trace) | The box at (14) preserves the coefficient in (6). |
| [Finding](#finding) | [C1028 v15](../../claims/Yin_C_G1028_v15.md#limits) | I checked the source assumptions and limits on grid conclusions. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | Equation (7) separates finite excess and the circle integral. |
| [Finding](#finding) | [C1028 v8](../../claims/Yin_C_G1028_v8.md#statement) | Equation (2) bounds the prime for order $-1$ and coefficient $1/p$. |
| [Finding](#finding) | [C1028 v8](../../claims/Yin_C_G1028_v8.md#inputs) | The asymmetric estimate retains the field and discriminant terms. |
| [Finding](#finding) | [C1028 v8](../../claims/Yin_C_G1028_v8.md#application) | The centered derivative gives the uniform circle cost. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shifts and minor bounds at both heights. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#descent) | Equations (5)–(6) give an integer row inside the denominator. |
| [Finding](#finding) | [C1028 v11](../../claims/Yin_C_G1028_v11.md#width) | The gap norm controls span and (5) bounds finite indices. |
| [Finding](#finding) | [C1028 v11](../../claims/Yin_C_G1028_v11.md#derivative) | The primitive minor estimate and simultaneous residues apply. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#circuit) | Equation (9) saves length for the full derivative. |
| [Finding](#finding) | [C1028 v9](../../claims/Yin_C_G1028_v9.md#heights) | The image log length is subadditive over all factors. |
| [Finding](#finding) | [C1028 v9](../../claims/Yin_C_G1028_v9.md#statement) | I checked (A) and the pole order case of (2)–(4). |
| [Finding](#finding) | [C1028 v9](../../claims/Yin_C_G1028_v9.md#poles) | An excess factor forces multiplicity in the radical quotient. |
| [Finding](#finding) | [C1028 v9](../../claims/Yin_C_G1028_v9.md#directions) | Integral widths bound line degrees and the number of copies. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#directions) | Equations (12)–(13) retain whole products on a line. |
| [Finding](#finding) | [C147 v311](../../claims/Yin_C_G0147_v311.md#vector) | The solution of (6) preserves short signed differences. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#move) | I checked the span in (14) and translation of each relation. |
| [Finding](#finding) | [C904 v286](../../claims/Yin_C_G0904_v286.md#cut) | The product formula controls gaps over the common field. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#orders) | I checked the block induction and (15)–(16) at $(1,p)$. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#lengths) | The proof of (20) permits additional primitive factors. |
| [Finding](#finding) | [C1028 v10](../../claims/Yin_C_G1028_v10.md#statement) | The local ring uses the full valuation of the modulus. |
| [Finding](#finding) | [C1028 v10](../../claims/Yin_C_G1028_v10.md#global) | I checked extension weights, product lengths and (10) on each line. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#sum) | The three scaled errors vanish after multiplication by $s^2$. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | The reflected kernel controls the regular circle and its log mean. |
| [Finding](#finding) | [C992 v27](../../claims/Yin_C_G0992_v27.md#grid) | Reciprocity gives the integral trace expansion at zero. |
| [Finding](#finding) | [C1028 v7](../../claims/Yin_C_G1028_v7.md#sources) | I checked the evidence limits inherited by v8. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 on pages 162–163 supplies multiplicativity of content. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv 0905.0604v1 fixes Haar probability and natural logs. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#root-formula-scope) | The root formula includes the logarithm of the leading modulus. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR Part I (1.2) on pages 3–4 allows boundary zeros. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 on page 4 of the author manuscript at statement depth. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#nd26-u001) | Hexagon 2612.05226v1 Theorem 2.1 on page 6 bounds the excess. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#approximation) | The substitute covering bound gives the required auxiliary height. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#witt) | Lemma 2.3 uses the decay and constant tests in that order. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#auxiliary) | The elimination coefficients have strictly smaller weight. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#conclusion) | The absolute constant covers bounded parameters and small heights. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#parameters) | The range declaration permits the specified degree and height terms. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#charts) | The two families have total width 27. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#chain) | One chain serves both successive tests. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#verification) | I checked the reported build and release assumptions. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the limits of the selected export comparisons. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the uniformity and reliance on the two-step input. |
