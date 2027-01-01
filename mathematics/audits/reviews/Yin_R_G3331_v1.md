---
author: Yin
---

# Independent review of integer weights at simple poles in C1028 v14

## Finding

I found no mathematical gap in (3), the complete orbit conclusion (4), the consequences for strict records or the two boundary examples.
The estimate holds under either hypothesis following (1), with the stated dependence on $B$ and with $M$ varying through arbitrary integers at least three.
This finding covers the entire working copy of [C1028 v14](../../claims/Yin_C_G1028_v14.md#statement) with SHA-256 `2FB871B06C73419B38474418B1B202D06E2FEBB2059F00738EDF1A4FF16CFE06`.
Its scope is the intermediate obstruction for the specified rational functions.

I performed this review at `2027-01-01T13:43` UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I read the fixed candidate and the relevant mathematical bodies first, excluding assessment histories and separating the older norm argument from its decision block.
I formed my initial findings before consulting the relevant decisions, source inspections and prior findings.
I used no development dialogue or author defense.
I checked the deductions directly, including the norm descent covered by the self-review in R515.
The findings in R2875 and R1890 supply context for the earlier inputs.
This review makes no adoption or Task decision.

### Heights and poles

After removing powers of $X$, the centered Jensen formula adds $\log(1/|z|)$ for each interior zero to the logarithm of the constant coefficient in absolute value.
This leaves the log modulus of the leading coefficient and the exterior root contributions, with integrable boundary zeros contributing zero.
The primitive minimal polynomial thus gives total measure $d h(\gamma)$ even for a nonintegral root.
At a prime above $p$ with ramification index $e$ and residue degree $f_v$, the log absolute value in the candidate is $e f_v$ times the logarithm for $|p|=p^{-1}$.
The relative local degrees sum to the extension degree and the embeddings repeat by that degree, so adjoining poles or roots of unity changes none of the normalized sums.
The ideal norm and the product over embeddings give the scalar product formula with both members of every complex pair counted.

Dividing by maximal coefficients and reducing gives nonzero Laurent polynomials over the residue field whose product stays nonzero.
Thus the coefficient norm is multiplicative and the quotient norm is well defined.
Factoring $G$ out of each local maximum gives (7) of C904 v313, including the nonnegative integral of $\log^+|F/G|$ averaged over embeddings.
The remaining height of $G$ is nonnegative since it dominates the product formula sum for its leading coefficient.
This proves $T(F,G)\ge\Lambda(f)$ even for a common factor or circle zeros.
At $X=x(1+t)$ only the term indexed by $x$ has a pole and its coefficient of $t^{-1}$ is $a_x/M$.

### Fourier selection and surviving poles

Inversion exchanges the two global choices in $U$, negates the weights and adds the constant $\sum_x a_x/M$ to the inverted correction.
It preserves each allowed class, the finite norm of the rational function, $S,W,U$ and the sizes of the corresponding intersections.
This justifies one orientation at all primes simultaneously.

Write $N$ for the occupied size of the chosen translate.
Each Fourier coefficient has modulus at most $N\max|b|/M$.
Fourier inversion at a maximum of $|b|$ gives $1\le N|\operatorname{supp}\widehat b|/M$ since $b(1)\ne0$.
Every discarded prime power of $m_j$ divides $D_M$, and these powers are pairwise coprime.
For $t_j=t$ the character lies in the kernel of multiplication by $tD_M$ on the cyclic dual, of size $\gcd(M,tD_M)$.
Summing $tD_M$ for $1\le t<L^B$ gives at most $D_M L^{2B}$, strictly below the support size.
Also $D_M$ has at most $\sqrt L$ contributing primes, each contributing at most $\sqrt L$, so $\log(D_M L^{2B})=o(L)$ for fixed $B$.
This proves the stated sufficient condition with any fixed $\eta>0$.

The surviving choice has $j\ne0$ and reaches $L^B$ in at most $\lceil 2B\rceil$ factors since each is at least $\sqrt L>1$.
For each chosen prime, $\operatorname{ord}_{p_i}j=e_i-\ell_i$, so $q_i$ divides $M$ and $\zeta_i^j\ne1$.
Rotation sends $x$ to $x/\zeta_i$ within its own translate and multiplies the selected Fourier coefficient by $\zeta_i^j$.
The product of the difference multipliers is nonzero.
Thus collection and removal of zero weights cannot empty that translate, and distinct remaining poles have nonzero residues.

The triangle inequality on the union of the $2^r$ translated lists bounds $\sqrt{S'}$ by $2^r\sqrt S$.
Counting occurrences bounds $W'$ by $2^rW$, and taking absolute values before collection bounds $U'$ by $2^rU$.
The positive-power matrix is a Vandermonde matrix times an invertible diagonal matrix, giving $1\le k\le |E'|\le S'$ by integrality.
The power series multiplier vanishes at every multiple of any $q_i$.
Consequently $p_i^{\ell_i}$ divides $M/\gcd(k,M)$ for every selected prime, without needing $k=j$.

### The two finite estimates

For constant $J$ at least one difference kills $J$ and each rotation is an isometry at every finite prime.
For unit poles, the integral representative of $X^{-1}$ modulo $D$ and monic division give a contractive reduction on Laurent polynomials.
The remainder of $X^{-1}Df$ is $X^{-1}Df_0$ of degree below $|E|$, and $\|D\|_v=1$.
Both arguments therefore give $\|g\|_v\le\|f\|_v$.
In (8) the coefficient $-s_k/M$ survives multiplication by $D_0$ unchanged since $D_0(0)=1$ and all earlier coefficients vanish.
The bound $\log\|D_0\|_v\le U_v$ uses $|b_y|\ge1$.

The signed integer weights give two genuine polynomials $C_\pm$ with constant coefficient one.
In characteristic zero the first term of $\log(C_+/C_-)$ is $-s_k X^k/k$, so exponentiating and multiplying by $C_-$ leaves that coefficient unchanged in $C_+-C_-$.
Both polynomial norms are at most $\exp(U_v)$ by multiplicativity, including at primes where an inverse pole has modulus greater than one.
This proves (9) with the full multiplicities and gives integrality of $s_k/k$ in the unit case.

Put $u=\gcd(k,M)$ and $A_v=\log^+\|f\|_v$.
The two bounds give $U_v+\min(A_v,\log|k/M|_v)\le U_v+A_v+\min(0,\log|k/M|_v)$.
For every $p\mid k/u$ the last minimum sums over $v\mid p$ to $-n_K\operatorname{ord}_p(k/u)\log p$.
It vanishes at every other prime since $k/u$ and $M/u$ are coprime.
This accounts also for ramification, primes outside $M$ and excess powers at common primes.
Applying the product formula to the nonzero scalar $s_k/M$ gives exactly (10), with the cost $U'$ counted once.

### Reflection and recovery of the coefficient

For a single sign and dyadic size group the coefficients in the double sum are positive, so each upper bound for the mean negative logarithm can be multiplied by its weight.
The absolutely convergent series at $\rho<1$ pairs conjugate terms to give the real logarithm.
The first distance inequality follows from the nonnegative difference $(1-\rho^2)(1-\rho^2|v_y\overline{v_w}|^2)$ of the squares.
Inside the closed disk the squared kernel minus the squared distance equals $(1-|v_y|^2)(1-|v_w|^2)\ge0$.
Reflection of two exterior points divides their distance by $|z_y z_w|$, and for opposite sides the kernel gives exactly the normalized distance.
Distinct $\beta_y,\beta_w$ make the product formula applicable to their difference even if their reflections agree.
The finite ultrametric bound adds at most $h_{\rm fin}(\beta_y)+h_{\rm fin}(\beta_w)$, yielding $1/S'+h(y)+h(w)$ after the archimedean terms.

For group size $n$ and lower weight $H$, the diagonal costs $O(H^2nQ)$ and the other terms cost at most $4H^2(n^2/S'+2nW')$ in the mean.
Here $n\le S'$ and $\rho^{2j}\ge e^{-2}$ through $k$.
Cauchy–Schwarz introduces a factor at most the number of groups, which is $O(Q)$ since $|b_y|\le\sqrt{S'}$.
The sum of $H^2n$ over the groups is at most $S'$.
This proves (11) for signed weights without a power separation hypothesis.

The finite Blaschke product has $|u_0|=e^{-T_\sigma}$ and its unit boundary modulus gives $\sum_{j\ge0}|u_j|^2=1$ by integration, also for the empty product.
All earlier sums vanish at every embedding since the weights are rational integers.
In (12) the reflected part is bounded by $(k\sum_{j=1}^k|V_j|^2/j)^{1/2}$ by Cauchy–Schwarz.
With stride one in (3) of C904 v234, the terms at and beyond $j=k$ cancel exactly and $e^{-t}\bar\omega=1/z_y$ is a zero of the product.
The Poisson coefficients $a^{|j|}$ give the shifted integral in (13) with $a=e^{-t}$.
Subtracting the unshifted integral of value zero bounds the error by $\sqrt{2(1-a^k)}\le\sqrt{2kt}$ by unit boundary modulus.
The series converge absolutely here because the product is analytic beyond the closed disk.
Summing the errors costs at most $\sqrt{2kS'T_\sigma}$.
Squaring before averaging, using $\mathbb E T_\sigma\le W'$ and (11), and applying concavity of the logarithm to $e^{-2T_\sigma}|\sigma(s_k/M)|^2>0$ recovers (14) with the added $W'$ and the divisor $M^2$.

### Growth and complete orbits

Since $A<B-2$, $L>1$ and $r\le R$, the estimate $Q\le\log 2+R\log4+L+A\log L$ is $O_B(L)$ uniformly.
Also $Q\ge\log2$ gives $\tfrac12\log(1+W'/Q)\le W'$.
Comparing (10) and (14) for the same coefficient leaves the term
$$
\log(k/u)-\tfrac12\log(kS/M^2)
=\tfrac12\log\big((k/u)(M/u)(M/S)\big)
\ge\tfrac12(B-A)\log L.
$$
The loss of $\log L$ and the bounds on $U',W'$ give exactly (3), including $2^R(2W+U)$.
No implicit constant depends on the field, on the Laurent exponents or on the prime factorization.

The inequality $d\le S\le ML^A$ forces $M\to\infty$ and $\log d\le L+A\log L$.
The $d$ translates are disjoint by distinctness of the $M$-th powers, and every occupied point on them costs $\mu/d$ in $W$.
Thus their minimum occupancy is at most $W/\mu$.
Voutier applies to each nonzero nontorsion root of degree $d\ge2$ and gives $\mu=d h(\gamma)>2/(\log(3d))^3$.
The minimum is therefore $O_A(L^3\log L)$ eventually, below $M/(D_M L^{2B})$ for each fixed $B$.
Taking the lower limit in (3) divided by $\log L$ first makes the height loss vanish for that $B$.
The lower bound $(B-A-2)/2$ is arbitrarily large, proving (4).
A bounded subsequence of $S/(ML^a)$ would permit $A=a+1$ on its tail and contradict (4) under the additional smallness of $\Lambda(f)$.

The coefficient bound $2\binom ji$ at measure at most $\log 2$ gives finiteness in bounded degree, so the degrees of shrinking records tend to infinity.
Strict decrease excludes zero roots and reducibility by additivity and nonnegativity on integer factors.
Eventually the nonzero constant coefficient has modulus one since it is bounded by $\exp m(P)<2$.
The roots are nontorsion units by irreducibility and positive measure.
If $L_0=\mathbb Q(\alpha^n)$ were proper in $\mathbb Q(\alpha)$, the extensions of each embedding of $L_0$ would have equal modulus on $\alpha$.
Their product gives the norm $\gamma$ at that embedding, and counting each embedding of $\mathbb Q(\gamma)$ exactly $[L_0:\mathbb Q(\gamma)]$ times gives $m(\gamma)=\mu/[L_0:\mathbb Q(\gamma)]>0$.
Its lower degree and measure at most $\mu$ contradict strict decrease even at equality.
This proves the required separation for every positive exponent, including composite $M$.

The original orbit contributes $\mu$ to $W$ and zero to $U$.
The two auxiliary bounds suffice by the unit condition or by $|a_x|\ge1$ and $h_{\rm fin}(1/x)\le h(x)$.
When $L\ge(\log d)^\delta$, (4) and $T(F,G)\ge\Lambda(f)$ even give $T(F,G)/\log\log d\to\infty$.
For the squarefree example, disjoint nonzero roots give weights $1,-1$ and $S=d+\deg Q_0$ by logarithmic differentiation, including constant $Q_0$ with no extra poles.
The root height assumption suffices in the constant case with $J=0$.
The full size bound implies $L\ge\tfrac12\log d$ eventually and hence the growth condition for any fixed $0<\delta<1$.
For $M\ge d$ the degree bound gives the full size bound after increasing $A$.

### Boundary checks and source scope

For the grid over $\lambda$, applying $(X/M)d/dX$ to $\log(X^M-\lambda)$ gives $X^M/(X^M-\lambda)$.
Each root has height $h(\lambda)/M$ by the local power identity.
All finite norms of the two entries are one, and their archimedean maximum is at most $2\max(1,|\sigma\lambda|)$ on the circle.
The joint height is at most $\log2+h(\lambda)$, with $S=M$, $W=h(\lambda)$, $U=0$ and all $M$ positions occupied in the relevant translate.
For the cube roots the weighted summands at indices one and two are respectively $\xi$ and $1$, so $s_1=0$ and $s_2/2=3/2$ fails integrality at every prime above two.
This checks the limitation of the integer exponent argument alone.

I found the cited source evidence sufficient at the indicated editions and passages.
I used the local inspections for the normalization and centered Jensen formula and accepted Voutier's Corollary 2 at statement scope.
The candidate proves the support product inequality cited from Tao directly for cyclic groups of arbitrary order.
I did not inspect private originals or independently audit the external proofs or Voutier's numerical checks.
The argument gives no conclusion for general algebraic weights, higher order auxiliary poles away from zero or an arbitrary Laurent correction combined with nonunit poles.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v14, context](../../claims/Yin_C_G1028_v14.md#origin) | I checked the proposed principal part and the role of the second logarithmic derivative. |
| [Finding](#finding) | [C1028 v14, statement](../../claims/Yin_C_G1028_v14.md#statement) | I checked both pole hypotheses, all quantifiers and normalizations, (2)–(4) and the stated height exclusion. |
| [Finding](#finding) | [Fourier selection](../../claims/Yin_C_G1028_v14.md#rotations) | I checked inversion, the order count, survival after collection, the integer weight bounds and (5)–(7). |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G1028_v14.md#finite) | I checked both corrections, the formal logarithm and the local and global bounds (8)–(10). |
| [Finding](#finding) | [Reflected sums](../../claims/Yin_C_G1028_v14.md#energy) | I checked (11) including the groups by sign and size, all pair distances and the finite denominators. |
| [Finding](#finding) | [Ordinary sums](../../claims/Yin_C_G1028_v14.md#poisson) | I checked (12)–(14), the zero of the Blaschke product and the mean of the radial errors. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1028_v14.md#comparison) | I checked the common divisor, the logarithmic loss and the uniform constant in (3). |
| [Finding](#finding) | [Complete orbits](../../claims/Yin_C_G1028_v14.md#orbit) | I checked the occupancy count, order of limits, strict records, growth converse and squarefree example. |
| [Finding](#finding) | [Boundary examples](../../claims/Yin_C_G1028_v14.md#limits) | I checked the complete grid, the cube-root computation and their precise limitations. |
| [Finding](#finding) | [C1028 v8](../../claims/Yin_C_G1028_v8.md#statement) | I used only the local coordinate in (1) at order minus one. |
| [Finding](#finding) | [Den09, integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in arXiv 0905.0604v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09, root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, multiplicities and monomial shift. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pp. 3–4. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal valuation and the local degree weights in arXiv 2108.09857v5, Section 2, p. 4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion from absolute height to total measure in arXiv math/0701397v2, Sections 1–4, pp. 322–327. |
| [Finding](#finding) | [C904 v313, definition](../../claims/Yin_C_G0904_v313.md#statement) | I checked (1) for the given Laurent pair over any number field. |
| [Finding](#finding) | [C904 v313, places](../../claims/Yin_C_G0904_v313.md#places) | I checked field extension, the scalar product formula, finite multiplicativity and the decomposition (7). |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and the ideal norm in (16) underlying the normalization. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the scalar and vector height conventions used in the product formula. |
| [Finding](#finding) | [C904 v312](../../claims/Yin_C_G0904_v312.md#finite) | I checked multiplicativity by reduction for Laurent polynomials. |
| [Finding](#finding) | [Tao05](../literature/Tao05/readme.md#edition) | I checked the general support product inequality (1) in arXiv math/0308286v6, pp. 1–2, as attribution. |
| [Finding](#finding) | [C904 v239](../../claims/Yin_C_G0904_v239.md#frobenius) | I checked the rotation multiplier and its use for additive differences with prime power orders. |
| [Finding](#finding) | [C904 v328](../../claims/Yin_C_G0904_v328.md#remainder) | I checked contraction modulo a monic integral polynomial with unit constant term. |
| [Finding](#finding) | [C904 v329](../../claims/Yin_C_G0904_v329.md#reflection) | I checked the reflected logarithmic kernel in (6) and the new treatment of weights and denominators. |
| [Finding](#finding) | [C904 v234](../../claims/Yin_C_G0904_v234.md#poisson) | I checked (3) with $g=k$, $h=1$ and the zero at the reciprocal exterior point. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the full degree and total measure in the author manuscript arXiv 1211.3110v1, Section 1, pp. 1, 3–4. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality in (9), irreducibility, units and degree preservation for every positive power. |
| [Finding](#finding) | [C231 v1, part D](../../claims/Yin_C_G0231_v1.md#statement) | I checked the degree and measure factors for a relative norm of a nontorsion algebraic integer. |
| [Finding](#finding) | [C231 v1, descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) by counting the extensions of embeddings and applying strict minimality. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I confirmed the self-review relationship and its coverage of the norm product and degree drop. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the prior coverage of the place conventions and identity (7) of C904 v313. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the prior coverage of the strict record argument in C933 v35. |
