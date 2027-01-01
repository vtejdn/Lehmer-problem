---
author: Yin
---

# Independent review of integer weights at simple poles

## Finding

I find the complete argument of C1028 v14 valid under its stated hypotheses, including the divergence to positive infinity in (4).
At 2027-01-01T13:42 UTC I reviewed the working file `mathematics/claims/Yin_C_G1028_v14.md` with SHA-256 `2FB871B06C73419B38474418B1B202D06E2FEBB2059F00738EDF1A4FF16CFE06`.
Sheng Yin is the record author.
I worked as a separate AI reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment history withheld, isolating the norm proof in C231 beyond its decision block.
I then checked the applicable input decisions, cited source records and relevant parts of the earlier findings.
I used no proposer dialogue or defense.
This finding covers the intermediate claim at the identified bytes and makes no Task decision.

### Normalizations and scope

In the coordinate of C1028 v8 the substitution $X=x(1+t)$ gives $(1+t)/t$ at the selected pole.
Every other summand and the permitted $J$ are regular there since the poles are distinct and nonzero.
Thus the coefficient is $a_x/M$ and the function is nonzero.
The argument uses no bound from v8.

Removing a monomial at zero leaves the circle integral unchanged.
The centered Jensen formula in Hay59 adds $\log(1/|z|)$ for each interior root to the log modulus at zero, with boundary zeros integrable and contributing zero.
This gives the root sum with the full $\log|c|$ in the Den09 probability normalization.
For a primitive minimal polynomial of degree $d$ and positive leading coefficient $c$, the finite contribution to the absolute height is $(\log c)/d$.
Indeed its finite coefficient norm is one at each prime, so factoring it over a splitting field gives the sum of the finite root contributions by multiplicativity and the scalar product formula.
Averaging over the conjugates gives the stated division by $d$.
This agrees with BGH21 and Smy08 and avoids the height discrepancy recorded in the Den09 audit.

At a prime above $p$ with ramification index $e$ and residue degree $f_v$, the normalized log modulus multiplied by $ef_v$ is $-\operatorname{ord}_v(z) f_v\log p$.
The ideal norm identity extends by quotients to fractional elements and pairs with the product over all complex embeddings, counting both conjugates.
The relative local degrees sum to the extension degree above each prime, and the same count holds for extensions of each embedding.
These counts preserve the means, and the product formula gives $h(1/x)=h(x)$.
Scaling a Laurent polynomial by the inverse of a largest coefficient gives nonzero reduction in a domain, proving multiplicativity of the finite norm.
Factoring $G$ out of each maximum in $T(F,G)$ leaves $\Lambda(f)$, the nonnegative mean integral of $\log^+|f|$ and the global logarithmic measure of $G$.
The last term is nonnegative by bounding each local contribution below using the same leading coefficient after a monomial shift.
The integral identity holds almost everywhere and the logarithms are integrable even with common zeros.
This checks C904 v313 (7) for arbitrary presentations.

### Choice of rotations and the index

Inversion permutes the Laurent coefficients, inverts the poles, changes the sign of the weights and adds $\sum_x a_x/M$ to the inverted regular part.
It preserves each alternative, the translate sizes, $S,W,\Lambda(f)$ and the minimum defining $U$.
We may therefore charge the finite heights of the inverse poles throughout.

Fourier inversion at a maximum of $|b|$ gives $M\le |\operatorname{supp} b|\,|\operatorname{supp}\widehat b|$ because $b(1)\ne0$.
This proves the support product bound locally for composite as well as prime $M$.
Every omitted prime power in the character order divides $D_M$.
For $T=L^B>1$ the number of characters with $t_j<T$ is at most $D_M\sum_{1\le t<T}t\le D_MT^2$.
The strict inequality in (2) therefore supplies a supported character with $t_j\ge T$.
There are at most $\sqrt L$ contributing primes in $D_M$, each contributing at most $\sqrt L$, so $\log D_M=o(L)$ and the stated fixed power saving suffices.

Each chosen factor is at least $\sqrt L>1$, so the first crossing takes between one and $\lceil2B\rceil$ factors.
The chosen $j$ has $p_i$-adic order $e_i-\ell_i$, exactly one below the exponent in $q_i$.
Moving $x$ to $x/\zeta_i$ acts within its translate and multiplies the weight transform by $\zeta_i^j$.
The product of differences preserves a nonzero coefficient on the selected translate even after collisions.
The $2^r$ translated vectors each have norm $\sqrt S$, giving $S'\le4^r S$.
Counting occurrences bounds $W'$ and the cardinality, and the triangle inequality for collected weights gives $U'\le2^rU$ since roots of unity have unit modulus everywhere.

