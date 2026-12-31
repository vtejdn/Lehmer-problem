---
author: Yin
---

# Independent review of the sparse direction bound for products of modular units

## Finding

**I find (1), (2) and (3) proved with the stated quantifiers.**
The constant in (1) depends only on the support bound.
The estimate in (2) has an absolute constant at every admissible level, and (3) holds for each list in the simultaneous selection at sufficiently large levels.

At 2026-12-31T08:04 UTC I reviewed the entire working [C1013 v3](../../claims/Yin_C_G1013_v3.md#statement) for Sheng Yin as a separate Codex delegate in a fresh context.
The SHA-256 of the entire file was `0F114782E61CE3CAAEBBE33759864F57F16EFFDF7BB3D5334C39C998C0A3B015`.
I took no part in proof development.
The assignment supplied the scope, startup facts and earlier adoption labels.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the relevant decisions, source evidence and input reviews.
I used no development dialogue, author defense or earlier review of this candidate.

### Disjoint disks and the two repetition bounds

With the marking $\tau/p$, the matrix with first row $(a,b)$ gives $(a\tau+b)/p$ after identifying the two lattices.
Right translation by $j$ sends $(a,0)$ to $(a,ja)$ modulo $p$.
The effective sign leaves precisely one such cusp for each $a\in G$, with period $p$.
A matrix with nonzero bottom left entry sends height above one to height below one, so equality of two represented points forces the same cusp and a translation by a multiple of $p$.
Thus the disks count each source point at most once.
Their radial variable is $y=-p\log|t|=2\pi\Im\tau$, and $C=12>2\pi$ restricts them to this range.

In each ratio both evaluation points of $\wp'$ have odd order $p$, so they avoid its poles and zeros in the interior.
The width one limits in v1 are nonzero and finite.
At width $p$ the signed expansions give $S_a(x)$ also for negative exponents.
Since $k^2=-1$, the orders pair with opposite signs.
For the matrix $M$ in v1 this gives $\sum_G S_a(x)^2=2\|Mx\|_2^2$.
In the Fourier estimate the two equal modes at $\pm1$ exceed the sum of the remaining absolute multipliers by at least $(4/\pi^2-1/4)p$.
The full residue norms in v1 (8) are $4\|Mx\|_2$ on the left and $\|V\|_2=2\sqrt p\|x\|_2$ before applying the multipliers on the right.
The sum of absolute multipliers is $\widehat d(0)<p/4$, verifying both uniform bounds in (4).

For $x\ne0$ there is a nonzero order, and the total pole order is $D_x=\sum_T|S_a(x)|\le p^2L$ with $L=\|x\|_1$.
Valence bounds the number of distinct preimages of every pair by $D_x$.
For $(H_1,h_c)$ the integral monic equation in v1 has $e\deg_Y F=D_f$ and the whole fiber product equals $F^e$.
The local basis at each zero of $f$ works for Laurent series in $t$ after inverting $f$, so poles of $g$ there cause no loss of branches.
Outside finitely many nonzero base values, specialization of the coprimality identity for $F,F_Y$ gives simple roots of $F$.
Their multiplicities in the product are exactly $e$, bounding distinct preimages by $e$ even when counted over all disks together.
Finite valence leaves just finitely many exceptional pairs.

### Uniform arrays and the change of logarithms

Set $z'=z-\rho x$ with $\rho=\langle z,x\rangle/\|x\|_2^2$.
For $D_q(t^{d(as)})$ in v1 (7) the denominator contributes four copies of the series on $\pm as$ and the numerator subtracts one copy on $\pm2as$.
At frequency index $d$ before the inner sum this assigns the second term to $(d/a)/2$ in $G$, with zero for $p\mid d$.
The signs disappear in log modulus.
Applying the signed extension to the numerator and denominator of each ratio gives $v_0=JE(x/L)$ and $w_0=JEz'$ in v2 (1)–(2), with slopes $S_a(x)/(pL)$ and $S_a(z')/p$.

