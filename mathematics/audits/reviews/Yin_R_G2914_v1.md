---
author: Yin
---

# Independent review of the discriminant and residue estimates in C933 v239

## Finding

I found no gap in (1) or (2) under their stated hypotheses, including arbitrary squarefree torsion factors.
For the particular cases after (2) I retain the ambient limit $u\to0$.
The condition on prime order quotients alone gives no such limit.

I performed this review at 2026-12-30T16:29 UTC as an isolated Codex reviewer for Sheng Yin with no role in developing the proof.
I checked the entire working [C933 v239](../../claims/Yin_C_G0933_v239.md#statement) with SHA-256 `7483B3A4CC7ED03A6CF256CBF820770A90A7EF368C918358042B05ADB9D93502`.
The assignment disclosed the adoption of v238 after R2911.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, without proposer discussion or defenses.
I then checked the relevant input decisions, earlier findings at their actual interfaces and local source records.
This review covers the intermediate claim only.

### Counts and normalization

Powering preserves torsion in both directions, so a fiber meeting $\Omega_*$ lies entirely in one nontorsion class.
The positive measure assertion follows because zero measure forces all moduli to be one and the integral polynomials on the power lists then have bounded coefficients and only finitely many possible roots.
The unit constant term gives $\sum s_x^+=\sum s_x^-=\mu$.
The diagonal contributes $2\mu$ to the sum defining $r$, and the positive and negative blocks together contribute at most $\mu$ times the number of nonzero logarithms.
Thus $1/n\le r\le\rho/2$, including when the torsion fraction tends to one.

In a class of size $m$, the exponent modulo $N$ is uniform on its support and has entropy $\log m$.
For $p\mid N$ the image fixes the other prime power coordinates and the reduction of the $p$ coordinate modulo $p^{v_p(N)-1}$.
The remaining entropy is the average of $\log r_p$ because the conditional distribution is uniform on each fiber.
Forgetting all conditioning except the preceding coordinates can only increase the conditional entropy of that coordinate by concavity.
The chain rule gives the bound $\log m$ after summation, and primes outside $N$ contribute zero.
Averaging proves (3), and restriction can only decrease the sum in (4) because each retained fiber shrinks or stays unchanged and the omitted terms are nonnegative.

### Subtracting the returning images

In v238 the extra differences on each invariant collection of ordered distinct image pairs have a nonzero integer product.
The layer sizes sum to $n$ and their measures to $p\mu$ by multiplicity.
The within-fiber term is $\log p$ times $\sum_y r_y(r_y-1)/(p-1)$ by transitivity on primitive quotients and the unit product.
It is at most $n\log p$ and is bounded by $n$ times the entropy of the normalized layer sizes.
Indeed the layer distribution mixes uniforms of lengths $r_y$ with weights $r_y/n$, and $\log r_y\ge (r_y-1)\log p/(p-1)$.
The Vandermonde bound charges at most $2np\mu$ for all negative layer contributions together.
This proves the separate upper bounds $A(T)+2n$ for each layer deficit and for $\mathcal B_p$ when $p\mu\le1$.

For either intersection the gain in the sum of log discriminants is twice the log absolute resultant between the two disjoint differences.
The union has size at most $2n$ and measure at most $2$, hence deficit at least $-8n$.
Replacing $k\log k$ by $k\log n$ costs $O(n)$ uniformly even for $k=0$.
Degree balance now gives $A(H),A(W)\le2A(T)+O(n)$.

The kernel in v236 is positive semidefinite because each radial exponential is a sum of Gram kernels, the phase factors preserve positivity and the logarithmic series converges absolutely at depth $1/n$.
For $b=e^{-2/n}$ and the undamped complex ratio $\xi$ in that calculation, the difference $|1-b\xi|^2-b|1-\xi|^2=(1-b)(1-b|\xi|^2)$ gives $D_{xy}\ge0$.
The diagonal differs from $\log n$ by $O(1)$ per point, the total depth cost is at most $n$ and the absolute cost of the maxima is at most $2n\sum_{\Omega}|s_x|=4n\mu$.
Thus for each of $H,W,J_0$ the two nonnegative terms in the decomposition of $\widetilde A$ have total error $O(n)$.
Since $W\subset H$, the quadratic term for $J_0$ is bounded by $2\mathcal Q(\mathbf1_H)+2\mathcal Q(\mathbf1_W)$ and its remainder sum by the one for $H$.
This controls the difference even for an empty set or a set consisting only of torsion points.

The bijection $U_p\to J_0$ multiplies the measure by $p$.
On the ordered distinct pairs in $J_0$ the extra product accounts exactly for $\log\Delta(J_0)-\log\Delta(U_p)$ in logarithmic modulus.
Its complement is invariant as well, so this cost is at most $\mathcal B_p$.
Since $A(T)+3n\ge n$, all linear errors fit (5).
Keeping every nontorsion point would give $m(U_p)=\mu>\mu/p$.

### Small fibers at one place

For $2\le l\le p^{1/4}$, the product of the $l$ preimages is fixed by the stabilizer of $y$.
Its $p$th power is $y^l$, so Bézout gives the equivariant unit $\beta_y\in\mathbb Q(y)$ of v238.
The product of $1-z/\beta_y$ over nontrivial twists belongs to that field and has valuation $k/(p-1)$ with $k=l-1$ or $l$ according as $\beta_y$ belongs to the fiber or lies outside it.
For each nontrivial $p$th root of unity $\zeta$ the depth of $1-\zeta$ is $1/(p-1)$ by reduction of the geometric sums and the cyclotomic product $p$.
Consequently $e_y k/(p-1)$ is a positive integer and $e_y\ge(p-1)/l$.

At the chosen place the ratio of the absolute and relative inertia orders is $e_y$ by the local tower formula and separability of finite residue fields.
This counts the inertia images even for a nonnormal intermediate field.
For $h$ in inertia the depth of $\beta_y-h\beta_y$ is at least $1/e_y$.
In fact simultaneous $p$th powering increases each finite positive depth $s$ to at least $\min(1+s,ps)$, and powers with exponent $p^{fm}$ return each element modulo depth $1/e_y$ by the residue degree $f$ of $\mathbb Q(y)$ and valuation invariance under $h$.
Taking $m$ large and applying the ultrametric inequality gives the bound with the original field’s index even when the conjugate fields differ.

For each of the $e_y-1$ other images, twisting the two roots leaves depth at least $1/\max(e_y,p-1)$ for each of the $l(p-l)$ extra factors.
Distinct first images count separate ordered occurrences.
All remaining factors are integral at this place, so the integer product contributes at least its valuation times $\log p$ to $\mathcal B_p$.
Per source point the valuation is at least $p/(4l)$ for sufficiently large $p$, using $p-l\ge p/2$ and $e_y-1\ge e_y/2$.
This gives the second term of (6), and $4\log l/\log p>1$ covers $l>p^{1/4}$.

### Euclidean combination and radial cost

The classes counted by $\eta_p$, $\nu_p$ and $\mathcal X_p$ partition $\Omega_*$.
Each nontorsion point in $Y_q\cap\Omega$ can be assigned a distinct preimage counted by $\eta_q$ or $\nu_q$.
Thus the mean of $\gamma_x$ is bounded by $\sum_q c_q^2(\eta_q+\nu_q)$.
Rationalizing gives a summand at least $1/(2\sqrt R)$ and its deficit from one is at most $\sqrt{\gamma_x}$.
Cauchy–Schwarz gives (8).

Squaring the Euclidean length retains the sum of the coordinate squares, so adding the higher layers gives exactly $nR$.
The coefficient increase is nonnegative, vanishes within each orbit and is constant between two orbits.
For two distinct orbits the entire increase contributes a nonnegative multiple of the logarithm of an absolute nonzero integer resultant, including for torsion orbits.
For $x\in\mathcal X_p$ the target has zero base coordinate, and the dot product is at most $\sqrt{\gamma_x}\,\|a(x^p)\|_2$.
The resulting coefficient gain is at least $c_p(\sqrt{1+\gamma_x}-\sqrt{\gamma_x})$.

Singleton fibers make the image orbit transitive of the same size, so its polynomial $W$ is the full power polynomial of $V$.
Frobenius on the symmetric functions gives $W\equiv V\bmod p$, and the nonzero integral norm of $W(x)/p$ gives $|\operatorname{Res}(V,W)|\ge p^{\deg V}$.
The ratio $m(W)/m(V)=p$ fixes the prime and orients the orbit pair.
Among these singleton pairs, primes sharing an image have distinct source orbits.
Summing over the source members uses the degree factor exactly once, and the two orders give the factor two in (9).
The remaining layer loss is at most $n\sum_p c_p^2\log p$ by the within-fiber calculation.

Both $\sum f(x)s_x$ and $\sum f(x)^2s_x$ vanish orbit by orbit, which removes the linear terms even after the diagonal is excluded in v236 (10).
The mass and absolute-difference kernels have nonnegative entries.
Their costs can therefore be enlarged first by adding cross terms and then by replacing the sum of weights by the full power list with multiplicities.
This list has mass $nC$ and absolute log moment $2\mu H_1$.
The identity for half the absolute difference saves at least $2n\mu r\sum_{p,q}c_pc_q\min(p,q)$, including equal primes, by homogeneity and monotonicity on each sign.
Dividing by $n$ gives (7) with $\rho=d/n$ on the gain and the full $n$ in the smoothing error.

### Uniform induction

On any fixed interval in (10), $t^2Z=L$, $\log p\sim2L/3$ uniformly and $p\mu\le b\rho tL=o(1)$.
The prime count at modulus one gives $(3/2)(b-a)t^{-2}(1+o(1))$ primes.
When $\rho\ge t$ and $E=O(\rho M)$ the second term of (6) is $O((M+1/\rho)/(Z^{3/4}L))=O(t^{1/2}L^{-3/4})$ per prime.
The first term sums to at most $8\mathcal H/L$ eventually.
This proves (10) with no degree dependence.

For (1) the case $E\le\rho M$ satisfies that absolute size bound since $E\ge-2\mu$.
At most $(32D+o(1))t^{-2}$ primes have $\eta_p>1/4$, fewer than half for $a=200(D+1)$ and $b=2a$.
If every $\nu_p<1/4$, the selected weights give $R\le2$ for small fixed $\epsilon$ and $g_p\ge1/(4\sqrt2)$ on their support.
The gain is at least $k_a\epsilon\rho M$ with $k_a$ independent of $\epsilon$.
Expanding $2\rho u(1+O_a(\epsilon/t))(1+O_a(\epsilon L/u))$ costs $O_a(\epsilon^2)\rho M+O_a(\rho L)$.
At $v=u/(nL)$ the remaining errors are $O_a(L)$.
Choosing $\epsilon$ sufficiently small and then $b_D$ sufficiently large bounds these costs by half the gain since $\rho M\ge b_D L$.
Division by $R$ allows the stated $c_D$.

In the other case $d/4\le d'<d$ and $n'\le n$ give $\rho'\ge\rho/4$, even if every torsion point returns.
Positivity and (5) give $0<u'\le4u/p$.
The increases of $Z$ and $M$ are at least the factors $(p/4)^{2/3}$ and $(p/4)^{1/3}$ respectively.
The first absorbs the factor four in (4), and $(p/4)^{1/3}\ge4$ ensures $\rho'\ge b_D(u')^{1/3}$.
The same $D,b_D,c_D,u_D$ apply at the smaller count.
After division by $dM$ the induction step gives
$$
\frac{A(T)}{dM}\ge \frac{c_D}{4C_0}(p/4)^{1/3}-\frac{3}{\rho M}.
$$
The first term tends uniformly to infinity and the second tends uniformly to zero as $u\downarrow0$.
This permits one choice of $u_D$ after fixing the other constants, and the descending case is empty for $d=1$.