Expansion at zero gives the minus sign in $g$ and the factor $\prod_i(1-\zeta_i^n)$ in $s_n$.
The first $|E'|$ positive powers form a Vandermonde matrix multiplied by an invertible diagonal since the bases are distinct and nonzero.
Thus $1\le k\le |E'|\le S'$.
No $q_i$ divides $k$, so $M/\gcd(k,M)$ contains every selected $p_i^{\ell_i}$ and is at least $L^B$.

### Finite bounds

Each rotated difference contracts the finite norm and the first kills a constant.
For unit poles, $D$ is monic of norm one with unit constant term.
The representative $-(D-D(0))/(XD(0))$ for $X^{-1}$ is integral, so substitution followed by monic reduction is contractive for every Laurent input.
The term $X^{-1}DJ$ reduces to zero and $X^{-1}Df_0$ already has degree below $|E|$.
This proves $\|g\|_v\le\|f\|_v$ in both cases without imposing a size condition on $J$.

The constant term of $D_0$ is one, so its product with $g$ has coefficient $-s_k/M$ at degree $k$.
Each inverse pole contributes at most its charge in $U_v$ since $|b_y|\ge1$.
Independently, formal logarithms in characteristic zero give $-s_k/k$ as the first nonzero coefficient of $C_+/C_--1$ and hence of $C_+-C_-$.
Both products have norm at most $\exp U_v$ by the integer multiplicities.
This proves (8) and (9) including denominators.
For $a\ge0$ one has $\min(a,b)\le a+\min(0,b)$.
With $u=\gcd(k,M)$ the negative terms in the sum of $\log|k/M|_v$ come exactly from the numerator $k/u$ of the reduced fraction.
They sum to $-n_K\log(k/u)$, so the product formula gives (10) with the positive $\log(k/u)$ and the costs $\Lambda(f)+U'$.

### Signed energy and recovery of the ordinary moment

For each sign and dyadic size group the common sign drops out of the square.
The remaining pair weights are positive, so an upper bound on the mean of a kernel term can be multiplied by each weight.
Absolute convergence follows from $\rho<1$ and $|v_y|\le1$.
For $a=v_y\overline{v_w}$ the squared slack in the first kernel comparison is $(1-\rho^2)(1-\rho^2|a|^2)$.
The disk distance inequality applies directly inside, and outside reflection divides the distance by $|z_y z_w|$.
For opposite sides substitution gives equality in the normalized distance comparison, including the boundary.
Distinct original bases make the product formula for their difference applicable even when their reflections coincide.
The ultrametric inequality bounds the mean of the negative logarithm of the distance by the two finite heights.
Adding the two archimedean normalization terms and $-\log\rho$ gives $h(y)+h(w)+1/S'$.