The signed extension doubles inner products and preserves orthogonality.
The permutation in $J$ gives norm factors between three and five in both counting norms.
Consequently $\|v_0\|_2\ge3\sqrt{2/r}$ and $\|w_0-\lambda v_0\|_2\ge3\sqrt2\|z'\|_2\ge3\|w_0\|_2/5$ for every real $\lambda$.
Independence gives $W=\|w_0\|_2>0$, and $H=10\|z'\|_1$ controls $\|w_0\|_1$ and the second slope.
By (4) and $L^2\le r\|x\|_2^2$, the first slopes have squared sum at least $c_r p$ and modulus at most one.
With $0<c_r<1$ and $\gamma=c_r/4$, fewer than $\gamma p$ slopes of modulus at least $\gamma$ would give a squared sum at most $(\gamma+\gamma^2)p<c_rp$.
Each of at most $4r$ support labels excludes at most $\delta p$ indices by permutation of $1,\ldots,n$.
Taking $0<\delta\le\min(\gamma/(8r),3/5,3\sqrt{2/r})$ verifies v2 (3) with at least $\delta p$ copies and $\|v_0\|_1\le10$.
Indeed the number of positive integers strictly below $\delta p$ is at most $\delta p$, even at the smallest levels.
At $p=5$ there is just one label in $T$, so the independent pair and the special nonzero list are both absent.

### Equations, crossings and the uniform lower bound

Use the actual functions $f=h_x$ and $g=h_z$ in the chart of v2, with actual logs $\widetilde F,\widetilde B$.
At the reduced level $b/m$ with $m>0$, choose integers $i,j$ with $mi+bj=1$.
For $Z=g^m f^{-b}$ and $W_1=f^i g^j$ the inverse is $f=Z^{-j}W_1^m$, $g=Z^iW_1^b$.
Thus the polynomial in v2 (5) comes from $P_0(Z^{-j}W_1^m,Z^iW_1^b)$ with first variable $Z$ and root variable $W_1$.
The inverse is integral and bijective on exponents, so arbitrary content, negative powers and repeated factors are allowed.
Clearing monomials preserves the torus integral.
Adding Jensen’s formulas for the polynomial in the root variable and its reversal gives the mean sum of absolute logarithms of root moduli after subtracting both extreme coefficient measures from twice the total measure.
Both subtracted measures are nonnegative by integrality, giving the factor $4\pi$ with unnormalized phase.
Vanishing extreme coefficients exclude only finitely many phases, and circle roots give zero correction.

On a regular crossing, $\log|W_1|=\widetilde F/m$ and $\partial_y\log|Z|=m\widetilde F\partial_y\widetilde R$, where $\widetilde R=\widetilde B/\widetilde F$.
In the coordinates $(-y/p,\theta)$ the phase derivative is $-pU_y-U_\theta^2/(pU_y)$ for $U=\log|Z|$, giving speed at least $p|U_y|$.
Partitioning the regular graphs into disjoint Borel pieces therefore gives $p\widetilde L\le4\pi E_0m(P_0)$.
The inverse chart preserves the repetition bound and each exceptional pair projects to one phase.
Persistence of any finite subset of regular crossings gives lower semicontinuity and extends the inequality to all real levels.

Now $F_a=\widetilde F/L$ and $B_a=\widetilde B-\rho\widetilde F$.
The level $R=\sigma$ corresponds to $\widetilde R=\rho+\sigma/L$, and the weight $F_a^2|\partial_yR|$ is the original weight divided by $L$.
A positive lower bound for $|F_a|$ also bounds $|\widetilde F|$ from below.
Thus v2 (7) holds with cost $K_0=E_0m(P_0)/L$.
Only the original functions require a holomorphic monomial chart.

