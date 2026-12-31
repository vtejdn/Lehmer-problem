---
author: Yin
---

# Independent review of nontorsion frequencies in cyclotomic power sums

## Finding

I found no gap in the stated results of [C1004 v32](../../claims/Yin_C_G1004_v32.md#statement) or in its conditional implication from (17).
The rank bound uses agreement starting at index one.
The mixed difference calculation obstructs a sufficient length test based on adding ranks.
It gives no example of matching sequences that fail to agree globally after masking.

I reviewed the entire working candidate at `2026-12-31T03:03` UTC for Sheng Yin in a fresh isolated agent context.
The SHA-256 of the file was `3A89863CE48EF552F03555AA3A6D22E9008B7D0AD58ACB9A97297FC7DC263044`.
I took no part in developing the proof.
The assignment supplied the research scope and earlier adoption identifiers.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant input selections, earlier review coverage and local source records.
I independently checked the calculations below and used no earlier verdict to establish a step of v32.

### Extension at one layer

For a term $f(j)\lambda^j$, applying the shift minus $\lambda$ once takes a forward difference of $f$ times $\lambda$.
A shift minus any other base $\beta$ preserves the degree and multiplies the leading coefficient by $\lambda-\beta$.
Thus the annihilator of order $r$ has invertible end coefficients, and omitting the factors for one chosen base isolates a nonzero polynomial there.
This proves propagation from $r$ consecutive zeros and uniqueness of the full complex coefficients.
Rank zero already means the empty sum.
Under $j\mapsto qj$ the leading coefficient acquires the nonzero factor $q^{\deg f}$, and merging coincident powers can only reduce the total rank.

Inclusion and exclusion among all roots of unity of order dividing $m$ gives $c_m(j)=\sum_{\ell\mid(m,j)}\ell\mu(m/\ell)$.
Splitting coprime divisors gives multiplicativity and (9).
For $p\nmid j$ the two indicator changes at valuations $k$ and $k+1$ have weights $p^k$ and $-p^k$ respectively.
At $k=1$ the factors multiplying $c_\ell(j)$ in $c_{m/p}(j)$ for $m=p^h\ell$ with $p\nmid\ell$ are $1,-1,0$ for $h=1$, $h=2$ and $h\ge3$ respectively.
The mask vanishes at every multiple of $p$.
Distinct primitive classes give exactly $E_{p,k}(a)$ bases before masking.
The two dilations cost at most $2r$, and the mask doubles each side's rank at most.
The first $\lfloor N/p^k\rfloor$ indices use only observed values, so (3) suffices even at equality.
Powers and rotations preserve torsion type, which gives both parts of (4) wherever the mask is nonzero.

For complete torsion classes with constant weights, subtracting their layer gives $B_{p,k}(b,j)=0$ off the multiples of $p$.
Every remaining order is prime to $p$, so removing all factors of $p$ from the index gives vanishing everywhere and coefficient uniqueness gives (6).
Applying the same mask directly to the residual equality costs $4\operatorname{rank}V+2E_{p,k}(b)$.
Under (7) the residual identity therefore extends globally, and the two sides have disjoint torsion types and must vanish separately.
This proves (6) and both identities in (4) under (7), including vanishing residual sums.

### A common class and the cost of exceptions

On classes modulo roots of unity, every positive power is injective.
A cycle of prime arrows would make a nonzero power of a nontorsion base torsion.
The finite graph for the union of all selected primes therefore has a source $A$ usable simultaneously for every layer.
In the masked identity projected to $A^{p^{k-1}}$, the smaller dilation can receive terms only from $A$.
The larger one would require a predecessor $B$ with $B^p=A$.
Rotation stays within a class, so even complete cancellation under powering leaves (11) valid for the contribution $F$ of $A$.

The consecutive layers from either test force vanishing throughout the valuation ranges $0\le v_p(n)<K_p$.
Consequently $F$ is supported on multiples of $H=\prod_p p^{K_p}$.
Comparing $F_n$ with $\xi^n F_n$ at the original bases forces every orbit to contain $H$ bases with the same polynomial.
Thus $0<\operatorname{rank}F\le\operatorname{rank}V$ and $H$ divides the first rank, including $H=1$.
For the example supported on multiples of $p^2$, both terms vanish at the first layer off $p$.
The second layer at $j=1$ compares $2^{p^2}$ with zero.

An unequal first layer pair contains at least one present order among $p\ell$ and $p^2\ell$.
Their respective degrees are $(p-1)\varphi(\ell)$ and $p(p-1)\varphi(\ell)$, so even when both occur the charge of $(p-1)\varphi(\ell)$ is available.
Different $p$-free indices give disjoint pairs.
Failure of (3) for $p\le N/(8r)$ gives $N/p<4r+2E_{p,1}(a)$ by integrality and $4r\le N/(2p)$.
Hence $D_p>(p-1)N/(4p)\ge N/8$, including $p=2$.
The local factors of $\varphi(m)^2/m$ are at least one except for the factor $1/2$ at $2\parallel m$.
Thus $m\le2d^2$ on the support, and each order contributes exactly $\varphi(m)\log\operatorname{rad}(m)$ to the weighted sum of the $D_p$.
The total is at most $d\log(2d^2)$.
The primes passing the test cost at most $\log r$ by (5), proving (2).

Every prime in $(a,2a]$ divides $\binom{2a}{a}$, so $\vartheta(2a)-\vartheta(a)\le\log\binom{2a}{a}\le2a\log 2$.
The logarithm of this coefficient is at least $2a\log 2-\log(2a+1)$, and each prime power contributes at most one copy of the prime logarithm by the factorial floors.
Higher powers together cost at most $\sqrt x\log x$ for $a=\lfloor x/2\rfloor$.
This proves the required linear lower bound for large $x$.
When $r\le d$ and $N\ge\delta d$, (2) forces $N/(8r)=O_\delta(\log(2d))$, including bounded arguments.
For $r>d$ the claimed lower bound follows directly.

### Rational application

Eventually $\deg A<n$ and $n-1\ge\delta d/2$.
The constant terms give $A(0)=P(0)D(0)\ne0$.
Since $PD/A\in1+z^n\mathbb Q[[z]]$, its negative logarithmic derivative with $z\,d/dz$ belongs to $z^n\mathbb Q[[z]]$.
Equating coefficients and using invariance of primitive classes under inversion gives $S_j=s_j(A)-s_j(D)-s_j(Q)$ for $1\le j\le n-1$.
Multiplicity changes only the constant weight at an inverse root, which explains the cost $s(Q)$.
The rank estimate and (8) eliminate $V$ eventually.
Coprimality excludes a positive contribution from $A$ at every inverse root of $D$, and subtracting the multiplicity in $Q$ leaves the coefficient strictly negative.
All roots of $D$ must therefore be torsion.

The content of $D$ divides all coefficients of $A$ because the prefix contains its entire degree range.
The joint gcd gives primitivity.
Cyclotomic irreducibility over the rationals gives whole primitive classes with constant multiplicities for each polynomial, including the signed weights used in (6).
The monic integral product for $D$ leaves an integral leading scalar of absolute value one, also for the empty product.
The total natural logarithmic measure is zero with the leading term included.

### Mixed differences and the conditional limit

In (13), $h_b\equiv1\bmod M$ and the equation $m/\gcd(m,h_b)=b$ is equivalent to $m=bq$ with $q\mid h_b$.
The preimages are simple, and $\gcd(m,M)=b$ separates the factors.
Summing $M\varphi(M)+\varphi(b)$ over $L\mid b\mid M$ gives $2^{s-t}M\varphi(M)+\varphi(L)M/L$.
Taking $L=1$ gives $d$, and $\varphi(L)/L\ge2^{-t}$ gives (14).
The bounds $M\le d\le2M^3$ give $\log d\asymp x$.
For $p\le x$ each relevant order has valuation one, so $2pE_{p,1}(a)=2pD_p/(p-1)>d$.
For $p>x$ the proposed rank threshold gives $4r\ge N/x>N/p$.
These inequalities prescribe no representation.

On indices coprime to $L$, missing primes kill the corresponding summand and every surviving prime contributes the difference $(p-1)-(-1)=p$.
There are exactly $D_L/\varphi(L)$ primitive bases in (15) since $m/L$ is prime to $L$.
The subset rotations have distinct orders, and equality of two rotated bases would give a quotient of order both dividing and coprime to $L$.
Thus the masked rank is exactly $2^tD_L/\varphi(L)\ge d/\varphi(L)>N/L$ for $L>1$ and $N\le d$.
The observed length is $\lfloor N/L\rfloor$ and the other masked rank is at most $4^t r$.
Cancellation across the two sides is possible, as $T=S$ shows.
Strict inequality of the two ranks excludes global masked equality, while a counterexample still requires actual prefix agreement.

For (17) the nontorsion part survives the product mask at the specified coprime index, giving the strict elementary bound with $2^t$.
For each fixed admissible $L>1$ in the conditional argument, eventually $L\mid M$ and $\lfloor N/p^2\rfloor\ge2r$ for each $p\mid L$.
The absence of higher valuations makes $S_{p^2j}=S_{pj}$, so uniqueness yields $V_{p^2j}=V_{pj}$ globally.
A nonzero $U_j=V_{pj}$ would have its finite base set contained in its own power image.
Cardinality forces a permutation, hence torsion of every base, a contradiction even with polynomial coefficients.
Thus $V$ vanishes on all these multiples and $\Delta_L V=(-1)^tV$ survives at a coprime index.
In (17) the unmasked right side of (15) has rank $D_L/\varphi(L)$ and $G=\Delta_L T$ has rank at most $2^t r$.
They agree on coprime indices through $K=\lfloor N/L\rfloor$ since every dilation uses a divisor of $L$.
After division by $d/L$, the observed length has lower limit at least $\delta$, the contribution from $2^t r$ tends to zero and $D_L/d\to2^{-t}$.
Only then may one vary $L$ and take arbitrarily large $t$ with $L/\varphi(L)\le10/9$.
This contradicts the resulting bound $\delta\le C(1-\eta/2)^tL/\varphi(L)$ if (17) holds.

### Source coverage and limits

The linked local units support the cited uses at their recorded depth.
The shift calculation in Lec53 U001 is algebraic over the complex numbers and requires no zero set theorem.
Bel17 U001 covers the primitive factorization and integrality on pages 3 and 6–7 and accepts irreducibility at statement level.
Den09 v1, Section 1, pages 1–2 supplies the root formula with multiplicities and permits unit circle zeros.
The separate normalized height discrepancy has no bearing on that formula.
Ked07, Spring 2007, Theorem 4 at modulus one with the Vau77 weight convention supplies the cited comparison after removing higher powers.
The binomial proof establishes the bounds independently.
I used the recorded source inspections and performed no new audit of the original proofs.
I found no outstanding source issue affecting these uses.

Estimate (17) remains open here.
Its conditional consequence concerns (13) alone.
A general exclusion at rank $o(d)$ and the existence of suitable approximations for shrinking strict records remain unresolved.
This review makes no Task determination.

### Clarification of the root formula

At `2026-12-31T04:01` UTC I rechecked the attribution in the [rational application of C1004 v32](../../claims/Yin_C_G1004_v32.md#rational).
I incorrectly attributed the displayed root sum above to Den09 v1, Section 1, pages 1–2.
Those pages give the [integral with Haar probability measure](../literature/Den09/Yin_U001.md#mahler-measure) and mention Jensen's formula.
The [Den09 audit derives the root sum locally](../literature/Den09/Yin_U001.md#root-formula-scope) using [Hay59, Part I, Section 1.2, pages 3–4, formula (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001).

I checked the centered formula and boundary argument as recorded in the two source units.
At radius one, $D$ is analytic on a neighborhood of the closed disk and $D(0)\ne0$.
The boundary mean equals $\log|D(0)|$ plus $\log(1/|u_i|)$ for each interior zero counted with multiplicity.
Boundary zeros have integrable logarithmic singularities and contribute zero to the correction.
Substituting $\log|D(0)|=\log|c|+\sum_i\log|u_i|$ gives the displayed sum, including the leading coefficient and the empty product.
This confirms $m(D)=0$ for the primitive cyclotomic denominator.

I verified that the body ending immediately before `\n## Assessment history` has SHA-256 `1AEE5334E59186B3CDF5D2D8A6AD1F7F63733210ED3C43FA9F7439175F435A0D`.
Restoring only the earlier attribution in memory at its unique occurrence reproduced the original SHA-256 `3A89863CE48EF552F03555AA3A6D22E9008B7D0AD58ACB9A97297FC7DC263044`.
The review covers the revised wording and preserves all earlier mathematical conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v32 statement](../../claims/Yin_C_G1004_v32.md#statement) | I checked the quantifiers, length thresholds, rank definition, rational conclusion and stated limitation. |
| [Finding](#finding) | [Complex polynomial coefficients](../../claims/Yin_C_G1004_v32.md#rank) | I checked the shift argument, consecutive zeros, dilations, mergers and rotations. |
| [Finding](#finding) | [Adjacent valuations](../../claims/Yin_C_G1004_v32.md#layers) | I checked both indicator changes, the first layer formula and extension under (3). |
| [Finding](#finding) | [Common source](../../claims/Yin_C_G1004_v32.md#orbits) | I checked simultaneous projection, possible cancellations, the orbit count and the two-layer example. |
| [Finding](#finding) | [Exceptional primes](../../claims/Yin_C_G1004_v32.md#count) | I checked the disjoint degree charges, strict floor bound and weighted sum in (2). |
| [Finding](#finding) | [Proportional intervals](../../claims/Yin_C_G1004_v32.md#growth) | I checked both binomial estimates and the uniform dependence on the interval proportion. |
| [Finding](#finding) | [Residual weights](../../claims/Yin_C_G1004_v32.md#residual) | I checked removal of powers of the prime, both tests and their allowed combination. |
| [Finding](#finding) | [Reduced denominator](../../claims/Yin_C_G1004_v32.md#rational) | I checked signed inverse roots, the distinct root cost, coprimality, content and measure. |
| [Finding](#finding) | [Cyclotomic family](../../claims/Yin_C_G1004_v32.md#family) | I checked the order classification, simplicity, degree sums and failure of the first layer test. |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_G1004_v32.md#mixed) | I checked the exact rank after rotation and the distinction between rank addition and actual extension. |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G1004_v32.md#limits) | I checked survival at a coprime index and the order of limits assuming (17). |
| [Finding](#finding) | [Context of v32](../../claims/Yin_C_G1004_v32.md#origin) | I checked the comparison with the earlier bounded order and squarefree period statements. |
| [Finding](#finding) | [C345 v140 divisor formula](../../claims/Yin_C_G0345_v140.md#divisors) | I checked the primitive root inclusion and exclusion identity alone. |
| [Finding](#finding) | [C1004 v22 sums](../../claims/Yin_C_G1004_v22.md#sums) | I checked multiplicativity, the prime power formula and invariance under coprime powering. |
| [Finding](#finding) | [C1004 v22 prefix](../../claims/Yin_C_G1004_v22.md#prefix) | I checked the logarithmic derivative, truncation, multiplicities and primitivity used in (8). |
| [Finding](#finding) | [Lec53 U001](../literature/Lec53/Yin_U001.md#torsion-classes) | I checked isolation of a base by shifts for polynomial coefficients. |
| [Finding](#finding) | [Lec53 U001 recurrence](../literature/Lec53/Yin_U001.md#zero-set) | I checked the repeated root annihilator and the scope of the source theorem. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive factorization and rational irreducibility used for complete classes. |
| [Finding](#finding) | [Bel17 passages](../literature/Bel17/Yin_U001.md#source-and-inspection) | I checked the integrality argument recorded for Theorem 7 and the stated inspection limits. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic root formula and its application to constant and nonconstant denominators. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the separate height issue does not affect the formula used here. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the comparison at modulus one at statement scope. |
| [Finding](#finding) | [Vau77 U001](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | I checked the von Mangoldt weight convention alone. |
| [Finding](#finding) | [C1004 v22 context](../../claims/Yin_C_G1004_v22.md#statement) | I compared the bounded number of orders and unrestricted multiplicities. |
| [Finding](#finding) | [C1004 v28 context](../../claims/Yin_C_G1004_v28.md#statement) | I compared the bounded weights, squarefree period and relative observation length. |
| [Finding](#finding) | [C345 v140 selection](../../claims/Yin_C_G0345_v140.md#decision-sharp-cyclotomic-prefix-cost-reviewed) | I verified selection of the divisor argument containing the identity. |
| [Finding](#finding) | [C1004 v22 selection](../../claims/Yin_C_G1004_v22.md#decision-cyclotomic-inputs-and-periods) | I verified the selected sums and prefix passages. |
| [Finding](#finding) | [C1004 v28 selection](../../claims/Yin_C_G1004_v28.md#decision-squarefree-period) | I verified the selected statement used for comparison. |
| [Finding](#finding) | [R562 v140](Yin_R_G0562_v140.md#review-bindings) | I checked the declared coverage of the divisor identity. |
| [Finding](#finding) | [R3009 v1](Yin_R_G3009_v1.md#review-bindings) | I checked the declared coverage of the sums and signed multiplicities. |
| [Finding](#finding) | [R3016 v1](Yin_R_G3016_v1.md#review-bindings) | I checked the declared scope of the squarefree period comparison. |
| [Finding](#finding) | [S71 denominator question](../../strategies/Yin_S_G0071.md#selected) | I checked the context for control of the actual denominator. |
| [Finding](#finding) | [S71 remaining hypothesis](../../strategies/Yin_S_G0071.md#one-end) | I checked why the approximation itself remains required. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the cited continuation. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure normalization and the unrestricted objective with the intermediate conclusion. |