For a group of size $n$ and lower weight $H$, this yields an off-diagonal upper bound $4H^2(2nW'+n^2/S')$ after averaging.
The diagonal is $O(H^2nQ)$ since $1-e^{-2/S'}$ is bounded below by an absolute multiple of $1/S'$ for $S'\ge1$.
For $j\le k\le S'$ the damping costs at most $e^2$.
There are $O(Q)$ groups and $\sum H^2n\le S'$.
Cauchy–Schwarz across groups therefore gives (11) with exactly one group-count factor and unweighted $W'$.
This argument needs no sign control between different groups.

At each embedding the Blaschke factors have zeros $1/z_y$ for the exterior points and poles outside the closed disk.
Their product has absolutely convergent boundary series, squared coefficient norm one by orthogonality and constant coefficient of modulus $|u_0|=e^{-T_\sigma}$, also for the empty product.
In (12) the terms $1\le j<k$ vanish because the ordinary moments at $k-j$ vanish.
The upper cutoff excludes the zeroth moment, and $k=1$ leaves only the required term.
For the reflected convolution, Cauchy–Schwarz gives the bound following (12) since $\sum_{l=1}^k|V_l|^2\le k\sum_{l=1}^k|V_l|^2/l$.

For $z_y=e^t\omega$ outside, division by $\omega^k$ leaves the phase $\xi^j$ with $\xi=\bar\omega$ on both radial terms.
In the extension of the first series the coefficient multiplier is $e^{(k-j)t}$.
It equals $e^{-|k-j|t}$ for every $j\ge k$, with both multipliers equal to one at $j=k$.
This verifies the full cancellation in (13) with stride one.
The first full term vanishes because $e^{-t}\xi=1/z_y$.
With $a=e^{-t}$ the Poisson coefficients are $a^{|n|}$ by the two geometric series.
The factor $e^{ik\theta}$ paired with $\mathcal B(\xi e^{-i\theta})$ therefore gives precisely the shift $k-j$.
The unshifted mean is $\mathcal B(a\xi)=0$, so subtraction and the unit boundary modulus bound the error by $\sqrt{2(1-a^k)}\le\sqrt{2kt}$.
Interior and boundary points contribute zero error.
Summing with absolute weights costs at most $\sqrt{2kS'T_\sigma}$ by Cauchy–Schwarz.

Squaring before averaging uses only $\mathbb E_\sigma T_\sigma\le W'$ and (11), since $Q\ge\log 2$ absorbs the extra $W'$ term up to an absolute factor.
All images of $s_k$ are nonzero.
Taking the mean logarithm of $e^{-2T_\sigma}|\sigma(s_k/M)|^2$ and using concavity thus restores exactly the additive mean of $T_\sigma$ in (14) after division by two.

### Comparison, limits and examples

The bounds $S'\le4^R ML^A$, $A<B-2$ and $L>1$ give $Q\ll_B L$.
Also $\tfrac12\log(1+W'/Q)\le W'$ since $2Q\ge1$.
Comparison with (10) leaves
$$
\log(k/u)-\tfrac12\log(kS/M^2)
=\tfrac12\log\big((k/u)(M/u)(M/S)\big)
\ge \tfrac12(B-A)\log L.
$$
The loss of $\log L$ and the estimates on $U',W'$ give (3) with a constant depending only on $B$.

For the orbit, $d\le S\le ML^A$ forces $M\to\infty$ and $\log(3d)=O_A(L)$.
The $d$ translates are disjoint by distinctness of the powers, and every counted point costs $\mu/d$ in $W$.
Thus the smallest intersection has size at most $W/\mu$.
Voutier’s Corollary 2 applies to each nonzero nontorsion root of degree $d\ge2$ including the nonintegral case, giving $\mu=d h(\gamma)>2/(\log(3d))^3$.
The minimum is eventually $O_A(L^3\log L)$, below $M/(D_M L^{2B})=\exp(L-o(L))$ for each fixed $B>A+2$.
For that fixed $B$, both $C_B/\log L$ and $2^R(2W+U)/\log L$ tend to zero.
Hence the lower limit of $\Lambda(f)/\log L$ exceeds every prescribed finite level by first choosing $B$ large enough.
This proves divergence along the full sequence with no uniform threshold in $B$ required.
A bounded subsequence of $S/(ML^a)$ would permit $A=a+1$ on that subsequence, proving the further assertion when $W+U+\Lambda(f)=o(\log L)$.

The coefficient bound $2\binom ji$ at measure at most $\log 2$ gives finiteness at each bounded degree.
A shrinking strict record eventually has nonzero constant term of modulus one by removal of zero roots and the root product bound.
A proper factorization would give a positive lower-degree competitor by additivity and nonnegativity.
The roots are therefore nontorsion units.
For a root $\alpha$, set $K_0=\mathbb Q(\alpha)$, $F_0=\mathbb Q(\alpha^n)$ and $\gamma=\mathrm N_{K_0/F_0}\alpha$.
All extensions above any embedding of $F_0$ give $\alpha$ the same modulus since their $n$-th powers agree.
For each embedding of $F_0$ the sum of $\log^+$ of these moduli equals $\log^+$ of the modulus of the norm image.
Counting embeddings gives $m(P)=[F_0:\mathbb Q(\gamma)]m(P_\gamma)$, so any degree drop produces a lower-degree unit with positive measure at most $m(P)$, contradicting strictness even at equality.
This proves distinctness for every positive power without a reciprocity assumption.

The orbit contributes $\mu$ to $W$ and zero to $U$.
The auxiliary unweighted sum suffices for units, and the weighted sum controls both costs in the constant case by $h_{\rm fin}(1/x)\le h(x)$ and $|a_x|\ge1$.
Since $\log L\ge\delta\log\log d$ in the stated range, (4) and $T(F,G)\ge\Lambda(f)$ give the claimed exclusion for every presentation.
In the logarithmic derivative example squarefreeness and disjointness give weights $1,-1$ with $S=d+\deg Q_0$ even when $Q_0$ is constant.
The root-height assumption suffices as $M\to\infty$, and $M\ge d$ absorbs the degree bound after increasing the fixed exponent.

For the complete grid, logarithmic differentiation gives $X^M/(X^M-\lambda)$ with finite norm one at every prime.
The power law gives $W=h(\lambda)$ and the circle triangle inequality gives the displayed pair height bound $\log 2+h(\lambda)$.
Every occupied translate is full, so (2) fails there.
For the cubic phases the first two sums are $0,3$ and $3/2$ fails integrality at $2$.
This tests the second local estimate alone.
The proof leaves general algebraic weights, larger square sums, higher order poles and unrestricted Laurent corrections at nonunit poles unresolved and gives no construction on shrinking records.

### Source evidence

The cited local records supply the needed normalization, attribution and theorem statements at their specified editions.
Tao05 (1) identifies the general support inequality proved here by Fourier inversion.
I accepted Voutier’s Corollary 2 at the recorded statement scope and did not re-audit the determinant proof or numerical verification.
I checked the project deductions directly, including the norm argument covered by the self-review in R515.
The earlier findings cited below serve only to check the scope of the inputs.
This review makes no independent inspection claim for the original publications or for other results in those materials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v14 statement](../../claims/Yin_C_G1028_v14.md#statement) | I checked both pole hypotheses, (2)–(4), the dependence of constants and the height exclusion. |
| [Finding](#finding) | [Choice of rotations](../../claims/Yin_C_G1028_v14.md#rotations) | I verified the support count, survival after collisions, (6) and the prime powers in (7). |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G1028_v14.md#finite) | I verified Laurent contraction, the two first coefficients and the negative local terms in (10). |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G1028_v14.md#energy) | I checked (11) for both signs with the finite height charges and the dyadic loss. |
| [Finding](#finding) | [Ordinary moments](../../claims/Yin_C_G1028_v14.md#poisson) | I checked the analytic zeros, both convolution endpoints, the shifted integral and (14). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1028_v14.md#comparison) | I checked the logarithmic losses, the gcd identity and the uniformity of (3). |
| [Finding](#finding) | [Complete orbit](../../claims/Yin_C_G1028_v14.md#orbit) | I checked the translate count, the order of the limits, strict records, the subsequence argument and the derivative example. |
| [Finding](#finding) | [Limits of the argument](../../claims/Yin_C_G1028_v14.md#limits) | I checked the grid and the failure of integrality for phase weights at their stated scopes. |
| [Finding](#finding) | [Question motivating v14](../../claims/Yin_C_G1028_v14.md#origin) | I checked the meaning of the correction in the local coordinate and the scope of the proposed test. |
| [Finding](#finding) | [C1028 v8](../../claims/Yin_C_G1028_v8.md#statement) | I checked the coordinate in (1) at order minus one as context. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and the convention for logarithmic singularities in Section 1 of v1. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary-zero qualification in the TIFR edition. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer valuation and ideal norm weights in Section 2 of v5. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and degree normalization in v2. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked extension invariance, the product formula, the finite quotient norm and (7). |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and the ideal norm in (16) used by v313. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I compared the product formula convention in (1) with v313. |
| [Finding](#finding) | [Tao05 edition note](../literature/Tao05/readme.md#edition) | I checked attribution to the support product inequality (1) on pages 1–2 of v6. |
| [Finding](#finding) | [C904 v239](../../claims/Yin_C_G0904_v239.md#frobenius) | I checked the rotation multiplier and its application here to additive differences at prime power orders. |
| [Finding](#finding) | [C904 v328](../../claims/Yin_C_G0904_v328.md#remainder) | I checked the integral inverse of the variable and contractive Laurent reduction. |
| [Finding](#finding) | [C904 v329](../../claims/Yin_C_G0904_v329.md#reflection) | I checked the kernel comparison in (6) and the new treatment of signed weights and denominators. |
| [Finding](#finding) | [C904 v234](../../claims/Yin_C_G0904_v234.md#poisson) | I checked identity (3) at stride one with the full tail and its use for exterior points. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the recorded degree, exclusions, constant and total measure in Corollary 2 of the author manuscript. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness in (9), irreducibility, unit roots and all positive powers. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) through embedding multiplicities and the contradiction at a strict record. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I verified the self-review disclosure and its scope for the norm identity. |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#finding) | I compared the scope of the local norm and extension checks for v313. |
| [Finding](#finding) | [R2902 v1](Yin_R_G2902_v1.md#finding) | I compared the scope of the reduction check for v328. |
| [Finding](#finding) | [R2899 v1](Yin_R_G2899_v1.md#finding) | I compared the disk and discriminant estimates checked for v329. |
| [Finding](#finding) | [R562 v1952](Yin_R_G0562_v1952.md#finding) | I checked the scope of the earlier shifted kernel calculation for v234. |
| [Finding](#finding) | [R562 v1960](Yin_R_G0562_v1960.md#finding) | I checked the scope of the earlier rotation calculation for v239. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the coverage of strictness and norm descent in C933 v35. |
