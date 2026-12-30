---
author: Yin
---

# Independent review of the interpolation degree excess in C904 v326

## Finding

At 2026-12-30T14:08 UTC I found **no unresolved mathematical gap** in the [full working candidate](../../claims/Yin_C_G0904_v326.md#statement) with SHA-256 `97F62BF793031725A9F70AFDA05D543ABCC201A5FE2047DD6F890A90C7665CB0`.
The bounded height in (3) holds on the shrinking record tail before selection.
The power bound (2) and its subset consequence hold under either selection in (1), uniformly for the indicated choices and $1\le k<b$.

Sheng Yin is the record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the Task setting, startup facts, fixed digest, points to scrutinize and notice of earlier adoptions including v325 with R2894.
I formed my initial findings from v326 and the relevant mathematical bodies with assessment histories withheld, then checked the applicable decisions, review passages and local source inspections.
I used no proof development dialogue or author defense.
This review concerns an intermediate result and makes no Task completion assessment.

### Records, choices and degrees

The leading coefficient enters the total logarithmic measure even for constants.
At the ceiling $\log 2$ each coefficient in position $j-i$ of a degree $j$ competitor has modulus at most $2\binom ji$.
Finiteness in bounded degree gives attainment and $d\to\infty$.
Below this ceiling strict decrease excludes a removable zero and a proper factor of positive measure, and the two extreme coefficients have modulus one.
Smyth's theorem applies eventually to the irreducible minimizer since $\exp(\mu)$ falls below the stated cubic root threshold.
Inversion has no fixed root, and irreducibility and positive measure exclude torsion.
If a power dropped degree, each embedding of the power field would have extensions giving the root equal modulus.
The relative norm would be a unit of lower degree whose total measure equals $\mu$ divided by the degree of the power field over the field of that norm.
This contradicts strictness even at equality.

Under failure of the gap, the first degree attaining each earlier minimum gives another strict drop until a bounded initial range.
Persistent failure of the square root selection would charge at most $1/\log d$ per step in $\log M$, with successive charges decreasing at least geometrically in reverse order.
For the half degree selection the cap in v321 is immaterial eventually.
The charges are bounded by $1/(x(\log x)^2)$ at $x=\log d$ spaced at least $\log 2$ apart, so their sum is bounded as well.
Either persistent failure contradicts shrinking by comparison with the positive minimum in the initial range.
This gives the two selections separately.

Power stability prevents any two distinct roots from having torsion quotient.
At ceiling and auxiliary degree one, the labels in C995 v1 are therefore the actual inverse pairs, giving $u\ll(\log(3d))^{36}$ and $b\ge d^{2/3}$ eventually.
In the inversion case a double flip meeting a proper subset once changes just one term in the top interpolation coefficient.
On a full block its vanishing would force the nonzero changes at any two labels to sum to zero, impossible on three labels.
In the oriented case cycling three labels carrying both signs gives a nonzero difference vanishing at $q-2$ nodes.
For coherent values cycling two included labels and one omitted label gives $q-1$ agreements, forcing extension at degree at most $q-2$ by uniqueness.

The monic polynomial of a half determines its root set, so its coefficient field $K$ is fixed precisely by the half stabilizer in the splitting field.
The $2u$ conjugate halves partition the roots, and the half stabilizer has index two in the block stabilizer.
The quotient induces the involution $\tau$ on $K$ over the trace block field.
Transport of nodes with values gives $A\in K[T]$ and $A^\tau(t_j)=x_j^{-k}$ even when the lift permutes the nodes.
The powers at distinct nodes are distinct, so $A$ is nonconstant and $AA^\tau-1$ has degree $2r$.
Divisibility by the block polynomial gives $2r\ge b$.
Since both sides have degree below $b$, the sum congruence gives $A+A^\tau=C_k$ and $r\ge k$.
For $k=r$ monicity gives $\gamma-1=-\tau(\gamma)\ne0$, and for $k<r$ both endpoint coefficients are $\gamma$.
Thus $Q$ has actual degree $2r$ and nonzero constant term, and division by $f$ followed by reversal gives (4) with $\deg D=e$.

### Finite and infinite places

Trace substitution preserves the maximum coefficient norm by triangular recovery from the highest powers.
Strict dominance applies above norm one, and otherwise inversion symmetry rules out reduction to $X^k$ even in characteristic two.
The monic integral $f$ has norm one.
Reduction after scaling by maximal coefficients proves multiplicativity, so reversal and the monomial shift give all the equalities for $p_v$.
In a splitting field the product formula cancels the leading coefficient of $D$ in $L$, leaving the sum of the root heights with multiplicities, zero for a constant.
Each embedding of $K$ has equally many extensions and relative ramification indices times residue degrees sum to the extension degree above each prime.
The average of $m(f^\sigma)$ is therefore $\mu/(2u)$, giving (5) with the indicated sign of $J$.

The monic quotient over the local ring is free in the power basis, and evaluation at the distinct roots over a splitting field gives the product defining $R$.
Disjointness of the two halves makes it nonzero.
A nonzero reduced multiplier $D^\star/c_v$ times any nonzero reduced polynomial of degree below $b-e$ is nonzero of degree below $b$.
This proves independence in the quotient even if the reduction of $f$ has multiple roots or the multiplier loses degree.
A lifted completion has unit determinant.
Equation (4) puts the first $b-e$ image columns in $c_v^{-1}$ times the integral lattice by monic division, with the other columns integral.
Taking the determinant in the power basis and summing the finite bounds gives the lower bound in (6), including $e=0$.

For a root list of size $j\le2b$ the squared Vandermonde bound gives log discriminant at most $j\log j+2(j-1)\mu$ at every embedding.
All three nonzero integral discriminants have nonnegative mean logarithm.
In the product discriminant the cross term has mean $2\mathbb E_\sigma\log|\sigma R|$ since $f^\star=f(0)f^\tau$ and the unit $f(0)$ has mean log modulus zero.
This gives the upper bound in (6) and $J\ll\log(2b)$.
Bounding the other $2u-1$ embeddings of $K$ proves (7) for each half without a loss depending on the splitting field degree.

### Derivatives and the signed sums

The rational function $F/Z$ is nonzero and vanishes on the half since $Z$ is nonzero there.
Its Euler derivative is $W/Z^2\ne0$.
The integer exponents cost at most one at finite places, so the highest surviving coefficient gives $\bar m(W)\ge-J$.
The two formulas for $W$ agree by $F^*=F+Z$.
After a shift both rational presentations have degrees at most $2r$, so C979 v13 (5) bounds the integrated logarithm of the common factor in the minimum estimate by $\log r+O(1)$.
Indeed it is enough to bound the factor by $10r$ times the two maxima of one and the respective normalized logarithmic derivative moduli.
For $V=\max(|F|,|F^*|)$ we have $\log^+|F|\le\log V+\log 2-\log|Z|$ almost everywhere.
Inversion preserves the integral and $m(Z)=0$, giving the first inequality of (8).
Taking the positive logarithm in the same pointwise upper bound gives the second.
The signed measure of $D^\sigma$ is at most that of $F^\sigma$ since $f^\sigma$ is monic.
This proves the positive part bound in (9), and substitution of (5) and $\bar m(W)\ge-J$ gives its other inequality.

For either half, reflection divides the distance between exterior points by the product of their moduli, and a mixed pair gives equality in the normalized comparison.
The disk identity and the damping inequality then give $L_{ij}\ge0$.
The absolutely convergent energy expansion cancels the ordered off-diagonal smoothed logarithms, leaving the negative log discriminant, the diagonal of size $O(b\Lambda)$ and $O(b)$ from damping and the positive log moduli.
Equation (7) gives (10) at each embedding.
Splitting the damping between the two factors in Cauchy–Schwarz gives (11) since the second squared norm is at most $-\log(1-\exp(-2/b))$.
For the inverse half, removing damping costs at most one in total on the circle, and the exterior root moduli and leading factor cost at most two more.
The disk bound follows also by summing the Poisson majorants for linear factors in v317 (9).
Applying it to $f^\star$ inside and to its degree $b$ reversal at $1/z$ outside gives (12).

Each marking root satisfies $|y|\le\exp(1)+\exp(-a)\max(1,|y|)$, so its modulus is bounded.
Two indices assigned to it have distance $O(\exp(-a))$ and hence contribute at least $a-O(\Lambda)$ to their ordered pair loss.
For the nonempty groups, $(h_j-1)^2\le h_j(h_j-1)$ and there are at most $e$ groups.
This gives (13) with $h=0$ for an empty list.
For each cofactor root $y$ in (14) the remaining distance factors become $|1-\beta_i w|$ with $(\beta_i,w)=(x_i,1/y)$ outside or on the circle and $(x_i^{-1},y)$ inside.
In the latter case the extracted $|x_i|$ cost at most one in negative logarithms by the inverse half.
Each retained modulus is at least $\exp(-a-1)$.

Deleting $h$ smoothed logarithms lowers the sum by at most $h\log 2$.
Away from distance $\delta=b^{-1/2}$ the total replacement loss is $O(\delta^{-1})$ since $\sum_i|\beta_i-\exp(-2/b)c_i|=O(1)$.
At most $\delta^{-1}$ exceptional exterior moduli have $\log^+|\beta_i|>\delta$.
Each other close point contributes at least a constant times $\delta^{-1}$ to the positive kernel sum, whose upper bound is $b+O(\sqrt{\mathcal E}/\delta)$ by the stated convergent series.
Thus $O(S)$ points cost at most $a+1+\log 2$ each, proving (14).

Including the leading coefficient with every retained evaluation gives $(b-h)m(D^\sigma)$ before the error, by reversal.
This is at least $b\,m(D^\sigma)-h\max(0,m(D^\sigma))$ even for negative measure.
At the retained indices the right side of (4) is nonzero and its log moduli sum to at most $b\log 2+(r+k)\mu$.
Restoring the omitted $f^\star$ terms costs $O(hS+b)$ by (12), so the full signed sum for this factor is exactly $\log|\sigma R|$.
Averaging and using (6) gives $b\bar m(D)+(b-e)J=bL-eJ$ as a lower bound for the left side of (15).
The loss involving positive measures is at most $h_* I(F)$ by (9).
Since $u\ll\Lambda^{36}$, we have $h_*S\ll b^{15/16}\Lambda^{38}$ and $eaS\ll b^{7/8}\Lambda^{19}$.
These terms, $eh_*$, $h_*\Lambda$ and $eJ$ are all $o(b)$.
Absorption of $2h_*L$ gives $L\ll1$, followed by (16) using $2I(W)-\bar m(W)$ for the averaged absolute logarithm.

### Arbitrary omissions and recovery of the height

Removing a Laurent monomial leaves exactly the exponent width in linear factors, including the empty product.
The Poisson mean of each factor after subtracting its constant measure has the stated reflected form, also for circle zeros.
At $s=1/n$ their grid products are $|1-\exp(-1)z_j^n|$, and undoing damping costs at most $l_0/(2n)$ pointwise.
Differentiation at $s>0$ is legitimate by local uniform convergence of the kernel series and its derivative against integrable $g$.
The sign is $\sum_j P=l_0+2\partial_s g_s$.
For $t=\exp(-s)|z|\ge v=\exp(-\delta)|z|$, the derivative in the angular cosine of the kernel ratio has sign given by $(t-v)(1-tv)\ge0$.
At cosine one the ratio is at most $2(1-v)/(1-t)\ll\delta/s$.

At $\delta$ the kernel and its derivative give the two bounds with factors $\delta^{-1}$ and $\delta^{-2}$.
Integrating the upper bound for $\partial_s g_s$ from $1/n$ to $\delta$ therefore bounds $g_{1/n}$ below by $-O(\sqrt b\,\Lambda(1+\|g\|_1))$ everywhere.
Removing any $h_0$ values with denominator still $n$ gives (17), and a retained zero gives the inequality immediately.
No distribution assumption enters this estimate.

For $k<r/2$ the top coefficient $(r-k)\gamma$ recovers $\log r-O(1)$ before the finite cost $J$.
Otherwise $n=2k$ lies between $b/2$ and $2b$, even at $k=r$ where the top derivative coefficient cancels.
Every grid zero of $F$ comes from $D$, hence at most $e$ distinct points are removed.
At every retained point $\partial Z(\eta)=n\eta^k$, so $W(\eta)=-n\eta^kF(\eta)$.
Every grid point is a finite unit, hence $|F(\eta)|_v\le p_v$ and the product formula gives a mean log modulus for $W(\eta)$ of at least $\log n-J$.
Embeddings transport the entire grid and the omitted set together.
The normalized lower sum is at least $\log n-J-O(e\Lambda/n)$ since $J\ge0$.
The width of $W$ is at most $2(r+k)\le4b$, so (17) and the averaged bound in (16) cost $O(1+e\Lambda^2/\sqrt b)=O(1)$.
This gives (18) in both ranges.
The $\log r$ terms in (8) now cancel, leaving $I(F)+J\le2\bar m(F)+2J+O(1)=2L+\mu/u+O(1)$.
Since $|X^r|=1$ on the circle and the shift preserves finite norms, $T(1,Q)=I(F)+J$, proving (3).

### Pole count, scope and source evidence

The numerator one cancels no zeros of $Q=fD$.
The half gives $b$ distinct original pairs and there are at most $e$ further distinct nonzero nontorsion poles outside the orbit, regardless of orders or degrees.
This count is for the single quotient before conjugation.
Under either selection, C904 v325 (3) with the absolute height bound excludes its bounded pair count alternative eventually.
It gives $\log(2+e)\gg\log d$, so reducing an absolute positive exponent absorbs the additive two.
Since $b\le d$, taking a smaller exponent also covers $e>b^{1/8}$ and the direct case $r\ge b-2$.
For $q\ge6$ the direct bound $q-4\ge q/3\ge q^{1/8}$ suffices.
Otherwise the same interpolant extends and $2r_q-q\ge2r_q-b\ge b^c\ge q^c$.
The argument supplies no construction attaining small excess and uses $k<b$ for equality of the trace polynomials.

I found the recorded source evidence sufficient at these interfaces.
Den09 v1 supplies the circle convention without relying on its questioned sentence about normalized height.
Hay59 (1.2) applies after removing powers at zero and allows integrable boundary zeros.
The locator qualification in R2842 concerns C917 v94, where the definition of $D_N$ is under the real weights and (7) is in the following section on the second moment.
Its signed factor estimate uses the total absolute multiplicity bound $2v$ for degrees at most $v$ and requires no order of agreement at zero.
The ten direct Claim bodies through their final prose newlines match the digests in the selected reviews below.
I used those findings at their recorded interfaces and checked the adaptations in v326 directly.
This scope excludes fresh audits of the original external proofs and of the complete chains behind the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v326 statement](../../claims/Yin_C_G0904_v326.md#statement) | I checked both selections, all assignments, the common exponent range and the separate height assertion. |
| [Finding](#finding) | [C904 v326 context](../../claims/Yin_C_G0904_v326.md#origin) | I checked how the constant cofactor enters the earlier proof and why extra poles matter here. |
| [Finding](#finding) | [C904 v326 factorization](../../claims/Yin_C_G0904_v326.md#factor) | I checked the full half, its field, the two endpoints and the actual degrees in (4). |
| [Finding](#finding) | [C904 v326 places](../../claims/Yin_C_G0904_v326.md#places) | I checked the root height, local basis completion, determinant and discriminant estimates in (5)–(7). |
| [Finding](#finding) | [C904 v326 derivatives](../../claims/Yin_C_G0904_v326.md#derivative) | I checked nonvanishing, the two pointwise bounds and both inequalities in (8) and (9). |
| [Finding](#finding) | [C904 v326 distances](../../claims/Yin_C_G0904_v326.md#clusters) | I checked (10)–(14) for both halves, repeated cofactor roots and deletion of the union of close groups. |
| [Finding](#finding) | [C904 v326 cofactor height](../../claims/Yin_C_G0904_v326.md#bound) | I checked the signed sums, the loss from the omitted points and absorption in (15)–(16). |
| [Finding](#finding) | [C904 v326 sampling](../../claims/Yin_C_G0904_v326.md#poisson) | I checked (17) for arbitrary omissions, circle zeros and the full grid denominator. |
| [Finding](#finding) | [C904 v326 conclusion](../../claims/Yin_C_G0904_v326.md#conclusion) | I checked the two ranges of powers, transported omissions, recovery of (3), the pole comparison and the uniform subset conclusion. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment through each degree, strict descent, eventual reciprocity and the degree of every power. |
| [Finding](#finding) | [C904 v310 threshold](../../claims/Yin_C_G0904_v310.md#statement) | I checked the strict comparison at the square root cutoff. |
| [Finding](#finding) | [C904 v310 selection](../../claims/Yin_C_G0904_v310.md#selection) | I checked the first attaining degrees and the reverse geometric bound. |
| [Finding](#finding) | [C904 v321 threshold](../../claims/Yin_C_G0904_v321.md#statement) | I checked the cap and the weak comparison through half the degree. |
| [Finding](#finding) | [C904 v321 selection](../../claims/Yin_C_G0904_v321.md#comparison) | I checked the summable costs in the existence argument. |
| [Finding](#finding) | [C995 v1 assumptions](../../claims/Yin_C_G0995_v1.md#statement) | I checked the ceiling and the record hypotheses for the rational splitting field action. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the number and size of blocks and the permutations available on actual pairs. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the supported lifts and transport of the two canonical halves used in v322. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the stabilizer indices and the disjoint conjugate selections. |
| [Finding](#finding) | [C904 v314 fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked the identification of the trace block stabilizer in the field calculation of v322. |
| [Finding](#finding) | [C904 v322 statement](../../claims/Yin_C_G0904_v322.md#statement) | I checked the block notation, coherent assignments and degree bounds before selection. |
| [Finding](#finding) | [C904 v322 subsets](../../claims/Yin_C_G0904_v322.md#actions) | I checked double flips, mixed triples and extension of the same low degree polynomial. |
| [Finding](#finding) | [C904 v322 halves](../../claims/Yin_C_G0904_v322.md#halves) | I checked the coefficient field, involution, product divisibility and exact trace identity for the stated powers. |
| [Finding](#finding) | [C904 v322 reversal](../../claims/Yin_C_G0904_v322.md#linear) | I checked the forward fixed degree reversal with the actual interpolation degree. |
| [Finding](#finding) | [C904 v322 local norms](../../claims/Yin_C_G0904_v322.md#height) | I checked which endpoint and finite norm calculations persist for a nonconstant cofactor. |
| [Finding](#finding) | [C904 v322 derivatives](../../claims/Yin_C_G0904_v322.md#derivative) | I checked the pointwise minimum estimate through (14) with the new nonvanishing argument. |
| [Finding](#finding) | [C904 v322 grid](../../claims/Yin_C_G0904_v322.md#grid) | I checked the use of the full grid in the earlier equality case for context. |
| [Finding](#finding) | [C904 v313 normalization](../../claims/Yin_C_G0904_v313.md#statement) | I checked the joint height of the given presentation and the weights for all embeddings. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked extension invariance, the product formula, finite norm multiplicativity and monomial shifts. |
| [Finding](#finding) | [C979 v13 derivatives](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked (5) for both rational presentations at scale twice the interpolation degree. |
| [Finding](#finding) | [C917 v94 weights](../../claims/Yin_C_G0917_v94.md#real-weights) | I checked the scaled positive logarithm in the definition used by C979 v13. |
| [Finding](#finding) | [C917 v94 integral](../../claims/Yin_C_G0917_v94.md#green) | I checked (7) for signed factors with bounded total multiplicity at the chosen scale. |
| [Finding](#finding) | [C904 v316 potential](../../claims/Yin_C_G0904_v316.md#potential) | I checked the damping, reflection and kernel comparison adapted to one half at each embedding. |
| [Finding](#finding) | [C904 v317 Poisson mean](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) for interior, exterior and boundary roots with the reflected parameter. |
| [Finding](#finding) | [C904 v325 pole comparison](../../claims/Yin_C_G0904_v325.md#statement) | I checked (3) for the actual pair height and distinct additional poles of one quotient before conjugation. |
| [Finding](#finding) | [C904 v325 selections](../../claims/Yin_C_G0904_v325.md#selected) | I checked both thresholds and the fixed height consequence for an unbounded pair count. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the delegated continuation for context. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted quantifiers and the convention for total measure. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Section 1 convention on pages 1–2 for probability arclength, leading coefficients and Laurent monomials. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and the handling of boundary zeros on printed pages 1–4 of the electronic edition. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 as used in the record reduction. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked DLMF 3.3.1–3.3.2 at distinct complex nodes for the interpolation formula in v322. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field, fixed field and orbit facts on pages 31, 37 and 42–46 for the descent in v322. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer valuation and ideal norm weights on page 4 against v313. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the prior review of the record and relative norm argument in C933 v35. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the scope of the prior review of the square root selection in C904 v310. |
| [Finding](#finding) | [R2890](Yin_R_G2890_v1.md#finding) | I checked the scope of the prior review of the half degree selection in C904 v321. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked the scope of the prior review of the block bound and supported lifts in C995 v1. |
| [Finding](#finding) | [R2891](Yin_R_G2891_v1.md#finding) | I checked the scope of the prior review of the subset, half field, endpoint and derivative arguments in C904 v322. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the scope of the prior review of the local weights and extension of the field in C904 v313. |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I checked the scope of the prior review of the general rational derivative bound in C979 v13 and the location of the signed factor estimate. |
| [Finding](#finding) | [R2880](Yin_R_G2880_v1.md#finding) | I checked the scope of the prior review of the reflected distances and positive kernel count in C904 v316. |
| [Finding](#finding) | [R2883](Yin_R_G2883_v1.md#finding) | I checked the scope of the prior review of the linear factor Poisson identity in C904 v317 including a zero at the transformed center. |
| [Finding](#finding) | [R2894](Yin_R_G2894_v1.md#finding) | I checked the scope of the prior review of the extra pole count and both selected comparisons in C904 v325. |