I checked the subsequent argument with this cost and real arrays.
Radial substitution supplies a second factor of $|\partial_yR|$ in v2 (8), and normalization over labels gives squared variation $O(MK_0/p^2)$ between fixed radii for clipping height $M$.
If $HK_0=o(p^2W^2)$, taking $M=C_1H\log(2K)$ at fixed $K$ makes this $o(W^2)$.
The inner index $\ell$ contributes $O(W/\sqrt{y\ell^3})$ in the averaged norm by orthogonality and permutation of labels.
Removing the tail costs $O(W/\sqrt K)$ after division by $F_a$ on the chosen strip.
Taking the sequence limit before increasing $K$ therefore controls the unclipped ratios even when $H/W$ grows.

For $j\le n$ the inverse divisor sum for $v_0$ needs only $\ell\le1/\delta$ by the support restriction.
Since $j/a$ runs over $G$ and $e^{-jy/p}\ge e^{-y/2}$, a fixed radius gives the uniform positive norm in v2 (14) on every retained label.
Comparison with a larger fixed radius where the first correction decays exponentially bounds the averaged norm of $b_a/A_a$ by $O(W)$.
Sending the larger radius to infinity after the sequence limit then yields v2 (15).
Inverting the difference for fixed $K>1/\delta$ costs $o(W)$ for the terms with $\ell\le K$.
For $\ell>K$ the first array terms vanish and the remaining terms cost $O(W\ell^{-3/2})$ per divisor by $\sum_{h\le X}\sigma_{-1}(h)^2\ll X$.
Letting $K$ grow gives an averaged squared distance of $o(W^2)$.
This contradicts the lower bound $\delta^3 W^2$ for the averaged squared distance.
The argument permits repeated prime levels and arbitrarily small nonzero $W$.
It proves $E_0m(P_0)\gg_r p^2L\|z'\|_2^2/\|z'\|_1$, and $E_0=D_x$ cancels the full factor $p^2L$ in the lower bound for $m(P_0)$.

### The rational plane and the selected lists

Write $x=au+bv$ and $z=qu+dv$ with $\Delta=ad-bq=\pm1$.
For $(X,Y)=(h_x,h_z)$ the required equation is $P_0(X,Y)=P(X^{d/\Delta}Y^{-b/\Delta},X^{-q/\Delta}Y^{a/\Delta})$.
The exponent map is invertible over the integers and the corresponding angle map preserves Haar probability, so $P_0\ne0$ and $m(P_0)=m(P)$.
Clearing rational denominators and dividing the coefficient pair by its gcd makes the first row primitive in the original two generators.
This suffices for completion regardless of the index of their lattice in its saturation.

If $z$ has a nonzero entry outside the support of $x$, those outside entries of $z'$ are integers and $\|z'\|_2\ge1$.
They cost at most $\|z'\|_2^2$ in the sum norm and the other entries at most $\sqrt r\|z'\|_2$.
Otherwise the entire lattice uses at most $r$ labels.
A shortest nonzero lattice vector has coprime coefficients, and reducing a completing row by a nearest integer multiple leaves its length at least $\|x\|_2$ and its parallel component at most $\|x\|_2/2$.
Thus $\|z'\|_2\ge\sqrt3/2$ and $\|z'\|_1\le\sqrt r\|z'\|_2$.
Both cases give (1), including nearly parallel original rows.

For (2) take $x=\mathbf e_1$, $z=c$, $P_0=F$ and $E_0=e$.
Then $c_1=0$ gives $z'=c$ and $L=1$, so $r=1$ gives the absolute constant.
For (3) the lists surviving both exclusions in v1 have $\|c\|_2^2\gg p^3$ and $\|c\|_1\le Np\le p^2$.
The initial difference set includes zero, so this lower norm requires the final selection.
On the selected lists the total cost is at least a constant times $p^3/e$.
The monic equation and the unit modulus of its constant term over the circle equate the two logarithmic parts, giving exactly the full fiber weight $1/(2e)$ with Haar probability.
The high region starts at $\Im\tau=p^{2/5}$ in the underlying fundamental region, hence at $y=2\pi p^{2/5}$ in the disks.
The cutoff $\lceil p^{2/3}\rceil$ divided by $p^{3/5}$ is at least $p^{1/15}$.
The v1 estimate over all high crossings therefore removes at most $O(p^4\exp(-2\pi p^{1/15})/e)=o(p^3/e)$ uniformly in the list.
Additivity on the same curve and $e\le D_f\le p^2$ prove (3).