### Coefficient and limiting quantifiers

Any subsequence violating (2) by a fixed positive amount in units of $\rho M$ has $E=O(\rho M)$ by boundedness of $K$ and $E\ge-2\mu$.
On such a subsequence (10) gives $\sum\eta_p=o(t^{-2})$ on each fixed interval.
If $\nu_p\ge\delta>0$ there, then $\rho'\ge\delta\rho$, $u'\le u/(\delta p)$ and $\mathcal H(U_p)\le\mathcal H(T)/\delta=o(Z(u'))$.
In particular $\rho'/(u')^{1/3}\to\infty$.
Equation (1) with $D=1$ would force $A(U_p)/(dM)\ge c_{D=1}\delta(\delta p)^{1/3}$, contradicting (5) since $n/(dM)=1/(\rho M)\to0$.
This proves the uniform supremum assertion in (11).

C147 v277 Theorem 2 allows the real parameter $u$ independently of the polynomial.
The rescaling $c_p=t f(p/Z)$ gives $tL/M=t^2$ and $ut^2 Z/M=t^4$ with base contribution one to $R$.
The uniform positive test score, the first moment bound and deletion of the tail give an absolute support cutoff.
The coordinate equation bounds $c_p/t$ even near zero.
With limiting prime density $g=3/2$ the endpoint equation gives $\omega^3=g^3(\theta-\sin\theta\cos\theta)$ and score $2rg/\omega^2$ for $r>0$.
The linear profile at zero gives $12^{-1/3}$, the same limit since $\theta-\sin\theta\cos\theta\sim2\theta^3/3$.
The compact parameter interval and unique subsequential values justify the uniform error in (12), including $r\to0$.

For each fixed $0<a<B$, the sum of $\eta_p+\nu_p$ on $[aZ,BZ]$ is $o(t^{-2})$.
Below $aZ$ each $\eta_p+\nu_p$ is at most one, so its sums with weights $c_p^2$ and $c_p\log p/M$ have upper limits $O(a)$ using $c_p=O(t)$, $\log p=O(L)$ and the prime count.
Taking $a\downarrow0$ after the sequence limit and using (8) costs $o(M)$ in the linear sum.
At the same depth $v$ the errors are $O(L)$ since $R=O(1)$ and $nvC^2=O(t/L)$.
Expanding $CH_1=(C-1)(H_1-1)+C+H_1-1$ leaves the prime cost of (12) multiplied by $\rho$ and a base cost $O(\rho L)$.
Now $L/(\rho M)=t/\rho\to0$ and $R\ge1$, proving (2).

### Residues and examples

Negative powers of the roots remain integral.
Coprimality makes the numerator product nonzero, and invariance under automorphisms fixing the coefficient field places it in that field.
Extending each embedding permutes the roots of $T$, so multiplying the embedded products gives a nonzero integer norm of absolute value at least one.
The arithmetic and geometric mean inequality before averaging therefore gives at least $E(T)$ since $\prod_x|T'(x)|=\Delta(T)$.
The average is over the logarithms of the full sums at the roots of $T$.
It gives no separate bound on a chosen subset, signed cancellation or a possible pole at zero.

For $d=n$ we have $u=\mu$ and $\rho=1$.
Then $\log n=o(Z(\mu))$ suffices by (3), and excluding prime order quotients gives $\mathcal H=0$ without a degree bound.
The latter example still needs $\mu\to0$.
For a check on that qualification, repeat $X^3-X-1$, irreducible by the rational root test with discriminant $-23$.
Its real root lies in $(1,4/3)$ and the two other roots have equal modulus less than one.
No positive power of the real root is rational by the distinct moduli, so prime degree forces all powers to retain degree three.
This gives $\mathcal H=0$ with constant $0<\mu<1/3$.
Here $r=1/2$ and $E=\log(27/23)/3<1/16<1/3<K(1/2)M(\mu)$.

For a shrinking strict record, a degree drop to $L_0=\mathbb Q(\alpha^j)$ would give a relative norm $\gamma$ of smaller degree.
All extensions of each embedding of $L_0$ agree in modulus on $\alpha$, giving $m(P)=[L_0:\mathbb Q(\gamma)]m(P_\gamma)$ for the minimal polynomial $P_\gamma$.
Its positive measure would contradict strict minimality through the preceding degree.
For any nontorsion unit with the stated degree preservation, a torsion quotient within a power orbit would identify two conjugates at a further power.
Across distinct exponents the heights are distinct positive multiples of the original height, and multiplication by a root of unity preserves height.
Thus any finite nonempty exponent set gives a squarefree product with $\rho=1$ and $\mathcal H=0$, including consecutive exponents, subject to the total measure limit for (2).

Substitution by $X^k$ preserves simplicity and multiplies both counts by $k$.
Each prime step has full fibers and preserves $E$ by v238, with $\mu$ unchanged.
The new $J$ sum is multiplied by $k^2/k=k$, preserving $r$.
Hence the estimates transfer for varying $k$ without reimposing the entropy condition on the substituted family.

### Source evidence and scope

I found the cited source records adequate for the uses below.
I used Ked07 Theorem 4 at modulus one with error exponent two at its recorded statement scope, which supplies no effective cutoff.
I checked the local deductions using the recorded inertia and valuation conventions and the cited algebraic identities.
I did not re-audit the original source proofs.
I used the earlier findings only to check coverage of the cited inputs.
The inequality $E\le\log n$ still allows shrinking measures as the degree grows, and the argument gives no construction of the selected residues in S48.
I make no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v239 statement](../../claims/Yin_C_G0933_v239.md#statement) | I checked all hypotheses, the full radial normalization, (1), (2) and the limiting qualifications. |
| [Finding](#finding) | [Prime images](../../claims/Yin_C_G0933_v239.md#origin) | I checked the comparison with the single factor and logarithmic estimates and the role of returns. |
| [Finding](#finding) | [Torsion classes](../../claims/Yin_C_G0933_v239.md#count) | I checked finite support, the conditional entropy bound (3) and monotonicity (4). |
| [Finding](#finding) | [Returning preimages](../../claims/Yin_C_G0933_v239.md#returns) | I checked (5) for both intersections, their difference and the full singleton preimage including torsion. |
| [Finding](#finding) | [Small fibers](../../claims/Yin_C_G0933_v239.md#small) | I checked the strengthened ramification estimate and the two size ranges in (6). |
| [Finding](#finding) | [Combined first layers](../../claims/Yin_C_G0933_v239.md#merge) | I checked (7)–(9), repeated images, orbit pair counts and radial costs. |
| [Finding](#finding) | [Prime intervals](../../claims/Yin_C_G0933_v239.md#intervals) | I checked the uniform range of (6), the density and the error in (10). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0933_v239.md#induction) | I checked both alternatives, the choice of constants and closure for every smaller nontorsion count. |
| [Finding](#finding) | [Optimal coefficient](../../claims/Yin_C_G0933_v239.md#coefficient) | I checked (11), (12), the order of the two limits and all errors relative to the main term. |
| [Finding](#finding) | [Residues and examples](../../claims/Yin_C_G0933_v239.md#applications) | I checked the averaged Laurent inequality, consecutive and arbitrary powers, substitutions and the degree limitation. |
| [Finding](#finding) | [C933 v238 statement](../../claims/Yin_C_G0933_v238.md#statement) | I compared the logarithmic estimate for arbitrary squarefree unit products. |
| [Finding](#finding) | [C933 v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked positivity by the finite power lists and the count and entropy identities (3)–(5). |
| [Finding](#finding) | [C933 v238 products](../../claims/Yin_C_G0933_v238.md#completion) | I verified (6), (7) and the integer product on each invariant subcollection of ordered pairs. |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the orbit index, (9), (10), the distinguished root and the valuation count before its simplification in (8). |
| [Finding](#finding) | [C933 v238 residues](../../claims/Yin_C_G0933_v238.md#limits) | I checked the embedding norm, the derivative product and full fibers in a prime substitution. |
| [Finding](#finding) | [C933 v238 decision](../../claims/Yin_C_G0933_v238.md#decision-logarithmic-all) | I confirmed the selection of the layer, inertia and residue arguments. |
| [Finding](#finding) | [C933 v231 weights](../../claims/Yin_C_G0933_v231.md#weights) | I used (5) on indicators, including the factor two on the disjoint differences. |
| [Finding](#finding) | [C933 v231 decision](../../claims/Yin_C_G0933_v231.md#decision-residues) | I confirmed the selected maximum and minimum calculation. |
| [Finding](#finding) | [C933 v236 statement](../../claims/Yin_C_G0933_v236.md#statement) | I checked the preserved degree assumption in the opening comparison. |
| [Finding](#finding) | [C933 v236 kernel](../../claims/Yin_C_G0933_v236.md#radii) | I checked the series, the off-diagonal comparison, (10) for invariant weights and the radial saving. |
| [Finding](#finding) | [C933 v236 scaling](../../claims/Yin_C_G0933_v236.md#weights) | I checked the two real parameters, the density, continuity at zero and the uniform bounds (13)–(14). |
| [Finding](#finding) | [C933 v236 errors](../../claims/Yin_C_G0933_v236.md#error) | I checked the smoothing, layer and base costs before normalization. |
| [Finding](#finding) | [C933 v236 decision](../../claims/Yin_C_G0933_v236.md#decision-one-large-factor) | I confirmed the selected kernel, scaling and error arguments. |
| [Finding](#finding) | [C933 v237 congruence](../../claims/Yin_C_G0933_v237.md#returns) | I checked (3) for the full power polynomial of a nontorsion singleton orbit. |
| [Finding](#finding) | [C933 v237 decision](../../claims/Yin_C_G0933_v237.md#decision-all-nontorsion) | I confirmed the adopted section containing the prime congruence. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality through the degree and the relative norm argument for degree preservation. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selection of the record argument. |
| [Finding](#finding) | [C147 v277 coefficient](../../claims/Yin_C_G0147_v277.md#statement) | I matched the ordered statistic and both branches of the coefficient. |
| [Finding](#finding) | [C147 v277 Theorem 2](../../claims/Yin_C_G0147_v277.md#score) | I checked the unrestricted real parameter, finite prime weights, denominator and uniform optimization. |
| [Finding](#finding) | [C147 v277 compactness](../../claims/Yin_C_G0147_v277.md#proof) | I checked the rescaling, moment bounds and common support cutoff. |
| [Finding](#finding) | [C147 v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | I checked the atom bound in (7) and the limit normalization in (8)–(9). |
| [Finding](#finding) | [C147 v277 profile](../../claims/Yin_C_G0147_v277.md#profile) | I checked the endpoint equations for the sine and linear profiles and uniformity at zero. |
| [Finding](#finding) | [C147 v277 decision](../../claims/Yin_C_G0147_v277.md#decision-optimal-radial-prime-weights) | I confirmed that the adopted argument includes the real optimization theorem. |
| [Finding](#finding) | [C147 v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | I checked the Gram decomposition (7) used in v236 at positive depth. |
| [Finding](#finding) | [C147 v274 density](../../claims/Yin_C_G0147_v274.md#density) | I checked the interval count and removal of a neighborhood of zero used in the scaling. |
| [Finding](#finding) | [C345 v728 inertia](../../claims/Yin_C_G0345_v728.md#weights) | I checked the relative inertia index in the local tower used in v238. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched Section 1 of the first preprint for the total natural logarithm including unit circle roots. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I matched the ordered absolute discriminant and the Vandermonde inequality (33) in Section 9 of the second preprint. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention for evaluating a monic resultant on an orbit. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used the recorded statement of Theorem 4 on printed page 3 for the prime count at modulus one. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height, invariance under field extension and division by the minimal degree in the exponent example. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational transitivity from Theorem 5.10 for the within-fiber product in v238. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the inertia kernel, finite residue extensions and value group at the restricted place in Tags 09EC, 09ED and 09E8. |
| [Finding](#finding) | [R2911 coverage](Yin_R_G2911_v1.md#finding) | I confirmed the coverage of the v238 layer products, inertia depths, Laurent norms and full fibers. |
| [Finding](#finding) | [R2818 coverage](Yin_R_G2818_v1.md#finding) | I checked the coverage of v231 (5) for disjoint differences. |
| [Finding](#finding) | [R2908 coverage](Yin_R_G2908_v1.md#finding) | I checked the coverage of the v236 kernel, rescaling and smoothing errors. |
| [Finding](#finding) | [R2910 coverage](Yin_R_G2910_v1.md#finding) | I confirmed the coverage of the v237 singleton orbit congruence. |
| [Finding](#finding) | [R1890 coverage](Yin_R_G1890_v1.md#finding) | I confirmed the coverage of the strict record norm descent in v35. |
| [Finding](#finding) | [R2101 coverage](Yin_R_G2101_v1.md#finding) | I checked the coverage of Theorem 2 of C147 v277 including its endpoint cases. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of the review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unnormalized measure and unrestricted domain solely to delimit the finding. |
| [Finding](#finding) | [Selected poles](../../strategies/Yin_S_G0048.md#selected-poles) | I checked the distinction between the motivating subset of poles and the complete sum in v239. |
