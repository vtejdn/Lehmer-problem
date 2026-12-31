---
author: Yin
---

# Independent review of the sparse direction bound for products of modular units

## Finding

**I find (1), (2) and (3) of [C1013 v3](../../claims/Yin_C_G1013_v3.md#statement) proved under their stated hypotheses.**
The constant in (1) can depend on the support bound alone.
The constants in (2) and (3) are absolute, with (3) applying to the simultaneous selection at sufficiently large levels.
This is an intermediate proof review and gives no Task verdict.

At 2026-12-31T08:06 UTC I completed the mathematical review for Sheng Yin as a separate Codex delegate in a fresh isolated context.
I had no role in developing the proof.
The SHA-256 of the entire working candidate was `0F114782E61CE3CAAEBBE33759864F57F16EFFDF7BB3D5334C39C998C0A3B015`.
The delegation supplied the scope, project context and earlier adoption identifiers.
I formed my initial findings from the candidate and the relevant mathematical arguments of C1013 v1, C1013 v2 and C1012 v4 with assessment histories withheld.
I then compared the selected decisions, source evidence and applicable earlier findings with those checks.
I used no development dialogue or author defense.

### The source disks and the counting degree

The marking $\tau/p$ transforms to $(a\tau+b)/p$ after scaling the lattice, so the first row modulo sign determines the effective coset.
Translation adds a multiple of $a$ to $b$.
For rows $(a,0)$ and $(a',0)$ an identification of parameters above height one must be a translation up to the central sign.
Indeed a nonzero lower left entry sends height $h>1$ to at most $1/h$.
The row condition then implies $a'=a$ in $G$ and the translation is divisible by $p$.
Conversely all such translations act within the same chart.
Thus a single angular period in each disk counts distinct points of the curve across the entire union.
Since $y=2\pi h$, the choice $C=12>2\pi$ restricts the disks to the required range, and the original high region still starts at $h=p^{2/5}$.

The derivative ratio is regular and nonzero away from the cusps since the multiples of the marking used here all have order $p$ and avoid the pole and the three half-period zeros.
The common lattice scale cancels.
The identities for $\Theta_q(qv)$ and $\Theta_q(v^{-1})$ make $D_q$ elliptic and odd in the additive variable.
Its divisor agrees with that of the derivative, and the constant of proportionality cancels as well.
At width one the limiting arguments avoid $1$ and $-1$.
At width $p$ the signed leading powers give $S_a(x)$, with $S_{ka}(x)=-S_a(x)$.
In v1 (8) the equal first Fourier modes leave a lower multiplier of at least $(4/\pi^2-1/4)p$ after subtracting the remaining absolute mass.
The full transform in that calculation has norm $2\sqrt p\,\|x\|_2$ and the left side has norm $4\|Mx\|_2$ over all residues.
Thus $\sum_{a\in G}S_a(x)^2=2\|Mx\|_2^2\asymp p^3\|x\|_2^2$ uniformly in the transversal.
Valence counts one positive order per nonzero pair, giving $0<D_x=\sum_{a\in T}|S_a(x)|\le p^2 L$ for integral $x\ne0$ and $L=\|x\|_1$.
Every pair has at most $D_x$ preimages even before any exceptional points are discarded.

For $f=H_1$ the dimension formula in v1 applies to both divisors since the smaller degree exceeds $2g_0-2$.
The evaluation rank is $D_f$, so a function separates a regular fiber and interpolation on nearby fibers gives the degree $[K:\mathbb C(f)]=D_f$.
The interpolation coefficients descend by symmetry after clearing the discriminant.
At each zero of $f$ of order $j$, the leading signs at successive degrees $jm+i$ for $0\le i<j$ give the free power series basis in v1.
Evaluation on the distinct inverse branches diagonalizes multiplication by $g$ after inverting the base parameter and extending scalars.
The product therefore has integral Laurent coefficients, since possible poles on the base lie only at zero and infinity.
All its irreducible factors over $\mathbb C(f)$ vanish on the image by infinitely many fibers, and the degree calculation gives the power $F^e$.
Successive monic coefficients give rational Laurent coefficients of $F$, and clearing any maximal prime denominator would give a nonzero reduction with zero $e$-th power in a domain.
This verifies the integral equation used in (2).

The monic polynomial $F$ is separable over $\mathbb C(X)$, so clearing denominators in the identity with its derivative excludes only finitely many nonzero base values.
At every remaining base value each root in the full product has multiplicity $e$.
A point above that root contributes its positive local degree, so the number of distinct preimages is at most $e$ even at ramification.
The excluded fibers have finite valence and hence yield only finitely many exceptional image pairs.

### Uniform choices for the logarithms

For $u=d(as)$ the two theta products visit the positive exponents in the classes $\pm u$ and $\pm 2u$ respectively.
Taking account of the fourth inverse power, the series convention of v2 gives $4q_s-q_{s/2}$ at label $s$ for coefficients $q$ of the factors $D_{d(as)}$.
The initial powers contribute $-S_a(x)y/p$ to the first unscaled logarithm, and the leading signs have modulus one.
Linearity gives (6) on every retained copy.

The map $E$ doubles the sum norm and multiplies the Euclidean norm by $\sqrt2$.
The permutation in $J$ gives factors between three and five in both norms, so $\|v_0\|_1\le10$.
Since $\|x\|_2/L\ge1/\sqrt r$ and $z'\perp x$, one has $\|v_0\|_2\ge3\sqrt{2/r}$ and
$$
\inf_\lambda\|w_0-\lambda v_0\|_2
\ge 3\sqrt2\,\|z'\|_2\ge (3/5)\|w_0\|_2.
$$
Independence gives $z'\ne0$, so $H=10\|z'\|_1$ is positive and bounds both $\|w_0\|_1$ and $|b_a|$.
The pointwise estimate $|S_a(b)|\le p\|b\|_1$ for every real vector $b$ also gives $|A_a|\le1$.

The order estimate gives $\sum_G A_a^2\ge c_r p$ for some $0<c_r<1$.
With $\gamma=c_r/4$, fewer than $\gamma p$ entries of magnitude at least $\gamma$ would give a sum below $(\gamma+\gamma^2)p$.
For each of at most $4r$ support labels of $v_0$, multiplication permutes $G$, so fewer than $\delta p$ positive representatives are strictly below $\delta p$.
Taking $\delta\le\min\{\gamma/(4r+1),3\sqrt{2/r},3/5\}$ positive leaves at least $\delta p$ valid disks and gives every bound in v2 (3).
This uses no large prime cutoff or bound on the entries of $x$.
At $p=5$ there is only one label in $T$, so no independent pair exists.

### The crossing bound after the change of ratio

First use the actual pair $f=h_x$, $g=h_z$ and its logarithms $\widetilde F,\widetilde B$.
For a rational slope $b/q$ in lowest terms with $q>0$, set $Z=g^q f^{-b}$ and $V=f^i g^j$ with $qi+bj=1$.
The determinant is $-1$, so each transformed pair determines a unique original pair.
The inverse substitution preserves integrality and Haar probability.
After removing monomials, the two nonzero extreme coefficients $q_0,q_D$ of the transformed equation in $V$ vanish at only finitely many phases of $Z$.
Adding the one-variable formulas for the slice and its reversal gives the integral of the absolute root logarithms with multiplicities as $2\pi(2m(P_0)-m(q_0)-m(q_D))$ in unnormalized angle.
Both coefficient measures are nonnegative by integrality.
The resulting bound $4\pi m(P_0)$ includes repeated factors, vertical components and the case $D=0$.

Put $\widetilde R=\widetilde B/\widetilde F$ and $U=\log|Z|$ on a strip with $|\widetilde F|$ bounded below by a positive constant.
At a regular crossing $\widetilde R=b/q$ one has $U_y=q\widetilde F\partial_y\widetilde R$ and $\log|V|=\widetilde F/q$.
Along the graph the absolute phase derivative is $p|U_y|+U_\theta^2/(p|U_y|)$ by the Cauchy–Riemann equations in $-y/p+i\theta$.
Multiplication by $|\log|V||$ gives at least $p\widetilde F^2|\partial_y\widetilde R|$.
The short graphs admit injective phase and angle coordinates, and subtracting earlier pieces of a countable cover counts each crossing once.
For each fixed chart the exceptional pairs and coefficient zeros remove only finitely many phases with null preimages on those pieces.
Thus the repetition bound $E_0$ enters once across all disks.
Every finite set of interior regular crossings persists with continuous weights, giving lower semicontinuity of the sum and of its nonnegative angular integral.
The upper bound at rational slopes therefore extends to every real slope.

On each admissible strip $\widetilde F=LF_a$ stays away from zero and $R=L(\widetilde R-\rho)$.
Writing $\mathcal L$ for the angular sum of v2 (6) using the new ratio, I obtain
$$
\mathcal L(\sigma)=L^{-1}\widetilde{\mathcal L}(\rho+\sigma/L),
\qquad p\mathcal L(\sigma)\le4\pi \mathcal B,
\qquad \mathcal B=\frac{E_0m(P_0)}{L}.
$$
The squared first logarithm contributes $L^{-2}$ and the radial derivative contributes $L$ on the same regular crossings.
This is a pointwise estimate in the new slope before integrating in that variable.
All holomorphic changes have already been made on the original functions.

### Uniformity of the remaining annulus argument

The two real logarithms in v3 (5) are real analytic and have the common arrays (6).
The support distances give $U_a(v_0)=O_r(e^{-\delta y})$, so $\delta y/2\le |F_a|\le 2Cy$ above one fixed threshold depending only on $r$.
On any finite strip above that threshold, radial substitution on the intervals where $R_y\ne0$ contributes a second factor $|R_y|$.
At the remaining radii $R_y=0$, and real analyticity justifies clipping at $\pm M$ on compact subintervals even when the ratio is constant along a radius.
Integration over $|\sigma|<M$ gives at most $8\pi M\mathcal B/p$ for the weighted squared derivative integral of v2 (8).
With norm taken over the selected labels and angles against $p^{-1}\sum_a d\theta/(2\pi)$, weighted Cauchy–Schwarz gives
$$
\|T_M(R(y_1))-T_M(R(y_2))\|^2
\le \frac{16M\mathcal B}{\delta^2 p^2}|1/y_1-1/y_2|.
$$

Write $W=\|w_0\|_2>0$.
If $H\mathcal B=o(p^2W^2)$ along a sequence, the clipped difference has norm $o(W)$ for fixed $M/H$.
At fixed inner index $\ell$ in the series for $w_0$ the distinct frequencies and permutation over all labels give a squared norm at most $W^2/(2y\ell^3)$.
Summing the norms controls the tail past $K$ by $O(W/\sqrt{yK})$ even with coincidences between indices.
The two progressions per entry give a truncated numerator bounded by $O_r(Hy\log(2K))$.
Taking $M=C_1H\log(2K)$ sufficiently large leaves a clipping error $O_r(W/\sqrt K)$ at each radius.
Taking the sequence upper limit after division by $W$ and then increasing $K$ gives v2 (11) without a bound on $H/W$.

The inverse divisor sum in v2 (13) is exact since the convolution coefficient $h^{-1}\sum_{\ell\mid h}\mu(\ell)$ vanishes for $h>1$ and equals one at $h=1$.
For $v_0$ the coefficients below $\delta p$ vanish on each selected label, so for $j\le n$ only divisors $\ell\le1/\delta$ can contribute to the inverse sum.
The coefficient norm through $n$ is at least $\delta/\sum_{\ell\le1/\delta}\ell^{-1}$ by inversion and the permutation $j\mapsto j/a$.
At a fixed $y$ the Fourier weights are at least $e^{-y/2}$ there.
Cosine orthogonality and the upper bound on $|F_a|$ give a positive angular norm lower bound for $U_a(v_0)/F_a$ separately on each label.
By exponential decay one can fix a larger height where this ratio has norm at most half that lower bound, so the difference has norm at least half the bound.
Subtracting v2 (12) then bounds the norm of $(b_a/A_a)_a$ by $O_r(W)$.
The error at height $z$ divided by $W$ is now $O_r(z^{-3/2}+e^{-\delta z}/z)$.
Sending $z$ to infinity after the sequence upper limit makes the norm of $R(y)-(b_a/A_a)_a$ equal to $o(W)$ at the fixed first height.
Multiplying by the bounded first logarithm and using the Fourier weight lower bound there gives v2 (15).

For fixed $K>1/\delta$ the first $K$ inverse terms preserve the $o(W)$ estimate.
Only $w_0$ occurs beyond the cutoff.
For $h\le n$ its coefficient norm over all labels is at most $W\sum_{d\mid h}1/d$.
Counting common multiples and using $\operatorname{lcm}(d,d')\ge\sqrt{dd'}$ bounds the sum of the squared divisor sums up to $X$ by $X(\sum_{d\ge1}d^{-3/2})^2$.
Thus each omitted inverse term costs $O(W\ell^{-3/2})$ after averaging over labels, giving a uniform $O(W/\sqrt K)$ tail.
Since $j/a$ runs through $G$, this would give $p^{-1}\sum_{a\in\mathcal A}\|w_0-(b_a/A_a)v_0\|_2^2=o(W^2)$.
The separation and retained label mass give a lower bound of $\delta^3 W^2$ for the same quantity.
This contradiction works even for repeated primes.
Since $W^2/H\ge(9/5)\|z'\|_2^2/\|z'\|_1$, it proves the first inequality in (7).
Using the available repetition bound $D_x\le p^2L$ cancels the factor $p^2L$ and proves the second.

### The lattice and the complementary integral

Clearing denominators in a nonzero rational combination and dividing the coefficient pair by its gcd preserves the support.
Independence gives a nonzero vector $x$, and the primitive coefficient row extends to a basis of the original row lattice by Bézout's identity.
The inverse integer matrix acts bijectively on Laurent exponents and preserves Haar probability on the angle torus, so $P_0$ is nonzero and integral with $m(P_0)=m(P)$.
This requires no saturation of the lattice.

Off the support of $x$ the entries of $z'$ are integers.
If one is nonzero, $\|z'\|_2\ge1$ and the sum of absolute values there is bounded by the sum of squares.
On the support the sum is at most $\sqrt r\,\|z'\|_2$.
This gives a quotient in (7) of at least $1/(1+\sqrt r)$.
Otherwise the entire plane is supported on at most $r$ labels.
A shortest nonzero vector of the original lattice has relatively prime coefficients by minimality.
After completing it to a basis and reducing the second row by a nearest integer multiple, $\|z\|_2\ge\|x\|_2$ and the squared projection removed is at most $\|x\|_2^2/4$.
Thus $\|z'\|_2\ge\sqrt3/2$ and the quotient is at least $\sqrt3/(2\sqrt r)$.
These two bounds prove (1) and force the minimum support to diverge along any shrinking sequence in this class.

For $x=\mathbf e_1$ and $z=c$ we can take $r=L=1$, and $c_1=0$ gives $z'=c$.
Taking $E_0=e$ gives (2) with an absolute constant.
In v1 multiplication of the marking by $k$ sends $H_s$ to $-1/H_s$ and exchanges the positive and negative logarithms over phases $\xi$ and $-1/\xi$.
The complete fiber formula thus gives $m(F)=I_c(\mathcal X)$ with the factor $1/(2e)$.
For the simultaneous lists the lower bound on $\|Mc\|_1$ at slope zero and the upper singular value bound force $\|c\|_2\gg p^{3/2}$, and the entry bound gives $\|c\|_1\le p^2$.
Consequently $m(F)\gg p^3/e$.

For $h\ge p^{2/5}$ the width one limiting separation $2\pi/p$ dominates the exponential error.
At width $p$ a crossing requires $|d(ka)-a|\ll p^{3/5}\log p$ and at least one of $l(a),l(d(ka))$ below $3p^{3/5}\log p$ by v1 (14), where $l(u)=\min(u,p-2u)$.
This covers all translations in the two squares of v1, where each fixed sign gives spacing at least $\sqrt p$ by $k^2\equiv-1\pmod p$.
For these rows the selected orders vanish and the remaining factors start beyond $J_0=\lceil p^{2/3}\rceil$.
Since $-\log|t|\ge2\pi/p^{3/5}$, summing over the exponents gives $|\log|g||=O(p^2\exp(-2\pi p^{1/15}))$ uniformly.
Integration over the complete fibers multiplies this bound by at most $D_f/(2e)$ with every sheet counted.
The resulting upper bound divided by $p^3/e$ is $O(p\exp(-2\pi p^{1/15}))=o(1)$ uniformly in the covering degree.
Additivity on the same curve and $e\le D_f\le p^2$ give (3).
The exclusion leaves open the existence of shrinking measures with diverging minimum support and supplies no reduction of arbitrary integer polynomials to these products.

### Source evidence and scope

I checked the interfaces selected in [C1013 v1](../../claims/Yin_C_G1013_v1.md#decision-modular-products), [C1013 v2](../../claims/Yin_C_G1013_v2.md#decision-radial-projections) and [C1012 v4](../../claims/Yin_C_G1012_v4.md#decision-uniform-rational-gap).
The revised v2 keeps the coefficient quotient for admissible real lists, and the lattice arguments above use integer rows.
During review a line break and indentation in v2 (5) disappeared.
Restoring just that whitespace in memory recovered the earlier full file digest and reproduced the revised digest in R3073 and R3074 for the body before the assessment history.
I compared this check with the layout notes in [R3073](Yin_R_G3073_v1.md#display-layout) and [R3074](Yin_R_G3074_v1.md#display-layout).
The integrand and all mathematical inputs agree.

I found the local source evidence sufficient at statement and applicability depth.
Str23 and Mil97 support the marking, quotient and surface facts, including the dimension formula on pp. 21–22 of Mil97 version 1.31 checked in v1 and its two reviews.
The reduction modulo primes in v1 implements the primitive product argument attributed to Hun74.
Den09 supplies the Haar convention and logarithmic integrability.
The root sum follows from the centered formula in Hay59 with integrable circle zeros and zero boundary correction.
The nonnegative theorem in Tao11 applies to the Borel crossing sums and separately to both parts of the integrable signed logarithms.
I used the recorded source inspections without a new audit of the original proofs.
I found no unresolved dependency for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1013 v3 · Question](../../claims/Yin_C_G1013_v3.md#origin) | I checked which choice of modular units the obstruction tests. |
| [Finding](#finding) | [C1013 v3 · Claim](../../claims/Yin_C_G1013_v3.md#statement) | I checked (1) through (3) for the stated Laurent equations, levels, exponents and constants. |
| [Finding](#finding) | [C1013 v3 · Disjoint disks](../../claims/Yin_C_G1013_v3.md#cylinders) | I checked the height normalization, injectivity, degree and exceptional pairs. |
| [Finding](#finding) | [C1013 v3 · Arrays](../../claims/Yin_C_G1013_v3.md#arrays) | I checked the expansions, separation and uniform selection of labels for fixed support size. |
| [Finding](#finding) | [C1013 v3 · Rescaled ratio](../../claims/Yin_C_G1013_v3.md#change) | I checked the crossing weight, the continuation of the annulus proof, (7) and the two special estimates. |
| [Finding](#finding) | [C1013 v3 · Basis](../../claims/Yin_C_G1013_v3.md#plane) | I checked the primitive row, the inverse substitution and both alternatives for the projected vector. |
| [Finding](#finding) | [C1013 v3 · Scope](../../claims/Yin_C_G1013_v3.md#limits) | I checked the necessary condition on sequences and the limits of the exclusion. |
| [Finding](#finding) | [C1013 v1 · Curve and fibers](../../claims/Yin_C_G1013_v1.md#statement) | I used the transversal containing 1, the complete product (2), the cost (3) and the selected lists in (6). |
| [Finding](#finding) | [C1013 v1 · Cusp rows](../../claims/Yin_C_G1013_v1.md#charts) | I checked the two translation periods and the height on the unmarked fundamental region. |
| [Finding](#finding) | [C1013 v1 · Units](../../claims/Yin_C_G1013_v1.md#products) | I checked (7), the width one limits and the absence of other zeros and poles. |
| [Finding](#finding) | [C1013 v1 · Valence](../../claims/Yin_C_G1013_v1.md#degree) | I checked the local multiplicities and the field degree via the dimension formula of Mil97, Theorem 1.20 and Corollaries 1.21–1.22. |
| [Finding](#finding) | [C1013 v1 · Laurent equation](../../claims/Yin_C_G1013_v1.md#integral) | I checked the integral product, its monic irreducible factor and the exponent given by the field tower. |
| [Finding](#finding) | [C1013 v1 · Total cost](../../claims/Yin_C_G1013_v1.md#fibers) | I checked the normalization, measurability and symmetry in the complete integral. |
| [Finding](#finding) | [C1013 v1 · Matrix](../../claims/Yin_C_G1013_v1.md#matrix) | I checked (8) and (9) on all columns, including the first. |
| [Finding](#finding) | [C1013 v1 · High region](../../claims/Yin_C_G1013_v1.md#region) | I checked localization of every crossing above the original threshold. |
| [Finding](#finding) | [C1013 v1 · Cancellation](../../claims/Yin_C_G1013_v1.md#cancel) | I checked the cutoff, exponential rate and full valence factor in (6). |
| [Finding](#finding) | [C1013 v1 · Size of the lists](../../claims/Yin_C_G1013_v1.md#selection) | I checked the surviving coefficient bounds using (18) and the volume estimate. |
| [Finding](#finding) | [C1013 v2 · Annulus hypotheses](../../claims/Yin_C_G1013_v2.md#statement) | I checked (1) through (4) and the precise use of the hypotheses before and after (7). |
| [Finding](#finding) | [C1013 v2 · Monomial chart](../../claims/Yin_C_G1013_v2.md#chart) | I checked both extreme coefficients, graph substitution, multiplicities and the factor in (7) for the actual functions. |
| [Finding](#finding) | [C1013 v2 · Clipping](../../claims/Yin_C_G1013_v2.md#clip) | I checked all real slopes and the weighted variation after changing the ratio. |
| [Finding](#finding) | [C1013 v2 · Series](../../claims/Yin_C_G1013_v2.md#series) | I checked (9), the normalization over labels and the common lower bound for the first logarithm. |
| [Finding](#finding) | [C1013 v2 · Radial comparison](../../claims/Yin_C_G1013_v2.md#slope) | I checked (10) through (12) with the rescaled measure factor and unrestricted array sizes. |
| [Finding](#finding) | [C1013 v2 · Inverse sum](../../claims/Yin_C_G1013_v2.md#invert) | I checked the two heights, divisor tails, order of limits and contradiction to separation. |
| [Finding](#finding) | [C1013 v2 · Theta factors](../../claims/Yin_C_G1013_v2.md#products) | I used the two signed progressions and the permutation operator on coefficients. |
| [Finding](#finding) | [C1013 v2 · Integer qualification](../../claims/Yin_C_G1013_v2.md#limits) | I checked which consequence uses integrality of the exponents. |
| [Finding](#finding) | [C1012 v4 · Angle change](../../claims/Yin_C_G1012_v4.md#charts) | I used the invertible integral change of angles with determinant of absolute value one. |
| [Finding](#finding) | [C1012 v4 · Local phase](../../claims/Yin_C_G1012_v4.md#arcs) | I compared the local phase derivative used in v2 without importing the rational parametrization. |
| [Finding](#finding) | [Str23](../literature/Str23/readme.md#marked) | I checked the published convention on pp. 96–97, (1.2)–(1.3), for the subgroup and point. |
| [Finding](#finding) | [Mil97 cusps](../literature/Mil97/Yin_U001.md#cusps) | I checked the effective quotient and the parameter at a cusp of prescribed width on pp. 31–37. |
| [Finding](#finding) | [Mil97 surface](../literature/Mil97/Yin_U001.md#surface) | I checked compactness consequences, finite fibers and the meromorphic product on pp. 18–20. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | I checked the divisor and scaling of the elliptic derivative from pp. 42 and 44. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the attribution of the reduction argument to Lemma III.6.11. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 normalization and logarithmic integrability on pp. 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary terms in the TIFR electronic edition, Part I, Section 1.2. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked both orders of integration under Theorem 1.7.15 of the preliminary edition. |
| [Finding](#finding) | [R3067](Yin_R_G3067_v1.md#finding) | I compared the scope of the inverse monomial substitution. |
| [Finding](#finding) | [R3068](Yin_R_G3068_v1.md#finding) | I compared the scope of the angle change and phase derivative. |
| [Finding](#finding) | [R3071](Yin_R_G3071_v1.md#finding) | I checked the recorded source inspection for the dimension formula and compared the fiber and selection arguments. |
| [Finding](#finding) | [R3072](Yin_R_G3072_v1.md#finding) | I checked the independent evidence on the marking, valence, matrix and high region. |
| [Finding](#finding) | [R3073](Yin_R_G3073_v1.md#finding) | I compared the annulus estimates and the original qualification concerning real lists. |
| [Finding](#finding) | [R3073 revision](Yin_R_G3073_v1.md#integer-lists) | I checked the reinspection of the revised v2 statement at its recorded digest. |
| [Finding](#finding) | [R3074](Yin_R_G3074_v1.md#finding) | I compared the covering count, both norm estimates and the scope of the specialization. |
| [Finding](#finding) | [R3074 revision](Yin_R_G3074_v1.md#integer-lists) | I checked the revised integer hypothesis against the retained coefficient quotient. |