### Source evidence and scope

I found the cited source evidence sufficient for these uses.
I accepted the marked point, compact surface results, dimension formula and analytic integration statements at the indicated editions and statement scope through the local inspections.
I checked the hypotheses in the applications without a fresh audit of the original source proofs.
The text of v1 before its assessment history with one terminal newline matches the input digest in R3071 and R3072.
During this review the sum in v2 (5) moved onto the integral line.
Restoring just the line break and indentation in memory recovered both the earlier file digest and, before the assessment history with one terminal newline, the revised digest in R3073 and R3074.
The uniform gap in their product application uses integer exponents.
The argument for (1) retains the real projected norm quotient until the lattice estimates apply.

By (1) any sequence in this class with measures tending to zero eventually avoids each fixed support bound.
This gives no existence assertion for such a sequence and no reduction of arbitrary integer polynomials to this class.
This review makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1013_v3.md#origin) | I checked how the single ratio and the two independent products enter the question. |
| [Finding](#finding) | [C1013 v3](../../claims/Yin_C_G1013_v3.md#statement) | I checked (1) through (3) with the full coefficient cost and the stated uniformity. |
| [Finding](#finding) | [Disjoint disks](../../claims/Yin_C_G1013_v3.md#cylinders) | I checked injectivity, the two heights, all orders and both repetition bounds in (4). |
| [Finding](#finding) | [Real arrays](../../claims/Yin_C_G1013_v3.md#arrays) | I checked (5) and (6), the support count and the constants for every level. |
| [Finding](#finding) | [Rescaled estimate](../../claims/Yin_C_G1013_v3.md#change) | I checked the change of level and weight, both bounds in (7) and the complementary integral. |
| [Finding](#finding) | [Integral bases](../../claims/Yin_C_G1013_v3.md#plane) | I checked the inverse equation, lattice completion and both lower bounds on the projected quotient. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1013_v3.md#limits) | I checked the necessary condition on sequences and the restriction to these equations. |
| [Finding](#finding) | [C1013 v1](../../claims/Yin_C_G1013_v1.md#statement) | I used the exact products, complete fiber identity (2), integral (3) and simultaneous selection (6). |
| [Finding](#finding) | [Cusp rows](../../claims/Yin_C_G1013_v1.md#charts) | I checked the effective sign, translation periods and unchanged fundamental height. |
| [Finding](#finding) | [Unit expansions](../../claims/Yin_C_G1013_v1.md#products) | I checked the signed theta factors in (7), the interior and both types of cusps. |
| [Finding](#finding) | [Valence](../../claims/Yin_C_G1013_v1.md#degree) | I checked total pole order and the field degree for the complete fiber product. |
| [Finding](#finding) | [Primitive equation](../../claims/Yin_C_G1013_v1.md#integral) | I checked Laurent integrality, the power of the minimal polynomial and specialization away from zero. |
| [Finding](#finding) | [Full integral](../../claims/Yin_C_G1013_v1.md#fibers) | I checked the Haar probability and the factor of two with local fiber multiplicities. |
| [Finding](#finding) | [Order matrix](../../claims/Yin_C_G1013_v1.md#matrix) | I checked the uniform singular values in (9) and the conversion from representatives to all labels. |
| [Finding](#finding) | [High crossings](../../claims/Yin_C_G1013_v1.md#region) | I checked coverage of the height region and exclusion of width one crossings for large levels. |
| [Finding](#finding) | [Cusp cancellation](../../claims/Yin_C_G1013_v1.md#cancel) | I checked the vanishing orders, cutoff and exponential bound over the full high fibers. |
| [Finding](#finding) | [Surviving lists](../../claims/Yin_C_G1013_v1.md#selection) | I checked which lists retain cancellation together with the lower bound on the Euclidean norm. |
| [Finding](#finding) | [C1013 v2](../../claims/Yin_C_G1013_v2.md#statement) | I matched the arrays, norms, strip and repetition hypotheses in (1) through (4). |
| [Finding](#finding) | [Angular count](../../claims/Yin_C_G1013_v2.md#chart) | I checked the variable assignments, extreme terms, phase speed and exceptional values in (5) through (7). |
| [Finding](#finding) | [Real levels](../../claims/Yin_C_G1013_v2.md#clip) | I checked persistence, measurability and radial substitution in (8). |
| [Finding](#finding) | [Uniform series](../../claims/Yin_C_G1013_v2.md#series) | I checked the averaged tail in (9) and the uniform denominator bound. |
| [Finding](#finding) | [Clipped ratios](../../claims/Yin_C_G1013_v2.md#slope) | I checked (10) through (12) with the changed cost and a variable clipping height. |
| [Finding](#finding) | [Divisor sums](../../claims/Yin_C_G1013_v2.md#invert) | I checked the two inversions, the slope bound and separation after (15). |
| [Finding](#finding) | [Product coefficients](../../claims/Yin_C_G1013_v2.md#products) | I checked the residue assignment and the permutation in the operator on coefficients. |
| [Finding](#finding) | [Exponent scope](../../claims/Yin_C_G1013_v2.md#limits) | I checked the integer restriction on the unscaled gap. |
| [Finding](#finding) | [C1012 v4](../../claims/Yin_C_G1012_v4.md#charts) | I used only the invertible monomial change of angles and its integral inverse. |
| [Finding](#finding) | [Str23](../literature/Str23/readme.md#marked) | I checked the published convention in (1.2) and (1.3) on pages 96 and 97 for the marking and subgroup. |
| [Finding](#finding) | [Mil97 quotient](../literature/Mil97/Yin_U001.md#cusps) | I checked the effective quotient and the local parameter for finite index subgroups in version 1.31, pages 31–37. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | I checked the pole and the zeros at points of order two from pages 42 and 44 for the odd order marking. |
| [Finding](#finding) | [Mil97 valence](../literature/Mil97/Yin_U001.md#surface) | I checked the use of pages 18–20 for finiteness, multiplicities and symmetric functions on the sphere. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the reduction argument for primitive products corresponding to Lemma III.6.11. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalized torus integral and logarithmic integrability in the preprint, Section 1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) on pages 3 and 4 of the TIFR text for boundary zeros and the reversed polynomial. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked preliminary Theorem 1.7.15 for the nonnegative crossing sums and the two parts of the logarithm. |
| [Finding](#finding) | [R3071](Yin_R_G3071_v1.md#finding) | I checked the v1 coverage of the two evaluation divisors in Mil97, pages 21 and 22, and the full fiber identity. |
| [Finding](#finding) | [R3072](Yin_R_G3072_v1.md#finding) | I compared the independent checks of the field degree and the simultaneous list hypotheses. |
| [Finding](#finding) | [R3073](Yin_R_G3073_v1.md#finding) | I compared the scope of the initial annulus estimate and the exponent objection. |
| [Finding](#finding) | [R3073 recheck](Yin_R_G3073_v1.md#integer-lists) | I checked the revised input and the retained quotient for real arrays. |
| [Finding](#finding) | [R3074](Yin_R_G3074_v1.md#finding) | I compared the initial estimate and the restriction required for the uniform gap. |
| [Finding](#finding) | [R3074 recheck](Yin_R_G3074_v1.md#integer-lists) | I checked the revised statement and the distinction between real and integer lists. |
